# v1.17.78 — selective NewTube backports and Music controls

## Scope and status
Held follow-up to v1.17.77 on the existing Arena branch. This stage delivers reliability backports plus Music queue/repeat/download-management views. It does not replace feed/navigation, playback engine, session, downloader or queue ownership. It is not a complete upstream sync or full Metrolist parity release.

The local checkout initially contained a stale uncommitted v30-era snapshot. It was preserved in git stash before fast-forwarding the same session branch to its existing remote head `9f571cf`; nothing was applied from that old snapshot over the v77 baseline. The stash remains available. Existing v76/v77 source archives are retained.

## Pinned upstream review
NewTube `v1.17.2`, commit `a262b710b780e89da5b9a75f4a541cb3875aa30a`:
https://github.com/aleixrodriala/newtube/releases/tag/v1.17.2

Reviewed the 30-commit v1.17.1→v1.17.2 release delta against held zTube v77. Upstream and existing zTube LICENSE are MIT (copyright notice retained); attribution added to the source archive's THIRD_PARTY_NOTICES.md. No Metrolist implementation/assets were copied for the new views.

### Included
| Change | Adaptation / verification |
|---|---|
| Keep temporary quality across retry | Same-video reload preserves temporary video/audio picks; genuinely new item clears them. Engine format initialization prefers temporary video selection. Null new-video callback guarded. Upstream controller regressions included. |
| History update serialization | Added upstream HistoryUpdateQueue and tests; coalesces pending positions per video, including backwards seeks, and discards work from stale accounts. Kept zTube recovered-local exclusion so synthetic local IDs are not sent to online history. |
| Preserve completed remote watch status | Remote 100% is no longer replaced by stale local progress; upstream VideoGroupProgressTest included. Does not change feed content/navigation. |
| Safer download resumption | Adapted rather than replaced zTube's more developed transport. Duplicate range headers and range-on-200 rejected; learned total cannot change mid-download; declared range/body lengths checked before writes; overlong chunked range rolls back newly appended prefix; full response truncates only when first replacement byte arrives. Existing cancellation, bounded retries, small-artwork staging and unknown-total continuation retained. |

### Deferred deliberately
- Released SurfaceTexture / Android ≤10 mini-player restoration: needs a coordinated, separate pass over zTube's customized expand/return and Activity/browse texture ownership, not blind file replacement.
- HLS variant matching, missing-dimension labels, network bandwidth handover, live-DASH/cache changes.
- Older-Android search focus, Channels return, Chapters tap guards, avatars, DeArrow refresh and translations.
- Proxy/authentication/token/security-related changes are outside this stage.

Do not describe the deferred changes as imported, fixed or tested in zTube.

## New Music queue
- Adaptive sheet shows Now playing and the existing owner's upcoming items; playback history is not exposed as removable upcoming content.
- Upcoming items can be moved up/down or removed. Current item/history never change through those edit buttons.
- Mutation uses Playlist.replaceUpcoming with expected object-identity snapshot and expected current item. Stale queue/current refreshes with a message rather than applying the old action.
- Selection revalidates identity and passes the original Video to the existing presenter with fromQueue. Selecting current does not reopen/restart playback.
- Empty queue does not promise that recommendation autoplay is disabled; the message explicitly refers to playback behaviour.
- Tests use actual Playlist mutation to cover reorder/removal, stale edits, stale autoplay selection, original-object selection, empty owner and current protection. Native capture added.
- Queue viewport is bounded to remaining sheet space (short-landscape layout regression added). Music management sheets dismiss on transition to ordinary video. Queue sheet refreshes on open and actions; it does not poll continuously. External changes while open are rejected/refreshed on the next action, not guaranteed to animate live.

## New Music repeat/playback-behaviour sheet
- Opening the sheet does not mutate settings.
- Continue playback maps to existing PLAYBACK_MODE_ALL: queue/playlist/recommendation continuation, **not a newly invented loop-the-queue mode**.
- Repeat this song maps to PLAYBACK_MODE_ONE.
- Queue or playlist only maps to PLAYBACK_MODE_LIST: stop when explicit queue/playlist ends, without recommendation fallback.
- Other existing pause/close/reverse modes remain accessible through the existing options owner. A legacy mode is not falsely selected as one of the three primary choices.
- Native capture review initially found platform-grey controls; replaced them with Music tonal surfaces/ripples, rounded spacing, dimmed disabled actions and an accent current-queue card. Fresh final targeted native renders were reviewed; see validation.
- RadioGroup enforces single selection; callbacks use existing PlayerData/button/session state. Tests cover exact values, initial selection, legacy-mode preservation and native rendering.

## New Music download management
- Dedicated adaptive view for an existing Music download; new downloads still use the existing format picker.
- Shows status and relevant share/retry/cancel/remove-or-delete/import-lyrics actions, delegated to DownloadMenu/MobileDownloadService/LyricsFilesActivity.
- Checks Music/video identity and exact registry object before actions; retries/shares/cancel/delete also check live item state.
- Delete/removal requires confirmation and rechecks identity/state at confirmation time. Recovered items retain existing read-only removal semantics and label.
- Registry listener is removed on dismiss. Same-state progress updates only change text, avoiding repeated reconstruction of action buttons. State transition rebuilds the view.
- View tests verify action availability and dispatch/recovered label plus a native render. These are not real storage, network, permission or Activity-lifecycle tests.

## Preserved invariants
- MobileBrowseActivity and BrowsePresenter byte-identical to v77; no replacement Home/Search/Downloads/You or standalone Music route.
- Manifest and module build files unchanged. No new dependency, player, playback service or network client in Music views.
- Existing caption-routing archive tests remain required. No normal-video CC-to-Lyrics change.
- Queue/repeat/download UI has no provider/account/network ownership. Existing Music origin, retry isolation and restoration handling retained.
- v77 covered-loop/paused-polling optimization retained; running timer scheduling and lyrics follow loop unchanged.
- Shuffle, overflow/More, artwork track-swipes, rotating artwork, EQ, visualizer and system PiP not introduced.

## Validation
Reliability-only source `da5044e`, run `53000922971`: **1492 tests, zero failures/errors, one skipped**, plus build/signature/inventory/runtime gates. This is not final combined UI evidence.

Local combined-source archive suite: **32 checks passed**; runtime-surface audit passed (220 mobile Java / 267 mobile XML). Resource XML parsed, source archive CRC valid, no baseline source files deleted. Combined pre-audit UI source `16865fb`, run `53001463869`: **1508 tests, zero failures/errors, one skipped**, plus build/signature/inventory/runtime gates. Initial queue/repeat/download native captures were reviewed through transport `53003092610`; default-grey styling was corrected afterward. Final source `59ec8b4778f54072fd11841877ae9e7106eb88a3`, run `53003317928`: **1513 tests, zero failures/errors, one skipped**; build/signature/inventory/runtime gates passed. Includes constrained queue height and all four later transport regressions. Foundation `53003317946` and independent recognition smoke `53003317948` passed.

Fresh render transport `53005122207` succeeded and supplied 13 fixtures from build `53003317928`. Targeted visual review covered final queue, repeat, download-management, landscape player and expanded lyrics. Music tonal controls replaced the earlier grey defaults, current queue item is distinct, primary labels remain readable and playback/lyrics footer structure remains intact. Remaining eight fixtures were transported but not newly inspected in this final review. These are synthetic view captures, not phone screenshots or Activity-sheet/inset integration evidence.

Final archive SHA-256: `62bdce15bbf0518b0bb607491767cd6eda88f169383f93092fa270d1122bd86f` (5,871,096 bytes). Built CI APK SHA-256: `918a574c13f2c736ce145ebb4b10020d9bce4479ab85e29feb981c112f5b4aaf`; signer matches pinned baseline. RELEASE_HOLD present. No new APK publication claimed.

## Remaining important work
- Music mini-player redesign and the deferred upstream surface fixes remain outstanding. Do not claim the originally proposed queue+mini-player phase is complete.
- Real phone Music/video transitions, nested routes, queue interactions while autoplay changes, captions, background/audio focus/Bluetooth, screen insets, keyboard, large fonts, upgrade/offline grants and file actions remain unverified.
- V3 saved-record downgrade limitation inherited from v76 remains; no downgrade migration added.
- Collection-download verified Music provenance, richer lyrics/providers, exact typography/motion/palette parity and real-artwork quality/metadata selection remain incomplete.
- No measured RAM/PSS/battery improvement is claimed.
- Queue/repeat views have targeted native behaviour tests and download view has action-visibility/dispatch tests; real Activity-to-service action integration, listener removal under all lifecycle paths and confirmation callbacks have only source/archive review here.

RELEASE_HOLD remains. Stable publication and PR merge are separate from successful CI or artifact availability.
