# zTube 1.17.35 — compact status fade and square selection

## Changes

- Shortened the top status-area fade tail from **12dp to 10dp**, reducing the app overlay by **2dp**. Android's actual status/cutout inset and the 248/255 tint behind its icons remain intact. No toolbar restored and no status icons clipped.
- Replaced the selected tab's width-dependent inset background with a centered **40 × 40dp rounded square**, with 12dp corners. The highlight keeps equal sides on narrow and wide tabs instead of stretching into a tall capsule. This is native rounded-square/squircle-inspired geometry, not a new superellipse rendering engine.
- Idle item backgrounds remain transparent. Icon size, full tab touch targets, Search action, continuous scrubbing, bottom surface transparency, You shortcuts and playback behavior are unchanged.

## Verification

- **1.17.35 / 11735**, signed non-debuggable ARM64-only release.
- [Download APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/48954630498/artifacts/16608537242); extract `zTube-1.17.35-arm64-v8a.apk`.
- [Successful CI run](https://github.com/ZahidIUBAT/zTube/actions/runs/48954630498), source commit `d1a1c09dcabeef98681a2549c43cff2a894110dc`.
- **1,213 tests passed**, zero failures/errors, one existing opt-in offline benchmark skipped (1,214 total).
- [Regression reports](https://github.com/ZahidIUBAT/zTube/actions/runs/48954630498/artifacts/16609185766).
- Added regression verifies the checked drawable stays exactly square and centered at different tab widths and becomes transparent when unchecked. Status-layer test now asserts the 10dp tail.
- Mandatory runtime-surface removal audit, signing identity and APK inventory passed. Local Java/XML syntax, ZIP CRC/version/parity and nine release-verifier tests passed.
- APK SHA256: `b8fc8995c7d212c1dc2d5f6f174affc41795a93142fd6b3d18e8e4f90a5a2706`.
- Signer SHA256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured and pinned key checks passed.
- Source ZIP SHA256: `fbe4d30a90185a0d24d343313b871fedf19f2efd5a66f4dae56adc45e932f848` (1,365 files; 5,474,411 bytes).

Physical-device appearance has not been confirmed locally. Check the selected square on each tab in light/dark mode, normal/floating navbar styles, and portrait/landscape. Previous audit scope/caveats remain in `AUDIT-1.17.34.md`.
