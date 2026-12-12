# zTube 1.17.26 — targeted cleanup and retained-work fixes

Status: candidate; CI pending. Cumulative: includes 1.17.25 link routing and all 1.17.24 player/release safeguards. Keep the installed 1.17.22 baseline for the deferred Shizuku measurements; intermediate APK installs are not required.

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
