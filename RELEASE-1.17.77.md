# v1.17.77 — resource-lifecycle follow-up (held)

Based on the held v1.17.76 source; preserves the supplied v76 build/archive.

- Stops the covered ordinary watch-page progress loops during Music presentation and restarts the normal loop on transition back to video.
- Defensive checks prevent already-queued watch callbacks repainting covered controls.
- Music panel polls at 250 ms while playing/buffering and 1000 ms while paused. Immediate action renders and resume refresh remain; paused external state can take up to one second to appear.
- No playback-service stop, player release, Chromium process kill, network/token change, queue change or system-volume change. Session sleep timer scheduling and lyrics follow timing unchanged.
- Added native single-loop/resume/pause regression and archive wiring guard. 30 local archive checks/runtime audit passed; Android CI `52514196293` for source `6a869aa` passed 1477 tests, zero failures/errors, one skipped, plus build/signing/inventory gates. Foundation and independent recognition smoke workflows passed. All 267 mobile resource XML files parsed.

No phone RAM/PSS, CPU, wakelock or battery measurements exist for this change. Reduced UI scheduling does not establish a memory reduction. RELEASE_HOLD remains.

Source ZIP SHA-256 `8cfc0f050728de89f1cb8dc5991da4bb74c78074a885e3fca923597dcf54f79e`. Built CI APK SHA-256 `a58e7143fc3e837335cf4bedcd51c48e18e96f6566237687e240e56092bf1982`. See RESOURCE-LIFECYCLE-REVIEW.md for pinned comparison sources, remaining profiling work and device test protocol.
