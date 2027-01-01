# Remaining multiple-image transition report — v1.17.94 candidate

The user reports multiple images behind the player during minimize/maximize after the 1.17.93 release. The supplied player screenshot is the same filename/image as the prior report; it does not identify the installed version. Version confirmation was requested. The separate services screenshot shows the playback service and a Chromium sandbox service, not evidence of two playback engines. Do not sum/interpret the service-row memory numbers as an established leak or use Stop All Services as a fix.

## Remaining source gaps

1. **Cancelled expansion could leave its frozen host card visible.** v93 correctly invalidates the old expansion's frame-fold callbacks when Back reverses it, but the pending host fold was then left behind. That retains a stationary mini card beneath the moving player throughout the reverse minimize. Candidate folds that pending card before starting or reversing the minimize trajectory.
2. **Outgoing endpoint remained visible during task reorder.** Once the host submitted its card, the playback window kept drawing its frozen endpoint until onStop. Even with one engine and one texture, two independently rendered copies could coexist across translucent windows during Android's reorder interval. Candidate retires the outgoing container and waits for its frame-commit/draw gate before reordering the ready host. Changing visibility and launching in the same callback is not proof that the outgoing window has submitted that state. Stale/paused/non-owning callbacks cannot hide the current player. Stop-time geometry cleanup also preserves retirement: it must not make the outgoing full watch page visible again while Android can still composite its surface. Ordinary resume/explicit reset reveals the current player normally. The existing bounded host-ready draw fallback is retained; on OEMs suppressing paused-window draws it can still produce a short blank interval, which requires device verification.
3. **Video endpoint was guessed in the player's coordinate space.** The video minimize used player-window height and fixed DP/nav assumptions; it did not use the destination host's actual anchor/insets. Candidate resolves the video rectangle from the host parent/navigation anchor and converts it via existing screen-coordinate transform mapping. Saved video dimensions are used even when a paused host is still laid out as a Music bar. RTL end anchoring is respected. Too-narrow hosts use the existing fallback instead of resizing only the outgoing side. No shared texture replacement, second decoder, media-buffer change or global cache flush is introduced.

## Validation pending

Native tests added for outgoing-copy retirement before reorder; stale/paused ready rejection; folding a frozen host after interrupted expansion and Back reversal; exact video endpoint under safe insets, paused Music layout and RTL. Source/fixture checks continue to use the minimal historical baselines from repository cleanup. These tests verify ownership and geometry policies, not the actual phone compositor or complete flicker elimination.

Candidate is held from publication until Android build/regression validation and review complete. Current stable release remains v1.17.93. Private attachments are not copied into the repository or source archive.

## Validation of the held candidate

- Source commit: `0dff3966ed45e34263a884a889a2badb1c31d7c5`.
- CI run: https://github.com/ZahidIUBAT/zTube/actions/runs/53171501195 — successful signed ARM64 build, signing identity/content checks and runtime audit.
- Mobile/shared native regression report: 1,719 tests, zero failures, zero errors, one skipped. This includes the new handoff, interrupted transition, geometry and stop-time retirement coverage.
- Local Python support suite: 67 passing tests.
- Candidate remains held (signed APK is a workflow artifact); latest public release remains 1.17.93. Automated native tests do not establish that an OEM compositor displays no residual frames on a physical phone. The frame gate retains its bounded fallback and can still produce a brief blank interval when paused-window draws are suppressed.
