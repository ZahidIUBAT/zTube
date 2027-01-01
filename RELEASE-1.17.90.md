# 1.17.90 — Music interaction and artwork recovery

User requested GitHub publication after phone feedback on held89. Candidate remains held until build/regressions and native visual review; this file is not a publication claim.

## Changes
- Keep learned same-track artwork models across sparse metadata and view rebuilds; normalise protocol-relative image URLs, use background artwork when card artwork is absent, and use a public hqdefault fallback only for valid11-character video IDs. Signed/local models are not rewritten.
- Expanded loads use bounded decoded dimensions, managed cached mini thumbnails, primary/error request fallback and at most three attempts (2s/8s backoff). Retry advances only when the existing UI refresh runs; no separate network scheduler or global cache. Stale generations cannot recolour or schedule retries. Mini artwork no longer restarts when its palette changes; it retains same-track sparse models and has a bounded rebind retry.
- Artwork palette changes retint existing tonal roles/control glyphs. They no longer remove/reinflate the player, cancel the collapse gesture or restart artwork loading. View/scroll/request ownership is preserved.
- Progress refreshes reuse glyph instances and unchanged metadata labels. Seek progress uses one reusable250ms linear animator, stopped on rebuild/scrub/pause/hide/detach/release. No additional playback polling.
- Artwork-only horizontal swipe uses direction/slop/distance/velocity arbitration, rejects stale track/pause/focus loss/cancellation/multi-touch, delegates previous/next to the existing host, and settles its preview without intercepting lyrics or seek controls. Existing header collapse policy remains unchanged.
- Quieter icon-only transport/timer/download footer, no buffering label, shorter queue/repeat/timer text. Native text labels remain available to accessibility and detailed state remains in management sheets; actionable playback errors are retained.
- Music lyrics keep stable row weight and update visible-row opacity rather than invalidating the adapter at each active line. Existing follow/manual-scroll and seek ownership remains. Consistent native pressed feedback now includes lyrics player actions and Music download management.

## Reference review and integration boundaries
- Metrolist `ecedd0c428ed78c27738714bae86ddf361ed8c83`: reviewed shared BottomSheet/PlayerControls, complementing pinned queue/timer/track-presentation review from89. Adapted concepts: isolated gesture ownership, velocity/distance settling and stable presentation—not a copied Compose engine or full app integration.
- NewTube `b00acbcef8018db517238b756d2ee62269b4d5de`: reviewed NewTubeGlideModule, PlayerContainerLayout, MobileMiniPlayerController and LocalThumbnails. zTube's existing global Glide module already matches its2-thread/15s network policy; it is intentionally unchanged. Existing playback engine/service/feed/normal-video gesture owners remain authoritative.

## Validation in progress
-49 local Python guards passed; runtime audit228Java/267XML; CRC/XML parsing passed.
-Initial Android candidate compiled/signed; native tests caught a mini/expanded GIF animation decode-option mismatch and an outdated labelled-primary assertion. Both corrected.
-An expanded candidate timed out. Bounded worker snapshots identified the animation-loop stall in `MusicPlayerPanelTest.ancestorVisibilityRestartsUpdatesOnlyWhenResumed`. Stationary progress now skips animator creation/start; timeout/publication gates were not relaxed. A lyric geometry assertion was made independent of Robolectric's Typeface style shadow while retaining adapter-invalidation and measured-width assertions.
-Final candidate build/regressions/native renders pending. Automated checks are not phone/frame-pacing/network-latency acceptance. No claim of full Metrolist parity or guaranteed elimination of device jank.
