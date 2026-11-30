# Personal Notifier operations

Production is the independent personal-notifier Compose project under
/srv/personal-notifier. Read private config/bot.toml at startup, obtain the token
from its protected file, and verify the existing numeric bot identity and owner.
Never print secrets or substitute another bot's credentials.

Web Watch owns Housing/Market observations and per-user review flags. Mount only
its run directory read-only at /run/web-watch and read/PATCH the private Unix API;
never mount its database. Node Tools supplies /api/v1/climate through its read-only
socket. Home rules and product subscriptions remain owned by Notifier's bot.db.

Technical Vibecoding outcomes belong to Node Tools → Node Radar. Production sets
core_enabled=false and has no Core socket mount. That flag gates both collection
and unsent legacy Core rows. Keep original cursor/work/receipt tables intact.
Do not reenable old Core delivery without reconciling Radar receipts, because a
Telegram acceptance followed by a lost acknowledgement can cause a duplicate.
Old Vibecoding callbacks/commands explain the new technical bot location.

Run make check before a release. Use interactive make release, then make
release-push. Build the exact tagged image separately, switch the single notifier
to the new image and verify health, topic permissions and actual source API reads.
Do not start a second live Telegram poller during verification. Verify full-handler
flows in a separate bounded container with isolated data and a fake Telegram
transport, retaining the real source/socket only for read-only live checks.
Deploy Web Watch with GET/PATCH /search and the actor- and topic-scoped
PATCH /queue before rolling out the Notifier's Searches and Queues settings.
Exercise both writes only against a disposable producer database during
verification.

Keep 256 MiB / 0.25 CPU limits and the existing socket group. Native Web Watch and
Node Tools are independent applications. Do not restart Core, sensor collectors,
backup/calendar jobs, or unrelated bots during a Notifier rollout.

Routine deployments rely on the existing database backups. Use the previous
release and the current database for a code rollback. Create a separate
deployment snapshot only for an explicit recovery need, such as a destructive
migration. Reconcile cursors and delivery receipts before restoring older data.
Activity goes to the existing container journal. Never log listing descriptions,
public phone numbers, tokens or incoming text.

## Retry incidents

Collection, Telegram review and notice delivery double the delay between failed attempts. The
delay starts at the normal interval for the operation and caps at five minutes, or one hour
for feeds with shorter polling intervals. A longer configured interval remains the minimum.
Queue feed retries stay on scheduled boundaries, using the scheduled poll time as the
reference. Telegram flood waits can extend the delay and pause all paced writes.
An invalid event page leaves its source cursor at the last committed page. A failed Telegram
review update stays pending at its offset. Failed notice rows wait independently, so later
notices can continue, and accepted recipients retain their receipts. A queue subscriber
blocked by Telegram waits one hour across notices while other recipients continue.

Three consecutive failures at the same code location with the same exception type queue one
alert to the configured owner. The count is per source, review operation or pending
notice delivery, with queue deliveries tracked per recipient.
Success closes the incident and resets the delay for a future one. Pending alerts, retry state
and confirmed alert receipts survive restarts. Alerts use the same Telegram transport, so a
Telegram outage delays the alert until the transport recovers. A lost Telegram acceptance can
leave a send unconfirmed. Expected flood waits and blocked queue subscribers use their existing
cooldowns without owner alerts.

Warnings include the operation, exception type and next delay. To log redacted stack frames,
set PERSONAL_NOTIFIER_RETRY_DEBUG=1 in the notifier process environment. The stack includes
file names, functions and line numbers. Raw exception messages, local variables, request
payloads and credentials stay out of these diagnostics.

## Missing product notifications

Compare source last-success timestamps and actual queue/event membership with
feed_cursor:<source>, feed_notices and housing_receipts. Repeated ValueError at
a fixed cursor can be a producer/consumer contract mismatch, including optional
presentation fields. Exercise the installed FeedClient, not only an unvalidated
HTTP GET or a stubbed ReviewUI. Distinguish a validated source read, a captured
notice and a real Telegram receipt. Preserve review state and subscriptions.

For a verified delivery outage, recover genuinely unviewed post-reset identities
through one source-owned catch-up digest per topic. Supersede undelivered old
summaries only after verifying backup coverage and reconciling receipts. Never invent
Telegram IDs, reset favorites or replay every historical alert as a test.

## Keyboards rollout

Production 0.6.4 connects `keyboards` to `market.keyboards` on the existing
`/run/web-watch/api.sock`, polling every 900 seconds. The source is Web Watch
0.3.8. The owner is enrolled once; Ira remains Housing-only and opt-outs survive
restart. Market → Keyboards → Queue/Favorites uses the shared rich-message cards.
Source targets/model rules live in Web Watch business/keyboards.md.

The live FeedClient and menus/cards were exercised with isolated state and a fake
Telegram transport, retaining the real read-only source socket. No extra poller
or production test message was sent. Initial keyboard source events and consumer
notices were zero; existing receipts and subscriptions were reconciled.
Installed source hashes matched the tagged releases and both CI checks passed.

Recovery belongs to Notifier at `/srv/personal-notifier/recovery/keyboards-0.6.4`
and `/srv/personal-notifier/recovery/keyboard-wording-source-0.3.8`. The source
owns its snapshots and the full incident report under Web Watch docs/incidents.
Retain until explicitly retired by a later verified rollout; reconcile current
cursors and receipts before restoration. Telegram currently denies Ira delivery
because the bot was blocked; preserve the subscription and due retry rather than
inventing acceptance or repeatedly notifying the owner about this condition.
