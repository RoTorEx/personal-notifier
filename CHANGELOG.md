# Changelog

## [Unreleased]

## [0.6.10] - 2026-11-30

- Back off repeated collection, review and delivery failures, and queue one private owner alert per sustained failure.
- Let later notices deliver while failed rows wait and keep request data out of retry diagnostics.

## [0.6.9] - 2026-11-23

- Round temperature readings to one decimal place in Home and its alerts.

## [0.6.8] - 2026-11-23

- Register users by numeric Telegram ID on every private /start and reply with a welcome that points to Menu.
- Let the owner find registered users in Settings and grant topic access. Keep Housing invitations and source watermarks intact.

## [0.6.7] - 2026-11-23

- Start Home alarms below 10 °C and reclassify any saved cold incident against the new threshold.

## [0.6.6] - 2026-11-21

- Add Settings with per-topic switches for Web Watch searches. Paused collections stay browsable.
- Add Mark all viewed under Settings → Queues to update a selected collection in one Web Watch request while keeping favorites.

## [0.6.5] - 2026-11-21

- Prefetch the next two Queue and Favorites cards while publishing the current card, and acknowledge review buttons without waiting to render the next screen.

## [0.6.4] - 2026-11-18

- Add the owner-only Keyboards Market connection using the existing Queue/Favorites/Viewed, gallery, sorting and subscription controls. Preserve prior topic scopes and opt-outs.

## [0.6.3] - 2026-11-18

- Persist a one-hour retry delay for Telegram-forbidden queue deliveries, retaining owed recipient receipts and successful recipients' acknowledgements.
- Keep blocked old notices out of ready batches so they cannot starve newer deliveries, and log Telegram's denial reason.

## [0.6.2] - 2026-11-18

- Accept and validate the producer's bounded photo_urls gallery in event pages and queue responses, fixing stalled feed cursors and missing notifications.
- Request queue-summary-only event pages so source-update traffic cannot delay new-finding alerts.
- Add a real Unix HTTP capture, delivery, gallery browse and restart regression test; reject malformed galleries without advancing cursors.

## [0.6.1] - 2026-11-16

- Show up to ten source photos in one editable review message using Telegram slideshows; keep existing navigation and fall back to one photo on explicit media rejection.
- Invalidate old review cards during the authorized all-user Queue/Favorites reset without changing subscriptions, climate state or technical receipts.

## [0.6.0] - 2026-11-16

- Add the independently subscribed Outdoor Market collection with the existing Queue/Favorites and carousel interface. Enroll only the owner once, preserve opt-out on restart and retain existing Management callback indices.

## [0.5.0] - 2026-11-16

- Move technical Vibecoding entry points to Node Radar; disabling Core also stops pending legacy sends without deleting their receipts. Remove the Core socket mount from the product bot.

## [0.4.1] - 2026-11-15

- Use only the canonical Web Watch service and socket paths in deployment templates; remove references to the previous collector identity.

## [0.4.0] - 2026-11-15

- Add topic-scoped Market connections with the Housing queue/favorites interface, subscription enforcement and producer-topic checks before review actions.
- Read complete bounded HTTP bodies for climate and listing feeds; fragmented Node Tools responses no longer fail JSON decoding.

## [0.3.0] - 2026-11-15

- Add optional notification-only Home climate directly from Node Tools, with independent 10/1-minute adaptive polling.
- Persist cold episodes below 15 Celsius, half-degree threshold alarms and recurring five-minute alarms, with fresh-data checks and recipient-specific delivery receipts.
- Add the subscription-protected Home status screen; preserve Housing queues and existing technical monitoring.

## [0.2.0] - 2026-11-15

- Read producer watermarks before first subscription and resubscription; unavailable sources keep enrollment pending without replaying uncaptured historical events.
- Keep owner Management reachable when Housing is disabled.

- Add owner-only Management with topic/user subscription views and durable product-topic permissions.
- Preserve pinned housing users and personal review state; disabling Housing blocks delivery and old review buttons.
- Keep Market/Home source integration and Vibecoding migration pending.

## [0.1.39] - 2026-11-15

- Notify all housing recipients only for new matching apartments; remove participant queue reminders and reminder-window scheduling.
- Skip legacy reminder capture and suppress already-pending reminders at every hour without touching review state or real delivery receipts.

## [0.1.38] - 2026-11-14

- Validate every new alert against its exact source digest and personal queue; suppress obsolete, filtered or already-viewed discoveries even when older apartments remain.
- Recompute new counts per recipient and retain typed source events; legacy digests without proven members cannot create new-apartment alerts.
- Open the queue in newest platform-publication order regardless of a previously selected price sort.

## [0.1.37] - 2026-11-14

- Refresh alert/reminder counts from each recipient's current unviewed queue at delivery, including the owner; skip empty personal queues durably.
- Label the date order Published and sort by platform publication across all sources rather than bot discovery time; retain saved sort preferences.

## [0.1.36] - 2026-11-14

- Send queue reminders only during 12:00–00:00 Europe/Warsaw for every housing recipient; new-finding alerts remain unrestricted.
- Suppress previously queued overnight reminders without false delivery receipts or a noon backlog; retain existing participant enrollment and one-time guide receipts.

## [0.1.35] - 2026-11-14

- Invite housing-only participants through pinned private Telegram enrollment, personal review flags and chat-scoped carousel tokens.
- Deliver housing events per recipient with durable receipts and independent hourly queue reminders; keep Core outcomes owner-only.
- Add persistent Added/Updated/Rent sorting and an explicitly requested one-time guide with queue access.
- Log feed polling, delivery and review activity without credentials or listing contents.

## [0.1.34] - 2026-11-13

- Add a Housing section menu with separate Queue and Favorites carousels, emoji navigation and a source refresh footer.
- Keep an unfavorited card visible for undo; combine Viewed/Favorite/source actions and remove collection switching from cards.
- Retain listing photos while using genuine text menus without placeholder media.
- Poll housing on quarter-hour boundaries without an offset; producer reminders are hourly.

## [0.1.33] - 2026-11-13

- Edit the clicked message for View queue, carousel, Home and empty/media transitions;
  preserve one screen ID and use a neutral strip when removing a photo is impossible.
- Keep compact captions in standard media layout, move position to the carousel
  keyboard and repair/read back missing keyboard markup.

## [0.1.32] - 2026-11-13

- Add an owner-only Home deck with Vibecoding placeholder alert and Housing queue.
- Browse current cards with Viewed/Favorite, source-named links and phone copying;
  keep carousel navigation separate from final Back/Deck exits.
- Pull only housing summaries/reminders for queue-enabled sources, with no
  individual apartment pushes or zero-found notifications.
- Keep review state behind the source API; preserve source cursors and receipts.

- Deliver optional photo/HTML cards with native clipboard buttons alongside
  unchanged legacy and Vibecoding notices; no incoming polling or callbacks.
- Retain presentation with queue/cursors and fall back to text on explicit photo
  rejection, preserving existing messages and delivery receipts during migration.

## [0.1.31] - 2026-11-13

- Rename the application and repository to Personal Notifier, preserving its
  Telegram identity, source cursor and successful delivery receipts.
- Pull housing events independently alongside existing Vibecoding notifications.
- Make production fully outbound-only: no commands, incoming update polling,
  buttons, callbacks, enrollment UI or startup notices. Links remain plain text.
- Separate container/configuration/state ownership from Vibecoding Core.

## [0.1.30] - 2026-11-08

- Lead notices with the session name and a readable outcome, use the compact path and web status colours, and count "messages in this run".
- Send the boot notice silently; outcome and question notices keep sound.
- Show readable statuses, matching markers and compact paths in /status.

## [0.1.29] - 2026-10-31

- Keep patched uv 0.13.4 in the dependency build stage only; remove unused
  global pip and build tools from the runtime image.

- Add GitHub-hosted checks and wheel builds with a pinned public Core integration fixture.

## [0.1.28] - 2026-10-29

- Replace the production Telegram entrypoint with a notification-only runtime.
  Reject executable intake, media downloads, lifecycle/settings/question actions
  and all legacy callbacks; permit only read-only owner activity/statistics.
- Add a fail-closed Core GET allowlist and URL-only links to exact web chats.
  Send metadata completion/question notices with model/effort/mode, duration and
  run input counts; do not forward prompt/answer bodies or captured files.
- Persist notification capture, counters and cursor atomically, retain known-send
  receipts across restart and keep notifier state independent of legacy queues.
- Report notifications-only capabilities for safe activation/rollback checks.

## [0.1.27] - 2026-10-26

- Queue service replies, including /auth and error notices, independently of navigation so a Telegram flood wait cannot block later controls. Retain unsent replies across restart and expire local service copies with the seven-day retention policy.
- Keep startup notification HTTP outside the UI lock and reserve callback acknowledgements for the independent worker so SDK handlers cannot delay navigation with another network acknowledgement.

## [0.1.26] - 2026-10-26

- Decouple durable Telegram intake, callback acknowledgements, ordered navigation and panel publication. Coalesce stale previews, skip unchanged panels, prioritize foreground interaction, and preserve input targets, read receipts and outbox acknowledgements across retries.
- Replace the conservative 3.1-second write interval with a shared 1.05-second private-chat budget while retaining durable Telegram flood waits. Process transfers independently across sessions and cancel local queued input on authorized Stop/Archive.

## [0.1.25] - 2026-10-26

- Restrict consecutive messages to the currently opened answer; never drain older partial answers after a newer result or while reading History. Resume unfinished delivery only for a matching current session and answer, and finish startup output before answer publication.

## [0.1.24] - 2026-10-26

- Apply one conservative chat-wide budget to sends, edits and cleanup, persist Telegram flood-wait deadlines, and keep polling/readiness independent of delayed startup output. Retain input and answer queues until Telegram permits writes again.

## [0.1.23] - 2026-10-26

- Finish started long-answer deliveries across session changes, menu navigation and restarts; restore previously cancelled undelivered parts within the seven-day retention window.
- Put Config, Details and History together on the first session row, with a full-width Stop row only while work is active.

## [0.1.22] - 2026-10-26

- Add optional per-request Telegram Mini App biometric confirmation with independent one-use SSH enrollment, device revocation, signed immutable requests, media previews, durable pending input and protection for session controls and question answers. Activation requires private trusted HTTPS and phone enrollment.

## [0.1.21] - 2026-10-25

- Display and answer asynchronous native questions using normal choice/free-text controls and Waiting state, including while the agent continues independent work.

## [0.1.20] - 2026-10-25

- Deliver complete long answers as consecutive persistent messages above the session controls, with durable per-part retries, session-scoped replay, and seven-day local retention.

## [0.1.19] - 2026-10-25

- Suppress completion notifications for the session currently open in chat or history, preserving background notices, durable deduplication and normal panel updates.

## [0.1.18] - 2026-10-25

- Show reasoning effort beside the model, rename history chapters to iterations, and quote published reasoning while preserving full conversation order.
- Return from history to the session dialog after accepted input, including follow-ups and question answers; preserve iteration boundaries until actual completion or confirmed interruption.

## [0.1.17] - 2026-10-25

- Fix missing agent replies in history by grouping complete execution iterations, including steering additions, questions and published reasoning, instead of splitting at every user input.
- Pack consecutive role blocks into readable pages, preserve complete published text, and map existing history cursors to the corrected chapters.

## [0.1.16] - 2026-10-24

- Replace role filters and the image gallery button with a dedicated chapter/page history reader, including inline request-scoped images and continuous page navigation.
- Restore Config beside Details and keep Chat history/Stop and Back/Deck as the remaining main session rows.
- Include elapsed work time and Open session in completion notices; keep the active panel below standalone notifications and file deliveries.

## [0.1.15] - 2026-10-24

- Simplify chat to title, model/status and agent output; use You/Codex/Updates and contextual Previous/Next/Now and Page controls. Clear stale format notices after accepted input.
- Expire local transport message/media copies after seven days, preserving pending input, active files and durable read/deduplication cursors.

## [0.1.14] - 2026-10-24

- Route registered image events through polling so originals reach Telegram automatically.
- Retry startup panel flood waits in the same process without repeating accepted readiness notices.

## [0.1.13] - 2026-10-24

- Group session details and journal entries, move model/effort/Plan controls into chat, and separate Request, Answer and Progress views with an always-live activity button.
- Show real account quota windows and Warsaw reset times in Main Deck and Limits.
- Start a captured new session for voice/text/images sent from a location's session list; preserve creation/input identities across fast input and retries.
- Send short durable completion notifications without marking results read.
- Deliver registered image originals and retain downloads in request-scoped session history galleries.

## [0.1.12] - 2026-10-24

- Send persistent owner startup notifications with bot/Core versions, host and Warsaw time, independently of the replaceable session panel.

## [0.1.11] - 2026-10-24

- Make Journal a full session switcher with execution, question, queue and durable read statuses; sort every session list by latest interaction.
- Show eight sessions per page with two rows of four numbers; add New/Edit controls and explicit archival with retained history/files.
- Restore the home emoji, remove selected-location details from Main Deck, and add Terminal beside Settings for service/version information.
- Separate exchange navigation from text-page navigation, repeat author/type labels across long queries and replies, and quote user input.
- Put Config/Details first and Pause beside exchange navigation; display approximate relative times in italic parentheses.

## [0.1.10] - 2026-10-24

- Fix incoming button/reply serialization of SDK link-preview defaults that could block all commands behind one update.
- Recover expired callback acknowledgements and detect stalled polling in health checks.

## [0.1.9] - 2026-10-24

- Add Main Deck unread-result counts and a paginated Journal with durable explicit-view acknowledgements.
- Notify the owner on bot restart while preserving the selected session and single-panel navigation.

## [0.1.8] - 2026-10-24

- Hide untouched empty session drafts from location lists while preserving their records and history.
- Use 👽 for Main Deck and Deck navigation, and show location names in bold with plain paths in parentheses on one line.

## [0.1.7] - 2026-10-24

- Render agent Markdown as safe Telegram formatting with readable table rows and balanced formatting across history pages; keep original messages intact.

## [0.1.6] - 2026-10-23

- Keep Stop available during voice preprocessing and refresh the transcript as soon as it is stored.

## [0.1.5] - 2026-10-23

- Accept Telegram voice recordings, preserve their captured session and show local transcripts in user history; video remains unsupported.

## [0.1.4] - 2026-10-23

- Show compact last-response ages and active-work markers in ten-session pages,
  with paired left/right controls and periodic visible-list refreshes.

- Remove manual location entry and archive browsing/reopening from the interface.
  Keep Config inside an open session and use Back-left/Deck-right footers on
  every screen. Recover an already-open retired archive view safely.

- Use Telegram's default Settings button styling while retaining its full-width
  first row.

## [0.1.3] - 2026-10-23

- Apply panel positioning to every message/command, including empty Stop and
  unknown commands, and refresh promptly after agent input is accepted.
- Animate active work with elapsed time and reasoning effort. Show public
  summaries as separated history blocks while hiding live code and tool output;
  preserve final answers and original user input.

## [0.1.2] - 2026-10-23

- Keep the active panel below new owner messages: Start/Menu, text and media
  relocate it to the chat tail while buttons and streaming edit it in place.
- Repair stranded panels from the durable inbox at startup. Retire old bot
  panels only after replacement succeeds, retry cleanup without duplicate sends
  and recover expired controls directly into Main Deck.

## [0.1.1] - 2026-10-23

- Add independent Kernel-compliant interactive release and atomic tag publishing,
  with one canonical package version and matching CLI/build metadata.
- Show the independently running Telegram and Core versions in Settings.

- Extract the working Telegram interface into its own private repository and
  runtime package, preserving UI, session routing and durable state.
- Add a separate image/container and per-boot readiness for one Remote Vibecoding
  Compose workspace with independently managed Core.
