# zTube 1.17.22 — comments and browsing reliability

Status: signed ARM64 build succeeded; 108 automated tests passed (0 failures, 0 errors, 0 skipped). Phone validation pending. 1.17.20 remains the last explicitly phone-confirmed fallback; 1.17.21 has passed CI but phone results were not supplied.

## Batch changes
- Comment feeds reject cancelled/outdated request results even when the video has not changed.
- Stop multi-token pagination cycles and filter duplicated comment IDs within and between pages. Duplicate-only pages count toward the existing runaway guard.
- Deliver page results on main, accept one response per request and make empty responses retryable instead of leaving a spinner indefinitely.
- Own subscriptions before subscribing, avoiding synchronous-response assignment races.
- Change the compose hint/avatar row without refreshing every comment; guard null message spans.
- Cancel thumbnail preload targets outside the new ahead-window on reversals/list swaps/empty lists; permit skipped requests to retry and use view-owned Glide requests.
- Add pagination-ticket/cycle, compose-row, duplicate-comment and preload regression tests.

No playback engine, package ID, account, download registry, dependency or signing-material changes intended. No independent signing-certificate comparison or physical-device validation. No measured speed/battery claims.

## One phone checklist after CI passes
1. Install over the existing app; browse Home, Subscriptions and a channel, scrolling in both directions and switching tabs.
2. Open comments, scroll several pages, switch Top/Newest, open/back out of replies quickly, then change video.
3. Check Like, Reply, compose and Read more still work; toggle network off/on and use Retry if offered.
4. Briefly confirm regular playback and an existing offline download still play.

## Verified build
- Actions: https://github.com/ZahidIUBAT/zTube/actions/runs/48904119807
- Build commit: `24eeda4de7588840f92e9a3924da0d69123d38db`.
- Regression check `150406430320`: **108 tests, 0 failures, 0 errors, 0 skipped**.
- APK artifact: `zTube-1.17.22-arm64-v8a-apk` (48,174,053 compressed bytes).
- Source ZIP: `zTube-v1.17.22-Source.zip` (12,276,829 bytes, 1,422 files); CRC validation passed.
- SHA-256: `bc073c7dc0cac358bd698ea87df4686322b83a4f2d8aebced393fe8ac783dc60`.
- Version metadata: 1.17.22 / 11722; archived/root workflows match and wrapper executable permission preserved.
- Local validation: 131 Java files syntax-parsed, workflow YAML and mobile XML parsed.

The suite covers the pagination ticket/cycle helper, duplicate filtering, compose-row notifications and preload behavior, along with existing UI/download tests. It does not simulate every live YouTube response or replace real-device navigation/performance testing.
