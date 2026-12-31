# 1.17.80 — full-width Music mini-bar candidate (held)

Published v75 is unchanged; PR remains open. This candidate is not approved for publication.

## Changes under validation
- Full-width 72dp Music mini-bar with artwork, title/artist, native labelled Play/Pause and Close, progress and original swipe-to-dismiss/expand owners. No new playback engine, queue, timer, provider or service.
- Shared host/transition geometry uses the actual parent width, safe side padding, bottom padding and navigation anchor. Normal-video XML/card dimensions are unchanged and restored on presentation changes.
- Dedicated Music expand/collapse transition: expanded Music sheet slides/fades into an exact-size mini-bar preview rather than squashing a video surface or leaving the Music panel opaque. Existing handoff/fold frame gates retained; preview has no playback ownership or update loop.
- Temporary bottom reservations for existing host content prevent list/footer obstruction; removed when the bar hides or switches to normal video. Existing feed/navigation logic is not replaced. Reservations preserve changes made by existing chrome/IME inset owners.
- Music entry to detail hosts skips the video-only watch-page scale animation.

## Verification status
35 local archive checks pass; runtime audit passes (223 mobile Java / 267 XML). Android build, comprehensive native tests and native visual inspection are pending CI. Added tests for endpoint geometry, resize/safe padding/navigation anchoring, normal-video restoration, reversible inset reservation, progress, transition fraction reversal and synthetic mini/host/wide/large-font captures.

## Limits
No real-phone task/codec/restoration, predictive Back, rotation, IME, gesture-inset, TalkBack, font-scaling or Bluetooth/background QA has been performed. This is an independently implemented Music mini-bar and coordinated slide/fade transition, not copied Metrolist code or a claim of exact pixel/motion parity. Existing artwork/provider, V3 downgrade and earlier device-QA limitations remain.
