# Music player UI adaptation — existing feed preserved

## Latest user scope
Keep the Music feed intact. Adapt **only the player UI** from Metrolist's design; do not revive the standalone Music screen or replace the app's navigation/catalog/account stack. This supersedes the earlier whole-section redesign scope for this iteration.

## Reference examined
MetrolistGroup/Metrolist pinned at `585c28bf6beb9a6933e3f53ebd94a63e1ff69dd7`. Downloaded a 53-file review set (29,995 lines including licence) covering shared player, queue, lyric components and Android/shared mini players. Inspected relevant layout/control, sizing, artwork provenance, lifecycle, seek and presentation policies. This is not a claim that every upstream line or optional feature has been independently verified.

Relevant upstream files under `shared/src/commonMain/kotlin/com/metrolist/shared/ui/`:
- `player/PlayerScreen.kt`: presentation/session coordination and screen visibility.
- `player/PlayerLayout.kt`, `PlayerLayoutMode.kt`: artwork-first portrait, constrained/two-pane landscape, scrolling when vertical space is insufficient.
- `player/PlayerTrackPresentation.kt`, `PlayerArtworkHandoff.kt`, `PlayerBackgroundTransition.kt`: track/art matching, cancellation, sparse metadata and lifecycle.
- `player/PlayerProgressSlider.kt`: duration guards, track-keyed seek state, live behaviour and active-only updates.
- `player/PlayerBottomControls.kt`, `QueueScreen.kt`: transport/secondary controls, repeat, lyrics and queue entry points.
- `player/PlayerArtworkSwipePolicy.kt`: optional artwork gestures. Deliberately not adopted: preserve the user's no-content-swipe boundary.
- `components/lyrics/*`, `components/MiniPlayer.kt`: lyric timing/follow/lifecycle and mini-player separation; keep zTube's existing implementations rather than invent provider parity.

Metrolist is GPLv3. No upstream implementation/assets are copied into zTube. The new native Android View code is independently written; this is a **design/behaviour adaptation, not a literal Compose import or pixel-identical fork**. No licence claim is changed.

## Implementation boundary
- `MusicPlayerPolicy`: activates the presentation only for explicit original Music group/section provenance. No title/uploader guessing. Same-track sparse retries preserve presentation; explicit regular contexts and other bare videos do not inherit it.
- `MusicPlayerPanel`: artwork-first portrait/two-pane wide layout, title/artist, guarded seek/times, previous/play/next, actual Like/download/repeat state, Lyrics/queue/sleep actions. Placeholder/error artwork, visible buffering/playback errors, light/dark theme and compact scrolling are included.
- Attached inside the **existing** `MobilePlaybackActivity`; no second Activity, ExoPlayer, service, queue, feed or account system. Controls call the existing presenter, rating/download actions, native repeat/queue picker and lyrics/sleep sheets.
- Video renderer is disabled only while artwork presentation/background/audio mode requires it; no persistent preference is changed. Regular playback re-enables it according to its own state.
- No manual switch on arbitrary video. No rotating artwork, visualizer, EQ, Shuffle or system PiP. Native video gear cleanup is preserved.
- Music panel has no content-swipe listeners. Existing navbar/feed navigation is untouched. Existing in-app mini player remains; the Music presentation reports audio-only state to its existing artwork fallback (avoiding a black disabled-video surface). Music Back minimizes in either orientation. This iteration does not replace its feed-embedded UI.
- No provider/account-sync changes or promises: this is the existing Music feed, including its existing limitations. Nested screens lacking explicit Music provenance use the ordinary player rather than guessing.

## Validation and remaining limits
- Automated tests cover origin isolation, sparse retry/regular-video reset, seek overflow/clamping/live guards, responsive-mode thresholds, metadata replacement, real host callback dispatch, external state refresh, visible errors, rebuild-without-playback commands, lifecycle polling disposal and compact/wide sizing.
- Native Robolectric light/dark portrait and wide rendering is captured for visual review. These are synthetic layouts with bundled placeholder artwork, **not device screenshots or authenticated playback tests**.
- Archive guards pin the existing browse/feed/navigation files byte-for-byte and forbid standalone Music reactivation/new playback engines.
- Android CI compilation/signing/full regression tests and captured render must pass before delivery. Device touch, network/provider, cutout/gesture navigation and actual account behaviour still need phone verification; do not call this perfect parity.

### Latest verification status
- Source `2d9e5eccf1d3c7ae371c6050493cf66d87c96237`; source ZIP SHA-256 `064715317203e2bc6a2a1561b88097c4e0b70a5072084a3589b61ddedaf16216`.
- Android build, signing/certificate verification, APK inventory and removed-runtime audit succeeded in run `49564647892`. Music foundation contracts and live Shazam smoke workflow passed.
- All 25 local archive/contract tests pass; 215 mobile Java files parse without syntax errors.
- Light/dark portrait and wide synthetic native renders reviewed: Play contrast and compact artwork clipping corrected. Latest renders are byte-identical to the reviewed captures. These are not phone screenshots.
- Native-metrics artwork viewport regression passes in the latest executed mobile suite. That attempt executed 1041 tests with two infrastructure failures fetching Robolectric Android 13/14 JARs and one skip; it is **not a full passing suite**. The retry failed before test execution resolving Maven dependencies (including JUnit). Release remains blocked; no 1.17.72 release published.
- Full mobile/shared green run and real-device playback/touch/inset validation remain outstanding. No claim of exact Metrolist parity or exhaustive upstream review.

### Release verification — completed
The final attempt of [Android CI run 49564647892](https://github.com/ZahidIUBAT/zTube/actions/runs/49564647892) passed the complete mobile/shared suite: **1405 tests, 0 failures, 0 errors, 1 skipped**. This supersedes the dependency-download blockers above. Compilation, signing/certificate verification, APK inventory and removed-runtime audit passed. Music foundation and live Shazam workflows also passed on source `2d9e5eccf1d3c7ae371c6050493cf66d87c96237`.

Published **v1.17.72 as a prerelease**; stable latest remains v1.17.68.
- [Download ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.72/zTube-1.17.72-arm64-v8a.apk) — 48,555,265 bytes.
- APK SHA-256: `efec8b63a50b914cb5dd6e4b4bbebd5379f3508e64e827eea19d3705678f5bd8`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` (matches baseline).

Synthetic light/dark portrait and wide renders were reviewed. Real-phone playback, touch, inset/cutout and account/provider behaviour remain unverified; no exact-parity claim. Existing Music feed/navigation and v71 cleanup are retained.

## Screenshot-driven v74 follow-up
The user supplied Metrolist references with artwork-adaptive colors. Work now includes locally sampled tonal roles, Share/heart metadata actions, labelled wide transport, buffered seek with a narrow tall handle, grouped bottom controls, embedded existing lyrics above retained transport, and a Music-only supported-range hour/minute sleep dialog. No shuffle/overflow was restored. Unsupported fade/expiry-then-finish/default timer options are omitted. See `RELEASE-1.17.74.md` for source identity, actual test failures/fixes and current Maven download release blocker. v74 is held, not released or claimed as exact parity.

## v74 lyrics completion and stable-release approval
The earlier v74 hold/download-blocker notes are superseded by source `818aa312160e7b8533d4bf3155fc1468017fe769`, run `49673384067`: full mobile/shared regression **1433 tests, 0 failures/errors, 1 skipped**. Updated lyrics controller includes guarded matching/caching/manual selection, timed/plain states, retry, line seek/offset, manual-scroll suppression and automatic/explicit follow recovery. Real embedded-player lyrics and standalone lyrics synthetic renders were reviewed. Publication-only flags have been removed for the user-requested stable release, subject to a second full gated build. See `LYRICS-PLAYER-REVIEW.md` for scope/limits and `RELEASE-1.17.74.md` for final artifact identity.

Full stable v1.17.74 is now published: source `cf289636dcbc33ec4d8ae7b17e24d21b166b62e3`, final run `49674689745`, 1433 tests / 0 failures/errors / 1 skipped. Signing/inventory/runtime checks passed; six final synthetic captures match reviewed bytes. Release API confirms latest stable v1.17.74. Earlier preview/hold status is historical; device and exact-parity limitations still apply.

## v75 phone regression correction
The overlay CC tap was incorrectly wired to Lyrics even for ordinary videos. Restored `toggleCaptions()` (and retained long-press caption picker), restricted Lyrics gear entry to explicit Music presentation, and guarded the lyrics-sheet function itself. Added archive regressions for both routing boundaries. Music-only connected controls and centered transport were refined and six native renders reviewed. v75 final run `51511909085`: 1434 tests / 0 failures/errors / 1 skip; stable release published. Music browse/navigation remains byte-pinned. This does not establish full Metrolist parity or replace phone caption testing.
