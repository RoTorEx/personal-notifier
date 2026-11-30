"""Durable backoff and owner alerts for the notification process."""

import logging
import time
from pathlib import Path
from traceback import walk_tb

from aiogram.exceptions import TelegramRetryAfter

from personal_notifier.store import BotStore

log = logging.getLogger(__name__)

ALERT_AFTER = 3
RETRY_CEILING = 300
SOURCE_RETRY_CEILING = 3600


class RetryBook:
    def __init__(self, store: BotStore):
        self.store = store
        store.db.executescript("""
            CREATE TABLE IF NOT EXISTS notifier_failures(
                operation TEXT PRIMARY KEY, signature TEXT NOT NULL, backoff REAL NOT NULL,
                matching INTEGER NOT NULL, alerted INTEGER NOT NULL, retry_at REAL NOT NULL);
            CREATE TABLE IF NOT EXISTS notifier_alerts(
                id INTEGER PRIMARY KEY, body TEXT NOT NULL, telegram_id INTEGER);
        """)

    def deadline(self, operation: str) -> float:
        row = self.store.one("SELECT retry_at FROM notifier_failures WHERE operation=?", (operation,))
        return float(row["retry_at"]) if row else 0.0

    def remaining(self, operation: str) -> float:
        return max(0.0, self.deadline(operation) - time.time())

    def failed(
        self,
        operation: str,
        label: str,
        error: Exception,
        *,
        interval: float,
        ceiling: float = RETRY_CEILING,
        alert: bool = True,
        scheduled_at: float | None = None,
    ) -> float:
        kind = type(error).__name__
        frames = [
            f"{Path(frame.f_code.co_filename).name}:{line} in {frame.f_code.co_name}"
            for frame, line in walk_tb(error.__traceback__)
        ]
        signature = f"{label} {kind} {frames[-1] if frames else ''}"
        previous = self.store.one(
            "SELECT signature,backoff,matching,alerted FROM notifier_failures WHERE operation=?",
            (operation,),
        )
        matching = (
            min(ALERT_AFTER, previous["matching"] + 1)
            if previous and previous["signature"] == signature
            else 1
        )
        alerted = bool(previous and previous["alerted"])
        backoff = (
            min(max(interval, ceiling), max(interval, previous["backoff"] * 2)) if previous else interval
        )
        now = time.time()
        anchor = scheduled_at if scheduled_at is not None else now
        deadline = max(now, anchor + backoff)
        if isinstance(error, TelegramRetryAfter):
            deadline = max(deadline, now + error.retry_after)
        should_alert = alert and matching == ALERT_AFTER and not alerted
        with self.store.db:
            if should_alert:
                self.store.db.execute(
                    "INSERT INTO notifier_alerts(body) VALUES(?)",
                    (f"⚠️ Personal Notifier\nRepeated failure in {label} ({kind}).",),
                )
            self.store.db.execute(
                """
                INSERT INTO notifier_failures VALUES(?,?,?,?,?,?)
                ON CONFLICT(operation) DO UPDATE SET
                    signature=excluded.signature, backoff=excluded.backoff, matching=excluded.matching,
                    alerted=excluded.alerted, retry_at=excluded.retry_at
                """,
                (operation, signature, backoff, matching, alerted or should_alert, deadline),
            )
        log.warning(
            "%s failed (%s). Retry in %.1f s%s",
            label,
            kind,
            deadline - now,
            "; owner alert queued" if should_alert else "",
        )
        # SDK exceptions may embed bot tokens, request URLs and message contents. Keep only code locations.
        log.debug("Redacted traceback for %s (%s)\n%s", label, kind, "\n".join(frames))
        return deadline

    def recovered(self, operation: str) -> None:
        with self.store.db:
            self.store.db.execute("DELETE FROM notifier_failures WHERE operation=?", (operation,))

    def next_alert(self):
        return self.store.one(
            """
            SELECT id,body FROM notifier_alerts AS alert WHERE telegram_id IS NULL
            AND NOT EXISTS (
                SELECT 1 FROM notifier_failures WHERE operation='alert:' || alert.id AND retry_at>?
            )
            ORDER BY id LIMIT 1
            """,
            (time.time(),),
        )

    def alert_sent(self, alert_id: int, telegram_id: int) -> None:
        with self.store.db:
            self.store.db.execute(
                "UPDATE notifier_alerts SET telegram_id=? WHERE id=?", (telegram_id, alert_id)
            )
            self.store.db.execute("DELETE FROM notifier_failures WHERE operation=?", (f"alert:{alert_id}",))
