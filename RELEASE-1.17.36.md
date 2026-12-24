# zTube 1.17.36 — more responsive navbar swipes, including Search

## Changes

- Halved the drag distance per tab: **half a visible tab width**, with a **24dp minimum**, replacing a full tab width / 48dp minimum. This changes the distance threshold, not measured touch latency or animation frame rate.
- Keep the existing horizontal-direction threshold and vertical-intent lock to avoid accidental tab switching while scrolling. Continuous movement, reversal, boundaries, RTL and disabled/hidden item handling remain.
- **Search now participates in navbar swiping.** From Home, swipe toward Search (left in the normal LTR layout) to open the existing Search screen. A sufficiently long drag from another tab can also reach it.
- Search remains an action rather than a feed tab: the previous tab stays selected for return. Once reached, the current gesture is consumed before opening Search; later MOVE/UP events cannot launch duplicate Search screens. A new tap/gesture can open it again normally.
- No per-motion list allocations, velocity/fling navigation or global gesture interception added. Only gestures starting in the navbar are handled. Search's own editing/keyboard screen and Android Back behavior are unchanged.
- Status tint/fade height, square selected-tab highlight, navbar styling and personal shortcuts are unchanged.

## Verification

**Passed:** signed non-debuggable ARM64-only release build, package/version/signing identity verification, actual APK inventory, runtime-surface removal audit and comprehensive mobile/shared regressions.

- **Version 1.17.36 / 11736**.
- [Download APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/48956327854/artifacts/16609990040); extract `zTube-1.17.36-arm64-v8a.apk`.
- [Successful CI run](https://github.com/ZahidIUBAT/zTube/actions/runs/48956327854), source commit `ebf09f8f05a96cd160fa08791790fda8c87c8ee1`.
- **1,215 tests passed**, zero failures/errors, one existing opt-in offline benchmark skipped (1,216 total).
- [Regression reports](https://github.com/ZahidIUBAT/zTube/actions/runs/48956327854/artifacts/16608984628).
- APK SHA256: `971b65594254c155deb0cff6bd6dd10d24d96da86f71d40e510295f9aa20c136`.
- Signer SHA256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured/pinned key checks passed.
- Source ZIP SHA256: `e3d773009034536b739684915ed02fad756437e139c0160a279814b824add50d` (1,365 files; 5,474,671 bytes).

Local gesture Java syntax, source ZIP CRC/version/parity and nine release-verifier tests passed. Removal audit: 165 mobile Java / 251 mobile XML files.

Updated tests cover Search once-per-drag with continued movement and release, new gesture rearming, preserved selected tab, normal action invocation, RTL/disabled Search, and selection at half-tab travel before the old full-width threshold. Existing continuous drag/reversal/vertical/multi-touch tests remain.

Physical-device gesture feel has not been measured here. Please try short slow drags in both directions, quick multi-tab drags, reversal, tiny accidental movements, vertical scrolling near the bar, and Home → swipe Search → Back. Search opens its existing full screen; it is not an embedded Search tab with a persistent bottom navbar.
