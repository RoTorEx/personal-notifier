import logging
import time
from dataclasses import replace
from types import SimpleNamespace

import pytest
from aiogram.exceptions import TelegramForbiddenError, TelegramRetryAfter
from aiogram.methods import GetUpdates, SendMessage

from personal_notifier.config import FeedSource, Settings
from personal_notifier.notifier import Notifier


@pytest.fixture
def clock(monkeypatch):
    clock = SimpleNamespace(now=18_000.0)
    monkeypatch.setattr(time, "time", lambda: clock.now)
    return clock


@pytest.fixture
def retries_app(tmp_path, clock):
    state = SimpleNamespace(failure=None, accepted=[], attempted=[])

    async def send_message(recipient, text, **kwargs):
        state.attempted.append((recipient, text))
        if state.failure is not None:
            state.failure(text)
        state.accepted.append((recipient, text))
        return SimpleNamespace(message_id=len(state.accepted))

    settings = Settings(
        tmp_path, tmp_path / "run", tmp_path / "token", allowed_user_id=42, core_enabled=False
    )
    bot = SimpleNamespace(send_message=send_message)
    app = Notifier(settings, bot=bot)
    try:
        yield app, state
    finally:
        app.store.close()


def queued(app, event_id, body):
    with app.store.db:
        app.store.db.execute(
            "INSERT INTO feed_notices(source,event_id,body,url,priority,created) VALUES('fixture',?,?,'',1,?)",
            (event_id, body, event_id),
        )


async def delivery_tick(app):
    async def stop_after_tick(seconds):
        app.stop.set()

    app.stop.clear()
    app.pause = stop_after_tick
    await app.notifications()


async def test_recovered_notice_resumes_without_alert_and_does_not_block_next_notice(retries_app, clock):
    app, state = retries_app
    queued(app, 1, "First notice")
    queued(app, 2, "Next notice")

    def fail_first(text):
        if text == "First notice":
            raise TimeoutError("Simulated timeout")

    state.failure = fail_first
    await delivery_tick(app)
    await delivery_tick(app)
    assert state.attempted == [(42, "First notice"), (42, "Next notice")]
    assert state.accepted == [(42, "Next notice")]

    state.failure = None
    clock.now += 1
    await delivery_tick(app)
    await delivery_tick(app)
    assert state.accepted == [(42, "Next notice"), (42, "First notice")]
    assert not app.store.rows("SELECT id FROM notifier_alerts")
    assert not app.retries.deadline("notice:fixture:1")


async def test_exhausted_retries_alert_only_owner_once_across_restart(retries_app, clock, caplog):
    app, state = retries_app
    queued(app, 1, "First notice")
    queued(app, 2, "Next notice")
    secret = "fixture-bot-token-and-private-payload"

    def failure(text):
        if text == "First notice":
            raise KeyError(secret)
        if "Repeated failure" in text:
            raise TimeoutError(secret)

    state.failure = failure
    caplog.set_level(logging.DEBUG, logger="personal_notifier.retries")
    for delay in (1, 2, 4, 8, 16, 32, 64, 128, 256, 300, 300):
        await delivery_tick(app)
        assert app.retries.deadline("notice:fixture:1") == clock.now + delay
        clock.now += delay
    assert state.accepted == [(42, "Next notice")]
    assert len(app.store.rows("SELECT * FROM notifier_alerts")) == 1
    assert secret not in caplog.text
    assert "Redacted traceback" in caplog.text and "in failure" in caplog.text

    def still_broken(text):
        if text == "First notice":
            failure(text)

    state.failure = still_broken
    restored = Notifier(app.settings, bot=app.bot)
    try:
        await delivery_tick(restored)
        assert len(state.accepted) == 2
        alert_recipient, alert_body = state.accepted[-1]
        assert alert_recipient == 42 and "delivery of fixture event 1 (KeyError)" in alert_body
        assert secret not in alert_body
        assert restored.store.rows("SELECT telegram_id FROM notifier_alerts") == [{"telegram_id": 2}]
        for _ in range(2):
            clock.now += 300
            await delivery_tick(restored)
        assert len(state.accepted) == 2
    finally:
        restored.store.close()


async def test_source_retry_preserves_cursor_and_healthy_quarter_hour_schedule(retries_app, clock):
    app, _ = retries_app
    source = FeedSource("housing", app.settings.data_dir / "source.sock", poll_seconds=900, queue=True)
    app.settings = replace(app.settings, sources=(source,))
    cursors, waits, started = [], [], []
    app.store.set("feed_cursor:housing", "8")

    async def read(cursor):
        cursors.append(cursor)
        started.append(clock.now)
        clock.now += 0.25
        draft = {
            "id": 9,
            "type": "housing.queue.summary",
            "title": "Fixture",
            "text": "",
            "url": "",
            "priority": 1,
        }
        if len(cursors) <= 2:
            draft["presentation"] = {"html": "Fixture", "copy_text": ""}
        return {"version": 1, "events": [draft], "next_cursor": 9}

    async def advance(seconds):
        waits.append(seconds)
        clock.now += seconds
        if len(waits) == 4:
            app.stop.set()

    app.feeds[source.name] = SimpleNamespace(read=read)
    app.pause = advance
    await app.feed_loop(source)

    assert waits == [900, 899.75, 1799.75, 899.75]
    assert started == [18_900, 19_800, 21_600]
    assert cursors == [8, 8, 8]
    assert app.store.get("feed_cursor:housing") == "9"
    assert app.store.rows("SELECT event_id FROM feed_notices") == [{"event_id": 9}]
    assert not app.store.rows("SELECT id FROM notifier_alerts")


async def test_telegram_poll_respects_retry_after_and_recovers_offset(retries_app, clock):
    app, _ = retries_app
    offsets, handled, waits = [], [], []
    app.store.set("review_update_offset", "70")

    async def get_updates(*, offset, **kwargs):
        offsets.append(offset)
        if len(offsets) == 1:
            raise TelegramRetryAfter(method=GetUpdates(), message="Flood control", retry_after=450)
        return [SimpleNamespace(update_id=70), SimpleNamespace(update_id=71)]

    async def handle(update):
        handled.append(update.update_id)

    async def advance(seconds):
        waits.append(seconds)
        clock.now += seconds
        if len(waits) == 2:
            app.stop.set()

    app.bot.get_updates = get_updates
    app.handle, app.pause = handle, advance
    await app.updates_loop()

    assert waits == [450, 2]
    assert offsets == [70, 70]
    assert handled == [70, 71]
    assert app.store.get("review_update_offset") == "72"
    assert not app.store.rows("SELECT id FROM notifier_alerts")


async def test_mixed_recipient_failures_preserve_cooldowns_and_other_receipts(retries_app, clock):
    app, state = retries_app
    source = FeedSource("fixture", app.settings.data_dir / "source.sock", queue=True)
    app.settings = replace(app.settings, sources=(source,))
    app.audience.recipients = lambda *args: (42, 99, 102, 101)
    queued(app, 1, "First notice")
    queued(app, 2, "Next notice")
    with app.store.db:
        app.store.db.execute("INSERT INTO notifier_alerts(body) VALUES('Pending alert')")

    start = clock.now
    attempted = []

    async def summary(source, text, recipient, event_id):
        attempted.append((event_id, recipient))
        method = SendMessage(chat_id=recipient, text=text)
        if event_id == 1 and recipient == 42 and clock.now < start + 1:
            raise TimeoutError()
        if recipient == 99 and clock.now < start + 3600:
            raise TelegramForbiddenError(method=method, message="Blocked")
        if event_id == 1 and recipient == 101 and clock.now < start + 450:
            raise TelegramRetryAfter(method=method, message="Flood control", retry_after=450)
        return SimpleNamespace(message_id=len(attempted))

    app.review.summary = summary
    await delivery_tick(app)
    assert attempted == [(1, 42), (1, 99), (1, 102), (1, 101)]
    assert not state.attempted

    clock.now = start + 1
    await delivery_tick(app)
    assert len(attempted) == 4 and not state.attempted

    clock.now = start + 450
    await delivery_tick(app)
    assert attempted.count((1, 102)) == 1
    assert (2, 42) in attempted and (2, 102) in attempted
    assert [attempt for attempt in attempted if attempt[1] == 99] == [(1, 99)]
    assert state.accepted == [(42, "Pending alert")]

    clock.now = start + 3600
    await delivery_tick(app)
    assert [attempt for attempt in attempted if attempt[1] == 99] == [(1, 99), (1, 99), (2, 99)]
    assert len(app.store.rows("SELECT * FROM housing_receipts")) == 8
    assert state.accepted == [(42, "Pending alert")]
