# zTube 1.17.34 — stronger status tint and audit fixes

## Requested visual change

The top **status area is now less transparent**, without bringing back a toolbar. A uniform theme tint at **248/255 opacity (~97%)** covers the complete status inset; the 12dp fade starts below the icons, rather than fading behind the clock. Zero status inset reserves zero overlay height. Light/dark theme and status-icon policy remain intact. Bottom-navbar transparency, squircle-inspired styling, Search placement and continuous navbar scrubbing are unchanged.

## Audit fixes

- Guard Browse lifecycle callbacks by actual presenter/view identity, preventing a stale Activity from disposing a newer view's work while still allowing finishing-owner teardown.
- Remove temporary list/boxing allocations from navbar drag handling without changing its selection rules.
- Remove unreachable comments fake-UI state/branches left after debug-hook retirement; retain real account/generation/post/delete safeguards.
- Simplify fixed player preload/scheduling policy expressions and remove an unused Settings search clock read. No experimental policy or runtime diagnostics restored.

Full review, scope, security caveats and device follow-up: **`AUDIT-1.17.34.md`**. This is source/automated-test validation, not a guarantee of zero defects or measured phone performance.

## Verified APK

- **Version:** 1.17.34 / 11734; signed non-debuggable ARM64-only release.
- [Download APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/48952474740/artifacts/16607657602); extract `zTube-1.17.34-arm64-v8a.apk`. Includes release identity and actual APK inventory JSON.
- [Successful CI run](https://github.com/ZahidIUBAT/zTube/actions/runs/48952474740), source commit `b45e81115ca9567ef5832624c1f5e06b82e90407`.
- **1,212 tests passed**, 0 failures/errors, 1 existing opt-in offline benchmark skipped (1,213 total).
- [Regression reports](https://github.com/ZahidIUBAT/zTube/actions/runs/48952474740/artifacts/16607564338).
- Mandatory runtime-surface guard passed: 165 mobile Java / 251 mobile XML files. Local syntax: 613 Java / 381 XML parsed. Nine release-verifier tests passed. Archive CRC/version/audit-inventory-script parity checked.
- APK size: **48,114,485 bytes**.
- APK SHA256: `afe01e5762407443e94a9a17220136bbf059e39ee721d22be12bbf6a44b2af4c`.
- Signer SHA256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and pinned baseline match.
- Source ZIP SHA256: `63e39a0058ea9ecd407f398f587aa725631e33d30cef6c5fe72e0f8af7caad4d` (1,365 files; 5,473,992 bytes).

## Device confirmation

The new tint has not been visually confirmed on a physical phone here. Please check its readability over bright/dark thumbnails in both themes and after rotation/cutout changes. For broader validation, check You/History/Subscriptions, Search return, navbar reversal, playback/PiP/background restore, chat return and download retry. No speed, memory or battery improvement is asserted from inspection or unit tests.
