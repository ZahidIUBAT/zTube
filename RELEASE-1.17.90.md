# 1.17.90 — Music interaction and artwork recovery

Published to GitHub as requested after phone feedback on held89. This is a Music refinement release, not a claim of completed Metrolist parity or measured elimination of phone jank.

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

## Validation history
- 49 local Python guards passed; runtime audit 228 Java/267 XML; CRC/XML parsing and diff whitespace passed.
-Initial Android candidate compiled/signed; native tests caught a mini/expanded GIF animation decode-option mismatch and an outdated labelled-primary assertion. Both corrected.
-An expanded candidate timed out. Bounded worker snapshots identified the animation-loop stall in `MusicPlayerPanelTest.ancestorVisibilityRestartsUpdatesOnlyWhenResumed`. Stationary progress now skips animator creation/start; timeout/publication gates were not relaxed. A lyric geometry assertion was made independent of Robolectric's Typeface style shadow while retaining adapter-invalidation and measured-width assertions.
- Candidate `4c8d11a` passed1659 tests; native visual review caught invisible cached button glyphs despite assigned drawables. Non-scrolling native button coordinates restored visible glyphs; an actual native pixel assertion was added. Candidate `313704b` then passed1660 tests and corrected render review.
- Final review also caught Glide equivalent-request reuse retaining an obsolete retry listener. Failed targets now clear before a retry, and native tests assert a distinct current-generation request. The earlier publication run was cancelled before publication; final release includes this correction.

## Published result
- [GitHub release v1.17.90](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.90), public stable/latest, not a draft or prerelease.
- [Direct ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.90/zTube-1.17.90-arm64-v8a.apk): 48,614,119 bytes. GitHub asset983117686 SHA256 matches the release identity check: `706adf2dfa680a0e14853821d3de4a1053a2e89304fa01ec3fd5e0a61f8ebf42`. Checksum asset included.
- Final source `6b8e9021ebe8e1ea008904d91af3f53dde421aad`; build [53124408508](https://github.com/ZahidIUBAT/zTube/actions/runs/53124408508): **1660 tests, zero failures/errors, one skipped**. Signing/inventory/runtime/foundation/recognition checks passed. Version1.17.90 /11790; baseline signer `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`.
- Source ZIP5,933,681 bytes SHA256 `389d8a82a939243b9db1044dc1f1eaf6349aa827258da81fe82a872d22f0f37d`. Compared to89:17modified entries,4added, RELEASE_HOLD removed. No engine/service/feed/normal-video gesture module or global Glide configuration replacement.
- Final visual [53125124734](https://github.com/ZahidIUBAT/zTube/actions/runs/53125124734):47 exact-build/digest-verified PNGs; all47 byte-identical to the corrected pixel-reviewed candidate. Six freshly inspected/retained under `design/evidence-1.17.90` (portrait, wide, large-text transport, embedded lyrics, repeat, timer). Other41 not freshly inspected. Native glyph pixels, stable metadata/palette owners, bounded retry replacement, gesture cancellation/current-track ownership, progress lifecycle and lyric geometry have regression coverage.

## Remaining real-device checks
Automated/native tests and static images are not phone frame-pacing, live network recovery/cache-hit timing, IME/insets, Bluetooth/audio-focus or device-upgrade acceptance. Timer centre wheel values remain absent in synthetic renders; the explicit selected-duration label remains readable. Artwork/swipe/scroll feel should be checked on the reporting phone. Accessibility labels and actionable errors intentionally remain; this was not a blanket removal of all app text. Full Metrolist parity is not claimed. PR1 remains open; no merge performed.
