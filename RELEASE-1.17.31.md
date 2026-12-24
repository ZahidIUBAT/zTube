# zTube 1.17.31 — translucent Browse chrome

## Changes

- Removed the opaque reserved backing below the Browse navbar: the feed now extends behind the navbar/gesture area instead of ending above a solid blank band.
- The floating pill remains the only app navbar. Its system-navigation/cutout clearance is an **external bottom margin**, rather than extra padding stretched inside its rounded background. Removed its downward translation and drop-shadow elevation.
- The pill surface is translucent. A decorative bottom scrim fades from transparent above the navbar toward the display edge; a matching top scrim fades from the toolbar toward the feed below. No real-time blur or capture loop was added.
- Removed the title label's solid background. Top controls are layered above the fading scrim and scrolling content.
- Feed and You-panel content can scroll under both overlays. Top/bottom padding keeps the first and last rows reachable above/below the controls; the pull-to-refresh indicator is offset below the toolbar.
- Android status/navigation controls are not hidden. On Android 8.1+ the Browse system navigation background is transparent; Android 10+ system navigation contrast enforcement is disabled for this window. Older systems retain the existing safe system-button background.
- Continuous navbar scrubbing from 1.17.30 is preserved. Other screens' window/bar policies and playback/PiP are unchanged.

The layout intentionally uses theme-tinted alpha gradients, not true background blur. These changes address the app backing seen in the supplied screenshot; OEM/Android system gesture handles remain system-controlled.

## Verification

**Passed:** signed release build, release identity, packaging inventory, runtime-surface audit, and comprehensive mobile/shared tests.

- Version **1.17.31 / 11731**, ARM64-only non-debuggable release.
- [Download the verified APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/48944019610/artifacts/16603554041); extract `zTube-1.17.31-arm64-v8a.apk`.
- [Successful CI run, attempt 2](https://github.com/ZahidIUBAT/zTube/actions/runs/48944019610), source commit `9badefba990883a82c619b6e27e278340368547d`.
- **1,205 tests passed**, zero failures/errors, one existing opt-in offline benchmark skipped (1,206 total).
- [Successful regression reports](https://github.com/ZahidIUBAT/zTube/actions/runs/48944019610/artifacts/16604099098).
- APK SHA256: `6142403a52d9a286a46b5f34d180b0b48a3d76ea9c4b79b0cfd980effcd59914`.
- Signer SHA256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured and baseline-pinned key checks passed.
- Source archive SHA256: `27bdb1b516e2ca029e1dc8ad52fe6bbb2bfde2c043b6daad467fdbc38e0c4528` (1,362 files; 5,471,216 bytes).

The initial attempt's test dependency download was rate-limited by Maven Central (HTTP 429) before tests ran. No tests were disabled; the failed job was rerun successfully. Use the APK artifact linked above from the successful retry, not the earlier same-named candidate.

New layout regressions cover full-height content constraints, safe first/last-row padding without cumulative insets, decorative/non-clickable gradient overlays, and scrim resizing with navbar/inset height. Local Java/XML syntax and nine release-verifier tests passed. Mandatory removal audit: 165 mobile Java / 251 mobile XML files.

No screenshot was rendered on a physical Android device here. Device follow-up: light/dark mode, floating/standard navbar, scrolling first/last cards, You panel, pull-to-refresh, tap/long-press/continuous navbar drag, three-button versus gesture navigation, rotation/cutouts, and return from player/PiP. Check that Android system controls remain readable.
