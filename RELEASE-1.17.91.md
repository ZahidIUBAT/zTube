# 1.17.91 — Live diagnostic capture and manual update check (candidate)

This candidate is on RELEASE_HOLD until Android compilation and regression checks pass. No new release has been published yet.

## Implemented in candidate source
- Bottom of Settings: manual zTube GitHub stable-release check, numeric version comparison, fixed official ARM64 asset validation, bounded metadata response and network timeouts. No automatic installation: browser download followed by Android installation confirmation. Existing About manual update action uses the same repository-aware checker. Store builds retain the no-in-app-updates policy.
- Opt-in Live diagnostics: selected1/3/5/10-minute or manual (30-minute safety limit) capture, fixed transition/artwork/swipe events, user flicker marker, app-window FrameMetrics, over-budget/severe frame counts, first-draw/listener-loss counters, bounded timing histogram, approximate1Hz app PSS/private dirty/Java/native RAM and process CPU. Worker-thread sampling/report IO, no background service, no logcat/network/media payloads. Numeric-only bounded reports; one local AtomicFile report, delete, TXT export through Android's document picker. No automatic upload.
- Mini-to-full Music expansion exposes its container before shared-artwork geometry capture and applies the collapsed endpoint in the same UI callback, matching the existing normal-open geometry policy. Hidden-parent capture previously failed and could fall back to an independently loading endpoint image. This is a concrete flicker contributor correction, not proof that every device flicker is fixed.
- Music mini swipe-up expands via the existing host click/navigation route. Sideways dismiss and non-Music behaviour remain unchanged. Slop/direction/velocity/reversal gates, multi-touch/cancel cleanup and prevention of duplicate click/dismiss. Existing artwork previous/next and header-collapse gestures retained.

## Privacy and limits
No metrics collected until Start. Reports contain app version/API, elapsed timestamps, fixed event labels and numeric samples, not accounts, titles, video IDs, URLs, logcat, audio or screenshots. GitHub update check is separately user initiated. Recording adds overhead; frame metrics are app-window timings, not GPU/compositor/codec/system-wide telemetry or pixel analysis. Jank and user marks cannot prove visible flicker. First draws are separated, callback losses are NOT dropped display frames, CPU percent is relative to one core and can exceed100. Refresh budget is captured when attaching the window. Background suspension/process death may end or delay capture; no foreground/background capture service. Only one local report is kept; it is replaced after the next successful completed capture. Exported copies are user-owned.

## Validation
- Local49 Python guards passed on held candidate; runtime audit233 Java/268 XML passed.
- New numeric-report/version-validation/mini-swipe-up native regressions added; remote Android build/test pending.
- Full Metrolist parity, phone frame pacing, flicker-free transitions, picker behaviour on every ROM, automatic-install functionality and all remaining Music backlog items are NOT claimed.
