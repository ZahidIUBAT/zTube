# zTube 1.17.18 — loading transition maintenance

Date: 2026-12-11

## Baseline

Built on the 1.17.17 source from this branch. Its GitHub Actions run completed successfully: https://github.com/ZahidIUBAT/zTube/actions/runs/48835119675 . The user reports that its APK installed over the previous version and appears to work correctly. That is useful device feedback, not an exhaustive functional or performance test.

## What to expect

Same app layout, player, account, downloads, and settings. This is a small Home/Search loading-state reliability release, not a redesign.

- Loading placeholder reveals now remove their pre-draw listener and pending callback when they finish, time out, or the list detaches. Previously a timeout could leave a listener registered until another draw occurred.
- Navigation away from a pending reveal restores the list item animator instead of allowing the delayed reveal to run afterward.
- Both the immediate reveal path and fade completion check whether the originating load is still current. An old fade completion must not hide the placeholder for a newer load.
- Hidden placeholder containers/windows remove their delayed shimmer callback, and the draw path checks ancestor visibility. This avoids that pending redraw work while hidden; this release does not claim measured battery savings.
- Three Robolectric regression tests added for obsolete requests, timeout restoration and detach cancellation.

No dependencies added or removed. No signing, package ID, network stack, codec, download, or playback behavior changes intended. Existing accessibility support retained.

## Please check on the phone

1. Open Home and Subscriptions, switch quickly between them while cards load, and return. No stuck loading blocks or missing cards.
2. Search, then submit a different query quickly while results are arriving. The latest query should retain its own loading state and show its results normally.
3. Go back or open another screen during loading, then return. Cards should still appear normally.
4. Repeat once on a slow connection, where placeholder transitions are easiest to see.
5. Briefly sanity-check play → minimize → restore and background playback for regressions.

If something fails, report the screen, exact sequence, connection type and whether backing out/reopening fixes it. A short screen recording is especially useful for transition glitches.

## Checks completed here

- Java syntax parsing passed for both modified production files and the new test file. This is not Java/Android compilation.
- All 258 mobile source XML files parsed.
- ZIP CRC check passed for all 1,403 files.
- Verified version 1.17.18 / 11718, required workflow paths and executable gradlew.
- Packaging excludes signing-key file types, checked-out source modules and generated build/Git folders.
- Compared archive against 1.17.17: four changed files (version, changelog, two Java files) and one added test file.

Android build and Robolectric tests were not run locally (Java/Android SDK unavailable). The existing release workflow builds the APK but does not run unit tests. In a configured environment, run `./gradlew :smarttubetv:testStmobileDebugUnitTest`. Actual transition behavior and smoothness need installation feedback.

## Artifact

- `zTube-v1.17.18-Source.zip`
- 12,250,746 bytes; 1,403 files under `zTube/`
- SHA-256: `84852213b8aa90cbaa67cd2b9b63cf92dc1416980971194966c9ffbe2a0b8251`

1.17.17 source remains in the repository as the immediately previous, user-tested fallback. The workflow selects 1.17.18 by its higher internal version.
