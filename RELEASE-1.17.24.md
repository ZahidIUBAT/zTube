# zTube 1.17.24 — consolidated player, lifecycle and release safeguards

Status: signed ARM64 build and release verification succeeded; 252 Android regression tests and 9 release-verifier tests passed. Phone validation and device measurements pending. Device measurements pending; keep 1.17.23 for the planned Shizuku baseline. The last explicit phone confirmation in this conversation was 1.17.20.

## Player/UI
- Cache repeated time labels/duration wrappers instead of formatting unchanged strings on fast progress ticks. Preserve half-second rounding, locale changes and hour formatting; guard extreme-duration overflow.
- Account and comment-compose rows grow with large fonts. Chapter titles get up to three lines, rows expose selection, recycled rows drop stale clicks, null chapters are skipped, and artwork requests use bounded drawn-size decodes.

## Lifecycle and code-side efficiency
- FrameGate removes its draw/commit listener after completion or timeout, releases captured views/actions, and runs its fallback from the main looper even when the view is detached. Software-rendered views use draw callbacks.
- Player teardown explicitly removes delayed related-render, progress, rotation fallback, seek watchdog, orientation-settle and routed-in PiP work and drops the covering-sheet callback.
- Avatar cache reads/writes are size-bounded with AtomicFile recovery; restore only the newest bounded rows. Bound failed-lookup bookkeeping and initialize the disk reader once. Future-dated entries refresh rather than remaining fresh indefinitely. Only actual supported avatar hosts without queries/fragments get size rewriting.

## Release safeguards
- Verify the APK certificate against a public certificate exported from the configured release key, without exposing key material/passwords.
- Publish APK SHA-256 and certificate SHA-256 in a JSON verification artifact and GitHub check; require the repository fingerprint pin. Missing/empty/mismatched pins fail closed.
- Require expected package/version, ARM64-only native libraries, valid APK signatures and a non-debuggable release.
- Test signer parsing/pin rejection logic and expand player/helper/layout tests in CI.

No intended playback-engine, account-credential, package-ID, download-format, dependency or signing-key changes. Accessibility is preserved. This is a targeted source audit, not proof that every lifecycle/UI issue is eliminated. Safe cleanup was limited to obsolete imports and owned callbacks, not speculative feature/resource removal. No speed, memory or battery gains have been measured yet.

## Consolidated phone check after CI passes
1. Install over the current app; verify the player position/duration, seeking, chapters and selected chapter state.
2. Rotate, enter/leave PiP, background/return, and close/reopen playback during loading.
3. Try large system text with account selection, Add a comment and chapter rows.
4. Rapidly switch search/channel/browse screens; confirm no stuck transition or obviously wrong avatar.
5. Check an existing offline download and ordinary account playback.

The next device step is a short, permission-aware Shizuku profiling session comparing the retained baseline with this version. No benchmark claims until those measurements exist.

## Verified final build
- Actions: https://github.com/ZahidIUBAT/zTube/actions/runs/48913648195
- Build commit: `a7f753e382783d9699b2fb3665baa16d124b1857`.
- Android regression check `150437735911`: **252 tests, 0 failures, 0 errors, 0 skipped**. This expands the lane with both new tests and existing player/policy/layout tests that were previously unselected.
- Release-verifier unit tests: **9 passed** in CI and locally.
- Public identity check `150437052990`: configured release certificate match **true**, pinned baseline match **true**.
- APK artifact: `zTube-1.17.24-arm64-v8a-apk` (48,174,680 compressed bytes), containing the APK and public verification JSON.
- APK SHA-256: `b6322ef8e0b95f5be4ded950fb87fa393d7e3ad40bc0ff5903824fba212a2b4e`.
- Signer certificate SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`.
- Fingerprint baseline: `.github/release-signing.sha256`, also inside the source ZIP. This baseline was established from 1.17.24 and verified against the configured release-key certificate. It does **not** independently establish certificate continuity with historical APKs or the APK currently installed on the phone.
- Source ZIP: `zTube-v1.17.24-Source.zip`, 12,289,021 bytes, 1,431 files; CRC check passed.
- Source SHA-256: `8a44566abe208475d6cb30bc35cf9548dfaa8de63bdb1093985d451782d2e065`.
- Archive version 1.17.24 / 11724; root/archive workflow, verifier scripts and fingerprint pin match; executable wrapper preserved.
- Local source checks: 280 mobile Java source/test files syntax-parsed; 261 mobile XML files and workflow YAML parsed.

### Build-validation notes
Intermediate candidates failed closed in the new verification helper because current build tools print `V2 Signer:` rather than the initially expected signer format. The parser now has regression tests for that observed format, alternate SDK-targeted records, repeated records, different certificates, and missing/invalid pins. No signature check was bypassed. A queued intermediate run was cancelled before the final mandatory-pin build. Only the final successful run above is the handoff build.

## Before installing: preserve the measurement baseline
If 1.17.23 is still installed, collect its Shizuku baseline before updating to 1.17.24. Record the actual installed version rather than assuming it. Use the same account, network, brightness, refresh rate and repeatable browse/playback scenario for comparison. The next step is checking shell permissions and collecting startup/frame/memory data; no root assumption and no destructive reset/clear-data commands are needed.
