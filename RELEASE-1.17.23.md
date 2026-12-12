# zTube 1.17.23 — feed snapshot and warm-up reliability

Status: signed ARM64 build succeeded; 128 automated tests passed (0 failures, 0 errors, 0 skipped). Phone validation pending. Phone results for 1.17.21/1.17.22 were not supplied; 1.17.20 remains the last explicitly phone-confirmed fallback.

## Consolidated batch
- Replace independent feed writer/cleaner threads with one ordered worker. Superseded pending persists coalesce, old-account work is generation-gated, and cache restoration is blocked immediately on account clear while cleanup is queued.
- Use AtomicFile backup/recovery and bounded 2 MiB snapshot IO. Restore at most 40 cards while retaining the entire current-process feed and pagination groups in memory.
- Invalidate the snapshot when the final visible card is removed, so returning to the section cannot repaint an old cached list.
- Ignore null snapshot rows.
- Restart/cancel feed thumbnail warm-ups safely: stale callbacks/timers cannot complete a newer run, and synchronous/reentrant completion cannot leave a returned handle owned by the wrong run.
- Expand CI to include feed-cache storage/order/backup/bounds tests and warm-up lifecycle tests, plus existing cache and warm-up tests previously outside the focused lane.

No cache format migration. No intended playback-engine, account-credential, package ID, download, dependency or signing-material changes. No independent signing certificate comparison or physical-device validation; no measured performance/battery claims. Async cache cleanup is not a secure-erasure guarantee.

## One phone checklist after CI passes
1. Browse a few pages, background/return, then restart the app: feed content and pagination should still work.
2. If you use multiple accounts, switch and verify the correct feed refreshes without old cached cards returning.
3. Remove the final visible item from a removable feed (if convenient), leave and return; it should stay empty until fresh content arrives.
4. Quickly refresh/switch tabs/background during thumbnail loading; the wrong section should not swap in or get stuck.
5. Briefly confirm normal playback and an existing offline download still play.

## Verified build
- Actions: https://github.com/ZahidIUBAT/zTube/actions/runs/48908490260
- Build commit: `ee4aba87d7932e96dacc56960cd6c0c3ddbd5d04`.
- Regression check `150420158262`: **128 tests, 0 failures, 0 errors, 0 skipped**.
- APK artifact: `zTube-1.17.23-arm64-v8a-apk` (48,174,065 compressed bytes).
- Source ZIP: `zTube-v1.17.23-Source.zip` (12,279,732 bytes, 1,423 files); CRC validation passed.
- SHA-256: `21366a098151f1f0038ebd46799bbbca86abdc5a9ef4adc625a63f482dbe4b14`.
- Version: 1.17.23 / 11723; root and archived workflows match, executable wrapper preserved.
- Local checks: 41 Java files syntax-parsed, 261 mobile XML files and workflow YAML parsed.

Tests cover queued clear/write ordering, blocked restore during cleanup, snapshot round-trip and AtomicFile backup, size bounds, section invalidation and warm-up restart/reentrancy. They do not prove secure erasure across abrupt process death, cover every OEM storage behavior, or substitute for real account-switch/navigation checks.
