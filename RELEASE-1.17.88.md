# 1.17.88 — Music drag distance and release velocity (held)

Header drag now uses the captured whole-sheet endpoint travel, rather than half the root height. With valid sheet geometry, moving the finger 200px moves the sheet top 200px. Missing/invalid endpoint travel retains the prior measured fallback; the existing header-only arbitration and distance/flick commit thresholds remain.

Release velocity reaches the existing Activity animator. Velocity directed toward the chosen endpoint uses a bounded 120–420ms deceleration duration derived from remaining physical distance; slow/opposing/invalid velocity retains the existing emphasized settle. No new spring engine or playback owner. Cancellation/focus/pause ownership guards remain.

Validation pending Android CI. Publication held. This does not establish device gesture/frame-pacing quality or exact Metrolist physics. Feed/navigation, normal-video transitions, lyrics/body/seek gestures, queue and timer unchanged.
