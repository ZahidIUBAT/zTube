# v1.17.77 — resource-lifecycle follow-up (held)

Based on the held v1.17.76 source; preserves the supplied v76 build/archive.

- Stops the covered ordinary watch-page progress loops during Music presentation and restarts the normal loop on transition back to video.
- Defensive checks prevent already-queued watch callbacks repainting covered controls.
- Music panel polls at 250 ms while playing/buffering and 1000 ms while paused. Immediate action renders and resume refresh remain; paused external state can take up to one second to appear.
- No playback-service stop, player release, Chromium process kill, network/token change, queue change or system-volume change. Session sleep timer scheduling and lyrics follow timing unchanged.
- Added native single-loop/resume/pause regression and archive wiring guard. Local archive/runtime checks passed; Android CI pending.

No phone RAM/PSS, CPU, wakelock or battery measurements exist for this change. Reduced UI scheduling does not establish a memory reduction. RELEASE_HOLD remains.
