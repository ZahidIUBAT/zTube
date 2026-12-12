# zTube 1.17.33 — bottom Search, no Browse toolbar

## Layout and navigation

- Removed the Browse toolbar views (wordmark/title, back arrow and top Search button) and its unused controller. No 56dp toolbar gap remains.
- Search is now the first/leftmost navbar item in the normal LTR layout. Default navbar order: **Search · Home · Downloads · Music · You**. The existing optional Music preference and enabled-section preferences still apply.
- Search is an **action**, not a feed destination: tapping opens the existing full Search screen and retains the previous tab highlight for return. Continuous tab scrubbing skips Search rather than unexpectedly launching a new Activity mid-drag.
- The Material five-item maximum is respected: at most three content destinations plus Search and You. No hidden sixth item, horizontal overflow or extra navbar is added.
- You's primary shortcuts are now **Playlists → Watch history → Subscriptions**, directly adjacent in that order. They are filtered from subsequent generated groups to avoid duplicates. Other enabled sections/pinned content and Settings remain available in You.
- Subscriptions uses the existing presenter/section policy, including the narrowly scoped unpinned-personal-section fallback. Sidebar pin preferences are not rewritten.
- Android Back continues to return from sections opened via You; there is no replacement toolbar/back button. Other screens (including Search's editable search field) keep their existing toolbars.

## Status bar

Browse now explicitly draws edge-to-edge on supported Android versions. At the top, only Android's status area remains, with a **semi-transparent theme-colored white/dark tint** fading over the feed. This is a tint gradient, not real-time blur.

Status/cutout insets determine the first content row's padding. They do not include an old toolbar height. Content can scroll under the tinted status area; first rows, refresh indicator, loading skeleton and error content receive safe top offsets. The You page remains an opaque full-page surface.

System status icons and Android navigation controls remain visible. Their light/dark appearance still follows theme. Bottom translucency, rounded-square styling and continuous same-direction navbar scrubbing are preserved.

## Verification

**Passed:** signed non-debuggable ARM64 release, package/version verification, configured/pinned signing identity, packaging inventory, removal audit and comprehensive mobile/shared regressions.

- **Version 1.17.33 / 11733**.
- [Download APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/48950412248/artifacts/16606698071); extract `zTube-1.17.33-arm64-v8a.apk`.
- [Successful CI run](https://github.com/ZahidIUBAT/zTube/actions/runs/48950412248), source commit `367d76f5da8fb0847e82c629f013648a62a0c0ac`.
- **1,210 tests passed**, zero failures/errors, one existing opt-in offline benchmark skipped (1,211 total).
- [Regression reports](https://github.com/ZahidIUBAT/zTube/actions/runs/48950412248/artifacts/16607227181).
- APK SHA256: `78e0928c144ed3fda0ac2b44b744ba8303a335c14147e1313c388013cf478688`.
- Signer SHA256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`.
- Source ZIP SHA256: `cf90a9d3f1ae8b1863da3d1b14bfef1f4e7cc865cbf1e31afab702f50209ce15` (1,364 files; 5,473,067 bytes).

Local syntax checks, runtime-surface removal audit (165 mobile Java / 251 mobile XML), source ZIP CRC/version/parity and nine release-verifier tests passed.

Updated regressions cover status-only top padding without a toolbar gap, Subscriptions ordering/mapped fallback, and action-only Search being skipped during continuous scrubbing while action selection retains the prior tab. Existing You page opacity/visibility and navigation/lifecycle tests remain in the suite.

Physical-device appearance and navigation have not been confirmed locally. Please check top status readability over bright/dark thumbnails, light/dark theme, cutouts/rotation, Search tap and return from every tab/You, navbar dragging at the Search edge, You → Subscriptions → Back, History and Playlists, and pull-to-refresh.
