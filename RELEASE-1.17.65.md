# zTube 1.17.65 — saved local queues

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.65/zTube-1.17.65-arm64-v8a.apk)

## Use

Player gear → **Manage local queue** → **Saved queues**.

- **Save current queue:** capture current item plus the loaded upcoming local tail, excluding playback history. Give it a name and confirm. Snapshot is captured when Save is tapped; later playback changes do not silently change the saved contents.
- Tap a saved queue to preview its ordered titles and exact video IDs. Availability is explicitly **not checked** in the preview; titles can be stale.
- **Play now:** a second confirmation explains that the local queue and its history will be replaced, without Undo. Load the first saved item through the existing presenter/player, using normal resume/live policies. No saved playback position is stored or forced.
- **Append:** confirm, keep current playback/history, append new IDs in saved order, skip IDs already anywhere in the local queue (including history/current). Report how many were appended. A zero-new-ID append is a safe no-op.
- **More → Rename saved queue:** edit name and confirm. **More → Delete saved queue:** separate explicit deletion confirmation. Deleting does not affect active playback, account playlists or downloaded media. Duplicate display names are allowed; stored keys are independent.
- **Refresh:** reload saved entries. After a stale active-queue rejection, reopen the preview to capture a fresh playback snapshot.

Only the local, already-materialized snapshot is saved—not the full remote playlist, Mix, autoplay catalog or continuation tokens. Save does not fetch more items. Normal repeat/shuffle/autoplay settings remain authoritative: actual playback order can differ under shuffle, repeat-one can repeat, and remote/autoplay continuation may add more items after the local tail. Appending does not disable any of these behaviors.

## Scope, availability and persistence

The app-private AtomicFile `saved_queues.json` stores a versioned `ztube-saved-queues` envelope with queue keys/names and item IDs/display titles. It survives ordinary process/app restarts; clearing app data or uninstalling removes it. No import/export UI or cloud synchronization is added in this batch. No broad storage permission or new online provider request is introduced by saving/listing/previewing; explicit playback uses the existing online engine/account routes.

Saved data is plain text in app-private storage, **not encrypted**. No audio, downloaded-file URI, format/stream URL, account credential, remote playlist ID, chapter timing or current position is deliberately stored. Local-file playback is unsupported; save refuses local/unidentified items rather than misrepresenting them as restorable online videos. ID-only restored items carry no remote playlist context and are marked as local-queue selections.

Limits: **20 saved queues, 300 unique video IDs per saved queue, 80-character names, 200-character display titles, 4 MiB saved-data file**. Title snapshots longer than 200 characters are shortened; IDs and item order are not truncated. Repeated video IDs in a saved snapshot are refused, not silently discarded. The active Playlist has a lower device-dependent capacity (50 on low-RAM configurations, otherwise 300), including retained history during append. An oversized/stale load is rejected before mutation; no partial append/replacement is intentionally applied.

This release does **not** preflight YouTube availability or provide verified per-item unavailable badges. Each preview explicitly says availability has not been checked and shows IDs, including when a title is missing. Deleted/private/region-restricted/offline items use existing playback error/recovery/skip behavior when opened. There is no guarantee every saved item is playable; no provider/account/region behavior was device-tested. No second player/service/media session is introduced.

## Integrity and lifecycle audit

- Store reads/writes/rename/delete use a serial IO executor and synchronized store operations; UI callbacks are guarded for dismissed/destroyed/finishing hosts. File schema, version, counts, key uniqueness, exact string IDs, duplicate IDs and bounded names/titles are validated.
- Corrupt/unknown-format saved data causes an error; saving refuses to replace it with an empty default. AtomicFile recovery includes existing `.bak` data. A failed save does not deliberately clear prior entries; this is not a physical power-loss/durability certification.
- Rename/delete re-read the store and refuse missing keys or a changed expected name rather than recreating/deleting a renamed stale entry. Saved contents themselves are immutable snapshots; no edit-items/automatic resave API exists.
- Play/append capture the active Playlist identities/current pointer when the preview opens. Re-check those identities/current pointer before any playback mutation. Playback advance or an external queue edit rejects the action; the user must open a fresh preview.
- Play replacement validates all items and active capacity before clearing the old list; append goes through the existing guarded tail replacement. Current/history are preserved for append. Earlier editor Undo is discarded/refreshed after append; saved-queue loads do not claim a new Undo operation.
- Both queue sheets use the existing responsive tool-sheet styling and player sheet presentation/landscape tracking. Rename/delete/preview confirmations use the shared Material dialog overlay. Physical keyboard, touch, themes and landscape behavior still need phone checks.
- Explicit Play now switches to a new item through the existing loader, so the previously shipped end-of-current-item timer cancels on a different video ID. Appending does not switch the current item or cancel that mode. Existing fixed countdown/inactivity policies remain in force; this release does not promise to override them.

No navbar gesture/transparency, account playlist, notes schema/backup, lyrics/caption provider, Shazam engine or media-session architecture change. Further EQ work remains skipped.

## Validation

- [Build 49337919840](https://github.com/ZahidIUBAT/zTube/actions/runs/49337919840): signed ARM64 compilation, signing pin, APK inventory, runtime audit, comprehensive mobile/shared regression suite and public Release upload passed on the first attempt.
- **1,615 tests total: 1,614 passed, 1 skipped, zero failures/errors.** All 35 new saved-queue store/action tests passed. These are model/storage tests, not physical playback/UI tests.
- [Live Shazam fixture 49337919827](https://github.com/ZahidIUBAT/zTube/actions/runs/49337919827): passed; Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Not a physical microphone or saved-queue progression test.
- APK **48,585,969 bytes**, SHA-256 `46d89af3a3a08ccb30702762e621346df802818ebe7cfe54f5266e843a0437f1`; public asset digest matches build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.

Local runtime-surface audit: **214 mobile Java / 268 XML**. Release-verification tooling: **nine tests passed**. **35 new saved-queue tests** cover storage round-trip/Unicode, names/item/queue bounds, corrupt-store refusal and AtomicFile recovery, stale rename/delete, duplicate names/keys/IDs, immutability, current+tail capture, local-file refusal, display title shortening/fallback, restored metadata isolation, append order/dedup/current/history safety, stale playback guards, replacement/current selection, empty queue startup and capacity failure without partial mutation.

Source commit: `c013740091d32ff5962b2a8b7f9e6636df6ee9fc`. Archive **5,869,367 bytes**, SHA-256 `2258a4897f0cd50badf5ce3922485d1b25785b87938a67dd6e6a0844f6f93d6d`; 1,476 entries. CRC/version/workflow equality and mobile XML parsing passed.

## Phone checklist / honest limits

No physical phone/emulator end-to-end queue playback, unavailable-provider, storage-failure or screenshot test was performed here. Model tests/source wiring review are not proof of actual queue progression, OEM lifecycle or audible playback.

1. Start a short online video with several loaded upcoming items. Save with a name; confirm ordered current+tail preview and no history. Restart the app and reopen Saved queues while in playback; verify persistence.
2. Play now, confirm replacement, verify the first item opens through the existing player and saved order progresses under a non-shuffle mode. Check resume/live policy rather than expecting a forced start position. Old local history is gone; account playlists are untouched.
3. Append while playing: current audio continues; history/tail remain; new IDs append in saved order; existing IDs anywhere in the queue skip. Check counts, duplicate-only append and preserved repeat/shuffle settings.
4. Leave a preview open until playback advances or edit the local queue through another path; Play/Append must reject stale snapshots without clearing/appending anything. Reopen preview and retry.
5. Rename then confirm; delete then cancel/confirm; verify another queue with the same name remains independent. Test activity rotation/background and dismissal during IO, then Refresh/reopen for actual saved state.
6. Test a saved removed/private/region-blocked video using disposable data: preview must not falsely label it available. Playback should use the existing error/recovery path. Check IDs can identify the failed item. No unavailable badge/preflight is promised.
7. Check unsupported local/duplicate-ID snapshots, 20-queue limit, active low-RAM capacity and unwritable/corrupt saved storage. No partial queue replacement/append or silent data reset; use disposable test data for fault tests.
8. Check light/dark/Pure Black, large fonts, long names, missing titles, portrait/landscape, keyboard and scrollable previews. Recheck queue bulk/Undo, lyrics/imported captions, all-notes backup, sleep modes, PiP/notification and Shazam.
