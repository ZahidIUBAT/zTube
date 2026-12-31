# v1.17.78 — upstream reliability and Music controls (held)

Initial batch: selective NewTube v1.17.2 backports pinned to a262b710b780e89da5b9a75f4a541cb3875aa30a. MIT attribution added to packaged THIRD_PARTY_NOTICES.

- Preserve temporary quality selection across same-video retries/engine recreation; clear it for a genuinely different video.
- Queue/coalesce history updates rather than dropping autoplay updates while an earlier one is in flight; discard stale account work. Retain recovered-local history exclusion.
- Do not overwrite remote 100% watched status with older local progress.
- Harden the existing resumable transport against duplicate range headers, range headers on full responses, declared body-length mismatch, changed learned totals and partially written overlong ranges. Retain cancellation and bounded retry ownership.
- Upstream history/quality/progress tests included; local range-transport regressions extended. CI pending.

Music UI follow-up underway. RELEASE_HOLD remains. No phone QA, stable release, full upstream sync or full Metrolist parity claim.
