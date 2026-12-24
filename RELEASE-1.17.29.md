# zTube 1.17.29 — swipe navigation

## Behavior

Swipe horizontally **on the bottom navigation bar** to switch to the adjacent tab: left goes forward, right goes backward in left-to-right layouts. Direction follows the visual order in right-to-left layouts. Swipes stop at the ends (no wrap) and skip hidden/disabled items.

This uses the existing tab-selection listener, so navigation, section loading, the You page, and selected-tab state follow the same path as tapping. Normal taps and tab long-press menus remain available. Feed gestures, horizontal content, player gestures, and Android system-edge gestures are unchanged.

A swipe needs a deliberate horizontal drag (at least 48dp, with horizontal dominance). Vertical movement locks out tab swiping; cancellation and multi-touch do not commit a swipe. No new setting, runtime diagnostic or profiling hook is added.

## Verification

**Passed:** signed ARM64 release build, non-debuggable/package/version validation, configured/pinned signing identity, runtime-surface audit, and comprehensive mobile/shared regressions.

- [Download signed APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/48938371728/artifacts/16601875087); extract `zTube-1.17.29-arm64-v8a.apk`.
- [Successful CI run](https://github.com/ZahidIUBAT/zTube/actions/runs/48938371728), source commit `eeba7da87033997b2394849851acfe86fc72425c`.
- Version **1.17.29 / 11729**; **1,201 tests passed**, 0 failures/errors, 1 existing opt-in offline benchmark skipped (1,202 total).
- [Regression reports](https://github.com/ZahidIUBAT/zTube/actions/runs/48938371728/artifacts/16601418325).
- APK SHA256: `9e1b30ba630f520c5f26f886fb3e902908cd18432ec3e0718f2e16ca2fadcd00`.
- Signer SHA256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`.
- Source ZIP SHA256: `78b443a81444d215958bb6cebe00ffcca7ed4bc431273dcf96becc4cea85b899`.
- 9 local release-verifier tests passed.

CI caught a dispatch edge case for swipes starting in empty bar space; gesture ownership now covers the whole bar and cancels any pressed child before committing a swipe. Added dispatch-level navigation tests for directions, listener routing, boundaries, cancellation, short/vertical drags, RTL and disabled items. Local Java/XML parsing, source ZIP CRC/version/parity and the runtime-surface removal audit passed.

The performance checklist in `PERFORMANCE-TEST-1.17.28.md` still applies; record the actual installed version as 1.17.29 when using this build. Add a device check of tap, long-press, swipe in both directions, first/last tab boundaries, and Android gesture navigation. Device touch feel has not been measured locally.
