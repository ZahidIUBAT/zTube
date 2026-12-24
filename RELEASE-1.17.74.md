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

## Published full/stable release
- Source: `cf289636dcbc33ec4d8ae7b17e24d21b166b62e3`.
- [Final CI 49674689745](https://github.com/ZahidIUBAT/zTube/actions/runs/49674689745): success, **1433 tests / 0 failures / 0 errors / 1 skipped**. All signing/inventory/runtime gates and foundation/live-Shazam workflows passed.
- [Download ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.74/zTube-1.17.74-arm64-v8a.apk) — 48,560,775 bytes.
- APK SHA-256: `868e92172d06d362d0d4ec6094b92bfc4b820f874ed2a85c6d1ceaa8f11b92cb`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` (baseline match).
- Source ZIP SHA-256: `dc1b01801a71a6aa7699ce58d9b39e71474f3f12cfd605419cfb9fef794a638b`.
- GitHub's uploaded APK digest matches the CI-verified checksum. The checksum asset's upload digest matches the expected checksum-file contents; direct asset download from this sandbox encountered its known redirected-host EOF limitation.
- Six native captures from the published-source run are byte-identical to the reviewed captures: portrait, dark, wide, adaptive, lyrics, lyrics inside the real player. Evidence transport does not replace phone validation.
- Release API confirms `isDraft=false`, `isPrerelease=false`; latest stable tag is **v1.17.74**. Earlier v74 hold/blocker notes are superseded by this result.
