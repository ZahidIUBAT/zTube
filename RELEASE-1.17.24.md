# zTube 1.17.24 — consolidated player, lifecycle and release safeguards

Status: candidate; build/regression validation pending. Device measurements pending; keep 1.17.23 for the planned Shizuku baseline. The last explicit phone confirmation in this conversation was 1.17.20.

## Player/UI
- Cache repeated time labels/duration wrappers instead of formatting unchanged strings on fast progress ticks. Preserve half-second rounding, locale changes and hour formatting; guard extreme-duration overflow.
- Account and comment-compose rows grow with large fonts. Chapter titles get up to three lines, rows expose selection, recycled rows drop stale clicks, null chapters are skipped, and artwork requests use bounded drawn-size decodes.

## Lifecycle and code-side efficiency
- FrameGate removes its draw/commit listener after completion or timeout, releases captured views/actions, and runs its fallback from the main looper even when the view is detached. Software-rendered views use draw callbacks.
- Player teardown explicitly removes delayed related-render, progress, rotation fallback, seek watchdog, orientation-settle and routed-in PiP work and drops the covering-sheet callback.
- Avatar cache reads/writes are size-bounded with AtomicFile recovery; restore only the newest bounded rows. Bound failed-lookup bookkeeping and initialize the disk reader once. Future-dated entries refresh rather than remaining fresh indefinitely. Only actual supported avatar hosts without queries/fragments get size rewriting.

## Release safeguards
- Verify the APK certificate against a public certificate exported from the configured release key, without exposing key material/passwords.
- Publish APK SHA-256 and certificate SHA-256 in a JSON verification artifact and GitHub check; support a repository fingerprint pin.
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
