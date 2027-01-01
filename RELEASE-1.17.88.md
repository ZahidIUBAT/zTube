# 1.17.88 — Music drag distance and release velocity (held)

Header drag now uses the captured whole-sheet endpoint travel, rather than half the root height. With valid sheet geometry, moving the finger 200px moves the sheet top 200px. Missing/invalid endpoint travel retains the prior measured fallback; the existing header-only arbitration and distance/flick commit thresholds remain.

Release velocity reaches the existing Activity animator. Settle duration is bounded to 120–320ms, with faster directed releases able to shorten the distance-based rest duration. A monotone cubic interpolation carries directed release speed (subject to a safety cap), reaches the endpoint at rest, and does not reverse/overshoot. Slow directed releases vary continuously from rest; opposing/invalid velocity uses zero initial slope toward the selected endpoint. This replaces the prior fixed emphasized header-release curve; opening, buttons and normal-video curves are unchanged. No new spring engine or playback owner. Cancellation/focus/pause ownership guards remain.

## Final validation
- Source `68dda5da07cdea8b4ebccec6a6c62960263b98e7`; [build 53103621493](https://github.com/ZahidIUBAT/zTube/actions/runs/53103621493): **1628 tests, zero failures/errors, one skipped** (+9 native tests). Signing/inventory/runtime/foundation/recognition passed.
- Added checks: actual travel mapping and invalid-travel fallback; cancellation does not forward a commit velocity; duration bounds/density scaling; sampled initial-speed/end-rest properties; monotone/in-range curves across distances and signed/invalid velocities; dispatched header → real Activity sheet movement and short-release reversal; cancellation ownership of a velocity-guided animator.
- 44 local Python checks; runtime surface 224 Java / 267 XML; ZIP CRC/XML/diff passed. Nine archive entries changed from held87, no added/removed paths.
- Final visual transport `53104372928`: 44 exact-build PNGs reconstructed with complete-part/digest verification; all 44 are byte-identical to held87's corresponding static snapshots. Five whole-sheet frames freshly inspected/retained in `design/evidence-1.17.88/`; other 39 not freshly inspected. **Those snapshots do not demonstrate release velocity or frame timing.**
- Earlier build `53102911727` passed with the first threshold-based release curve, but was superseded by the continuous monotone curve. Earlier render `53103535632` is not final evidence.

## Test build
[Signed ARM64 APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/53103621493/artifacts/18386578409) — download the ZIP and extract the APK.

- Version 1.17.88 / code 11788; APK 48,592,899 bytes.
- APK SHA-256: `77e6017b42b68bb864d7690bb85d37455adcdda75f2c2e068cabb7bc98f13c74`
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`
- Source ZIP: 5,915,487 bytes; SHA-256 `1604e1e4b5e7d07d0931bde05fe0b35b325ff5d3ef75f753752b8a6858320bae`.

## Limits and remaining work
Publication held; published v1.17.75 unchanged, PR open. This does not establish device gesture/frame-pacing quality or exact Metrolist physics. The tests use synthetic Activity/pointer/lifecycle setup, not a complete phone playback session. Feed/navigation, normal-video transitions, lyrics/body/seek gestures, queue and timer unchanged. Mini-art availability while expanded artwork loads, detailed control feedback, queue/timer parity and actual device/inset/audio-session/provider QA remain open.


## Reference and scope
Reviewed Metrolist `585c28bf6beb9a6933e3f53ebd94a63e1ff69dd7`, `BottomSheet.kt` drag velocity tracking, fling selection and animation velocity continuity. Independently adapted using zTube's existing Java/View animator. Metrolist's Compose spatial/spring engine, fling thresholds and body gestures are not copied or claimed equivalent.

The original half-screen drag normalization could move the whole-sheet top farther than the finger after held87 introduced real endpoint geometry. The host now supplies that captured travel after accepting the header gesture. Existing 35%/flick/upward-reversal commit rules are retained; the physical distance to those thresholds changes with actual endpoint travel.

For a 660px travel and 40% remaining distance: rest/2000px/s settles in about 202ms; 4000px/s settles in 132ms. These are policy values, not measured phone timings. The directed initial speed is preserved when within the tangent cap; extreme velocities and very small remaining distances intentionally prioritize bounded monotone motion. OS animator scaling and frame scheduling can change wall-clock behaviour.
