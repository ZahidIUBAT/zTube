# zTube 1.17.34 — source and release-readiness audit

## Scope and limits

Reviewed the current mobile UI and shared presenter contracts, concentrating on the recently changed Browse chrome/navigation and crossing into search, channels/playlists, account/sign-in, comments/chat, downloads, playback handoff/background service, settings search, links, backup declarations and release packaging. Re-ran full-tree Java/XML syntax checks and the mandatory removal guard; comprehensive Android compilation/unit tests and the actual APK inventory run in CI.

This is source/lifecycle/contract review plus automated tests, **not** a phone/emulator walkthrough, independent penetration test, full dependency vulnerability scan, proof of zero unused code, or measured performance/battery validation. The supplied screenshot informed the status-tint change; the new build has not been visually rendered on that phone here.

## Findings fixed

### 1. Status tint faded inside the status-icon area

Previously a single three-stop gradient spanned the status inset plus its tail, so it had already become substantially transparent behind the clock/status icons. Raising only its first alpha would leave the lower icon region relatively transparent.

Now a uniform **248/255 (~97.3% opaque)** theme-colored layer spans the complete status inset. A separate 12dp gradient begins **below** that inset and fades toward the feed. If the status inset is zero, no top overlay/gap is reserved. No toolbar was restored; bottom-navbar opacity is unchanged. Layout regressions assert layer alpha, fade start, safe-padding behavior and zero-inset height.

### 2. Browse presenter lifecycle ownership

Browse sent resume/pause/destroy callbacks without checking whether its singleton presenter had since attached to another Browse instance. A stale Activity teardown could therefore dispose work belonging to a newer view.

Added `BasePresenter.ownsView(view)`, an identity-only weak-reference check, and gated Browse's lifecycle callbacks with it. This deliberately differs from `getView()`, which returns null for a finishing/destroyed Activity: an actual finishing owner still needs teardown, while an old replaced owner must not tear down the new owner. A regression tests both cases without initializing network services.

This change is deliberately scoped to Browse. Other presenters have different finish/background/dialog contracts; a blanket replacement of every validity-filtered getView check would not be a safe audit fix without dedicated integration tests. Their teardown behavior is not certified leak-free by this pass.

### 3. Avoidable allocations during navbar drag

Continuous scrubbing rebuilt and boxed a temporary list of destination IDs on every motion event. Replaced it with bounded menu scans and counters. Preserve visual direction/RTL, Search exclusion, disabled/hidden items, boundaries/overshoot reversal and at most one routing callback per motion event. No measured frame-rate improvement is claimed.

### 4. Unreachable remnants of retired debug behavior

The comments panel still carried private fake-account/UI-check flags whose only production assignment was a constant-false expression. Removed those flags, unreachable send/delete branches and obsolete UI-check text. Real account identity checks, sign-in gating, generation checks, posting/deletion and user-facing failure messages remain.

Simplified retired property expressions in Media3 initialization to their existing fixed values: normal preload remains disabled; dynamic scheduling remains disabled. The explicit offline-test fixture overload remains a test/build input, not a restored runtime hook. Removed an unused SettingsSearch clock read/import left after timing removal. Strengthened the runtime guard against reintroducing the retired comments flags.

## Sector review and decisions

| Sector | Reviewed | Outcome / retained behavior |
|---|---|---|
| Browse/Home/You | Status/cutout padding, overlay draw order, You opacity/feed visibility, first/last row padding, navbar cap/order, restore/back state and presenter ownership | Stronger status tint; ownership guard; no toolbar gap; You remains opaque; Search remains action-only and is skipped by scrubbing. |
| Personal shortcuts | Playlists/History/Subscriptions order, duplicate exclusion, mapped fallback and auth/type policy | Preserve three adjacent shortcuts and existing section policies; no sidebar preference rewrite. |
| Search/channel/uploads | Debounce/request cancellation, teardown guards, stale response generation, mutable video identity indexes and pagination | Existing transient-index/dedup/generation mechanisms retained; no speculative ranking or pagination rewrite. |
| Comments | Account ownership, draft/composer ownership, post/delete generation gates, requests/animation/dialog release | Remove only unreachable fake-UI state; preserve real write-action safeguards. No account write action was performed in this review. |
| Live chat | Visible-lifecycle observer registration, bounded snapshot/message batching, pending-drain cleanup, host resume stream ownership | Retain visible-only sheet observation and host-owned stream policy. Real live-stream resume still needs device confirmation. |
| Playback/mini-player/PiP | Activity/service teardown boundaries, image request clearing, codec/surface handoff policy and transition snapshots | Keep codec, buffer, ABR, background and surface policies fixed. No new scheduling/preload experiment or timing hooks enabled. |
| Downloads | Visible Browse registry listener, coalesced persistence, cancellation/partial-file behavior and foreground-service timeout teardown | Preserve independent transfers and partial data for retry; no storage-format or networking rewrite. |
| Settings/search | Async index cancellation, keyboard callback removal, result adapter detachment and context-sensitive page building | Removed unused clock read only. Do not replace the themed/localized Activity context with application context speculatively. |
| Sign-in/accounts | Success timer cancellation/rearming, keepalive stop, presenter ownership patterns and avatar request clearing | Existing functional behavior retained; no tokens or account files read/exported. |
| Browser/links | Mobile browser handoff and exact HTTPS QR-wrapper unwrapping | Preserve existing validated wrapper behavior and functional external navigation. |
| Backup/manifest | Exported entry points, cleartext/backup declarations and backup exclusions | Known account/refresh-token files excluded in both Android backup rule sets. Cleartext networking remains enabled for compatibility; no blanket HTTP block introduced. See caveats below. |
| APK/source packaging | Version/CRC/script parity, runtime-surface guard, signing/non-debuggable/ABI checks and read-only APK inventory | Final CI identity/inventory passed; see below; no speculative native engine, language, profile or documentation deletion. |

## Security/privacy caveats, not silently changed

- Launcher and link-router components are intentionally exported. The mobile internal screens inspected in the flavor manifest are non-exported. This is source declaration review, not a complete merged-component exploit analysis.
- Cleartext traffic is allowed in the inherited manifest. Tightening this requires tracing playback, external/local streams and updater/transport behavior; this release does not claim HTTPS-only networking.
- Android backup/device-transfer rules exclude the known YouTube-account, Drive-account and AuthTokenCache files. The in-app backup helper also excludes these paths for new exports. Its documented restore compatibility can accept older archives containing account files; existing user backups were not read, changed or deleted.
- The APK inventory's filename heuristics cannot prove there is no unused DEX code, no embedded secret or no vulnerable dependency. Large V8/network/image libraries remain functional dependencies, not automatically removable waste.
- Custom app runtime diagnostics/accessibility additions remain removed according to the guard. Standard Android/library behavior and CI/build/test reporting remain; the guard is not a claim of stripping all library logging/accessibility.

## Verification / handoff

**Final CI passed:** [run 48952474740](https://github.com/ZahidIUBAT/zTube/actions/runs/48952474740), source commit `b45e81115ca9567ef5832624c1f5e06b82e90407`. **1,212 tests passed, 0 failures, 0 errors, 1 existing opt-in offline benchmark skipped** (1,213 total). Signed ARM64-only/non-debuggable/package/version and configured/pinned signer checks passed. [Regression reports](https://github.com/ZahidIUBAT/zTube/actions/runs/48952474740/artifacts/16607564338).

Actual APK inventory: **48,114,485 bytes**, 1,636 file entries. Stored entry payload: native libraries 30,296,144 B, DEX 12,393,674 B, resources 4,990,800 B, assets 140,117 B, metadata/other 64,842 B. ZIP headers/alignment/signing block explain the difference from APK file size. Four native libraries, all ARM64: V8, Cronet, Conscrypt and Glide WebP. No review-only filename hints matched; this is not proof of full reachability or absence of secrets/vulnerabilities. CI inventory Check `150564808972`; JSON is included with the APK artifact. No large engine or translation removal was made.

Local checks: **613 Java / 381 XML** parsed, runtime surface **165 mobile Java / 251 mobile XML** passed, ZIP CRC/version and root/archive audit/inventory-script parity checked, and **9 release-verifier tests** passed.

For the device pass, check status readability against bright/dark thumbnails in light/dark theme; cutouts and rotation; Search → Back and navbar drag reversal; You → Playlists/History/Subscriptions → Back; background/PiP restore; live chat background/resume; download pause/cancel/retry; and repeated open/back. Record the actual installed version. Source review is not evidence of speed, memory-leak absence, thermal behavior or battery-life gains.
