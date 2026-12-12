# zTube 1.17.26 — targeted cleanup and retained-work fixes

Status: signed ARM64 build succeeded; 294 Android regression tests and 9 release-verifier tests passed. Real-device validation and performance measurements pending. Cumulative: includes 1.17.25 link routing and all 1.17.24 player/release safeguards. Keep the installed 1.17.22 baseline for the deferred Shizuku measurements; intermediate APK installs are not required.

## Removed or simplified
- Eight mobile-only resources with no Java, XML or literal-name references: `ic_player_next`, `ic_player_previous`, `ic_player_replay`, `mobile_player_back_background`, `mobile_player_pill_bg`, `mobile_player_title_scrim`, `player_open_enter`, `player_open_exit`. These are obsolete assets, not the currently active controls/animations. Combined XML source size: 3,420 bytes.
- Five unused private IntentExtractor constants left after the link-parser rewrite.
- Redundant preload deque/set/Object-array bookkeeping and the obsolete secondary outstanding-limit branch. One URL-to-target map owns exactly the current ahead window; each card URL is resolved once per pass instead of twice.

## Fixed unnecessary retained work
- Deferred startup work clears its captured task, removes itself from the process queue and cancels its fallback when executed. A service-only startup no longer leaves completed fallback closures waiting indefinitely for a future first frame.
- First-frame listeners are registered once per resumed activity and removed on pause/destroy or after any activity supplies the first frame. Main-looper delivery does not wait in a detached view's RunQueue.
- Feed-swap warm-ups explicitly release completed/timed-out Glide targets after the UI callback, with a bounded 350 ms production grace for async list binding. No clearing inside Glide resource callbacks. Abandoned runs cancel immediately, and skipped/null loads do not wait for callbacks that will never arrive.
- Preload windows reject stale/out-of-range viewports and zero budgets; end calculations avoid integer overflow.

## Deliberately preserved
Accounts and credentials, playback engine, background/PiP playback, downloads and registry format, search/channel/link features, accessibility, current animations, annotation-discovered Glide setup, network diagnostics and startup/profiling milestones. No dependency/signing-key/package-ID changes. No speculative blanket removal of TV/shared modules or reflectively discovered components. “Unused” resource checks are static evidence, not a universal proof about every possible runtime path; release compilation and regression tests provide additional checks.

This is a targeted cleanup, not a claim that all unnecessary code across the whole inherited project is gone. No measured speed, memory, APK-size or battery gain is claimed. Device validation remains pending.

## Consolidated phone check when ready
Browse/refresh/switch tabs quickly, background/return during loading, then open a video and a YouTube Music link. Check that thumbnails and transitions finish normally and ordinary playback/download access remain intact. The Shizuku baseline can still wait; no new performance commands are required now.

## Verified final build
- Actions: https://github.com/ZahidIUBAT/zTube/actions/runs/48921368681
- Build commit: `2d605a0b7ec1a78e16647169491cc108cd42e2e6`.
- Android regression check `150463642596`: **294 tests, 0 failures, 0 errors, 0 skipped**. Newly selected coverage includes existing startup/session gate tests as well as added cleanup regressions.
- Release-verifier tests: **9 passed**, locally and in CI. Identity check `150463007258` confirms configured release-key and pinned certificate matches.
- APK artifact: `zTube-1.17.26-arm64-v8a-apk` (48,172,012 compressed bytes), containing APK and public verification JSON.
- APK SHA-256: `9e873d36c786a5624d60f0dfe2aa5e5cdd0b5ac0368264799c138f43f518262b`.
- Signer certificate SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` (matches pinned baseline established in 1.17.24; historical pre-1.17.24 installed APK certificate comparison remains unverified).
- Source ZIP: `zTube-v1.17.26-Source.zip`, 12,292,247 bytes, 1,426 files; CRC validation passed.
- Source SHA-256: `e1453b0c972d6c53bf970e6d7b08298f094ed0d780fd86f5f71c38c3378776b4`.
- Version metadata: 1.17.26 / 11726. Archived/root workflow, verifier scripts and signer pin match; Gradle wrapper executable bit preserved. Archive diff: eight resource files removed, no files added, ten files modified.
- Local validation: 283 Java source/test files syntax-parsed; 255 mobile XML files and workflow YAML parsed before removing the final two obsolete animation XMLs. Release compilation/regressions validated the final packaged tree.

Tests cover releasing startup callbacks without a frame, reset cancellation, activity draw-listener ownership, warm-up target release/skip behavior, duplicate preload URLs, one URL resolution per card and stale/overflowing windows, alongside existing playback, layout, links and download checks. They do not establish a measured memory leak reduction or replace phone navigation/playback testing.
