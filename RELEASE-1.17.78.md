# v1.17.78 — upstream reliability and Music controls (held)

Initial batch: selective NewTube v1.17.2 backports pinned to a262b710b780e89da5b9a75f4a541cb3875aa30a. MIT attribution added to packaged THIRD_PARTY_NOTICES.

- Preserve temporary quality selection across same-video retries/engine recreation; clear it for a genuinely different video.
- Queue/coalesce history updates rather than dropping autoplay updates while an earlier one is in flight; discard stale account work. Retain recovered-local history exclusion.
- Do not overwrite remote 100% watched status with older local progress.
- Harden the existing resumable transport against duplicate range headers, range headers on full responses, declared body-length mismatch, changed learned totals and partially written overlong ranges. Retain cancellation and bounded retry ownership.
- Upstream history/quality/progress tests included; local range-transport regressions extended. CI pending.

Music UI follow-up underway. RELEASE_HOLD remains. No phone QA, stable release, full upstream sync or full Metrolist parity claim.

Music UI batch: a dedicated adaptive-colour queue sheet shows Now playing and upcoming items, with move-up/down/remove controls for upcoming items only. Edits use existing Playlist identity-checked replacement; stale selection/mutation refreshes instead of acting on changed playback. Selecting the current item does not restart it. Original queue Video objects are passed to the existing presenter so provenance survives.

Music repeat now opens a dedicated playback-behaviour sheet with honest existing-engine semantics: continue playback (including recommendations), repeat this song, or queue/playlist only. Existing advanced modes remain accessible without changing their stored meaning. No new repeat engine or invented repeat-all-queue semantics.

Seven queue native tests/capture and archive ownership guards added. Phone touch/insets/large-font and Activity integration remain unverified. Mini-player redesign and Music download-management redesign remain pending.

Music management follow-up: adaptive Music download sheet delegates sharing/retry/cancel/import/remove to existing download owners, with registry/video identity rechecks and delete confirmation. It subscribes only while open, updates progress text without rebuilding buttons for same-state updates and removes its listener on dismiss. The existing download format picker remains for new downloads. Recovered entries say Remove rather than Delete. Native action-visibility tests and a management capture added; repeat view extracted for exact engine-mode selection tests/capture. UI-only opening does not mutate playback settings.

Follow-up transport audit also enforces learned totals on 416 and full-response paths (not just 206). Added shrink-on-416/change-on-200 regressions plus overlong chunked rollback and empty-full-response preservation tests. Combined UI source 16865fb / run 53001463869 passed 1508 tests, zero failures/errors, one skipped; later transport-only regressions require fresh final validation.

UI audit follow-up: bound queue viewport height to available sheet space (including short landscape); add constrained-height native layout regression. Track Music management sheets weakly and dismiss them on transition to normal-video presentation. New sheet replaces an older Music management sheet; download dismiss cleanup remains intact.

Native visual review correction: first queue/repeat/download captures exposed platform-grey default button backgrounds. New controls now use Music tonal surfaces/ripples, rounded spacing and foreground/accent roles; current queue item uses the primary accent and disabled reorder buttons are dimmed. Requires fresh render review; earlier captures are not final-layout proof.

## Final validation (still held)
Source `59ec8b4778f54072fd11841877ae9e7106eb88a3` / build `53003317928`: **1513 tests, zero failures/errors, one skipped**. Build/signature/inventory/runtime gates passed. 32 local archive checks passed; all 267 mobile XML resources parsed; source CRC valid, no v77 source deletions, feed/navigation/manifest/module build files unchanged. Foundation `53003317946` and independent recognition smoke `53003317948` passed.

Render transport `53005122207` supplied 13 final-build fixtures; targeted visual review covered queue, repeat, download management, landscape player and expanded lyrics. Native view fixtures do not establish Activity-sheet/inset or phone behaviour.

Final source ZIP SHA-256 `62bdce15bbf0518b0bb607491767cd6eda88f169383f93092fa270d1122bd86f`; built CI APK SHA-256 `918a574c13f2c736ce145ebb4b10020d9bce4479ab85e29feb981c112f5b4aaf`. RELEASE_HOLD remains. See UPSTREAM-MUSIC-1.17.78-REVIEW.md for included/deferred upstream fixes, Music UI semantics and remaining risks. Mini-player redesign, coordinated surface fixes, V3 downgrade support and device QA are not completed.
