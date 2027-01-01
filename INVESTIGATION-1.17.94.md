# Remaining multiple-image transition report — v1.17.94 candidate

The user reports multiple images behind the player during minimize/maximize after the 1.17.93 release. The supplied player screenshot is the same filename/image as the prior report; it does not identify the installed version. Version confirmation was requested. The separate services screenshot shows the playback service and a Chromium sandbox service, not evidence of two playback engines. Do not sum/interpret the service-row memory numbers as an established leak or use Stop All Services as a fix.

## Remaining source gaps

1. **Cancelled expansion could leave its frozen host card visible.** v93 correctly invalidates the old expansion's frame-fold callbacks when Back reverses it, but the pending host fold was then left behind. That retains a stationary mini card beneath the moving player throughout the reverse minimize. Candidate folds that pending card before starting or reversing the minimize trajectory.
2. **Outgoing endpoint remained visible during task reorder.** Once the host submitted its card, the playback window kept drawing its frozen endpoint until onStop. Even with one engine and one texture, two independently rendered copies could coexist across translucent windows during Android's reorder interval. Candidate retires the outgoing container before reordering the ready host. Stale/paused/non-owning callbacks cannot hide the current player. The existing bounded host-ready draw fallback is retained; on OEMs suppressing paused-window draws it can still produce a short blank interval, which requires device verification.
3. **Video endpoint was guessed in the player's coordinate space.** The video minimize used player-window height and fixed DP/nav assumptions; it did not use the destination host's actual anchor/insets. Candidate resolves the video rectangle from the host parent/navigation anchor and converts it via existing screen-coordinate transform mapping. Saved video dimensions are used even when a paused host is still laid out as a Music bar. RTL end anchoring is respected. No shared texture replacement, second decoder, media-buffer change or global cache flush is introduced.

## Validation pending

Native tests added for outgoing-copy retirement before reorder; stale/paused ready rejection; folding a frozen host after interrupted expansion and Back reversal; exact video endpoint under safe insets, paused Music layout and RTL. Source/fixture checks continue to use the minimal historical baselines from repository cleanup. These tests verify ownership and geometry policies, not the actual phone compositor or complete flicker elimination.

Candidate is held from publication until Android build/regression validation and review complete. Current stable release remains v1.17.93. Private attachments are not copied into the repository or source archive.
