# zTube 1.17.74 — adaptive Music player and synchronized lyrics

Full/stable release candidate. Existing Music feed/navigation and v71 video cleanup are retained. No standalone Music catalog, replacement engine or account system is enabled.

## Player
- Artwork-derived tonal background, surfaces, text, controls and system-bar inset colours. Bounded software-bitmap sampling rejects borders/transparent samples, with a neutral fallback and tested contrast roles.
- Large artwork, Share/heart beside metadata, labelled wide Play/Pause/Replay, rounded previous/next, buffered seeking and grouped queue/sleep/lyrics/repeat/download controls.
- Existing presenter, rating/undo, share, download, queue and repeat chooser callbacks remain the owners of their actions.
- Music-only hour/minute sleep picker uses the existing 1–120-minute timer, end-of-song and cancellation. Unsupported advanced fade/finish-after-expiry/default options are not shown.

## Lyrics
- Embedded synchronized lyrics retain playback controls, seeking, track metadata and miniature artwork.
- Active-line emphasis, distance fading and automatic following. Manual drag/fling pauses following; Follow playback resumes immediately, or follow resumes five seconds after scrolling stops.
- Tap-to-seek respects per-track timing adjustment, current duration and track identity. Plain lyrics do not fabricate timing/highlights.
- Local UTF-8 LRC/text import and bounded offline cache; source attribution, persistent timing adjustment/reset, manual search/selection and deletion.
- Conservative automatic LRCLIB matching: unique title/artist/duration match, timed preferred, unique plain fallback, no ambiguous automatic selection. Automatic lookup can be disabled; only title/artist are sent, not audio/account information.
- Loading, waiting-for-duration, unmatched, empty and failure states with retry. Track/generation checks guard network results, manual selections and deletion; hidden/detached views stop work and reject stale callbacks.

See [lyrics implementation/QA review](LYRICS-PLAYER-REVIEW.md) and [player adaptation review](MUSIC-PLAYER-UI-REVIEW.md).

## Validation and release approval
- Source `818aa312160e7b8533d4bf3155fc1468017fe769`, [CI 49673384067](https://github.com/ZahidIUBAT/zTube/actions/runs/49673384067): **1433 tests, 0 failures, 0 errors, 1 skipped**. Android compilation/signing, baseline certificate match, APK inventory and runtime-removal audit passed. Music foundation and live Shazam smoke workflows passed.
- Native synthetic renders reviewed: light/dark, adaptive red seed, wide, synchronized lyrics alone and synchronized lyrics inside the actual player. Artwork, metadata/miniature cover, active line, seek and transport fit the captured layouts. These are not phone screenshots.
- 25 local archive/contract tests pass. Runtime audit: 217 mobile Java/267 XML; mobile AST parse: 217 files/0 errors. Feed/navigation file identities remain pinned.
- Recurrent Central throttling addressed with Google's HTTPS Maven Central mirror and branch/runtime dependency caching. Dependency coordinates/versions and all release/test/signing gates remain unchanged.
- A real visibility/polling regression found during lifecycle tests was corrected using explicit window visibility callbacks; tests also cover hide/resume, stale deletion and actual ListView follow interactions. No assertion was disabled or excluded.
- Publication-only `RELEASE_HOLD` and historical `MUSIC_PREVIEW` flags removed after tests/render review. The final publication run must pass all gates again; its identity/checksum is recorded below when published.

## Honest limits
Lyrics coverage depends on LRCLIB or imported files. No live LRCLIB availability test, phone touch/cutout validation or authenticated provider/account validation is claimed. Word-level karaoke, translation/romanization providers and Metrolist's full lyrics editing/sharing suite are not implemented. This is an independent native design/behaviour adaptation, not pixel-identical or complete upstream parity. Shuffle and overflow remain excluded.
