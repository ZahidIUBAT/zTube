# 1.17.86 — Music artwork transition stage (held)

## Change
Expanded-player/mini-player transitions can now carry the same visible artwork along an interpolated rectangle rather than fading it out at one location and appearing at the other. The overlay draws an independent drawable constant-state with uniform centre-crop and interpolated corner clipping. No screenshot bitmap, new playback engine or extra artwork fetch is introduced by the overlay. The existing mini preview still has its existing image loader.

The source image and preview image are hidden only while shared artwork owns the trajectory. Release/cancellation restores source alpha and removes the overlay. Missing, clipped, unlaid-out or non-cloneable artwork uses the existing fade. Drawable replacement/detachment rejects borrowed content before drawing; the overlay is not an independent artwork cache.

Artwork rounding now belongs to the existing View outline and moving clip, rather than baking rounded corners into the loaded bitmap. Opening captures visible source geometry in the same UI frame before applying the mini endpoint. The moving artwork is explicitly above the elevated mini preview; ordering children alone did not suffice.

Existing control fade phases remain separate, keeping expanded and mini transport from overlapping. Feed/navigation, normal-video transitions and playback ownership remain unchanged. This is not a whole-sheet shared-shape transform, a replacement gesture physics engine or full Metrolist parity.

## Reference
Reviewed Metrolist `585c28bf6beb9a6933e3f53ebd94a63e1ff69dd7`, `PlayerArtworkHandoff.kt`: identity-scoped artwork sharing rather than an independent mismatched load. Independently implemented for zTube Java Views; no Compose code/assets copied.

## Validation
Final Android build [53099709280](https://github.com/ZahidIUBAT/zTube/actions/runs/53099709280) passed: **1616 tests, zero failures/errors, one skipped** (+5 native tests). Source `b068b1e04bdd3b882624bd4e0b591741be862bac`. Signing baseline, APK inventory, runtime audit, foundation and independent recognition checks passed.

Final visual transport `53100347165`: 37 exact-build images reconstructed with complete-part/digest verification. Six freshly inspected/retained in `design/evidence-1.17.86/`: five artwork positions (0/25/50/75/100%) and default portrait. Final docked artwork is visible above the preview. Other 31 final images were not freshly inspected. Earlier build `53098780003` passed tests but its visual review exposed the endpoint-layering bug; it is superseded. Runs `53097624681` and `53098092905` failed fixture/regression validation; `53097574923` was cancelled. None is final evidence. Local checks: 44 Python tests passed; runtime surface 224 Java / 267 XML; ZIP CRC/XML/diff checks passed, seven archive entries changed from held85, no path additions/removals.

CI/review found and corrected:
- A test fixture attempted to override Android’s final one-argument visibility method; switched to the overridable two-argument seam.
- `ImageView.setAlpha(0)` selected the deprecated drawable-alpha overload. Changed to float View alpha so drawable opacity is preserved; non-default alpha restoration is tested.
- Initial five-frame inspection showed endpoint artwork hidden below the elevated preview. Explicit overlay Z ordering and a native endpoint-pixel assertion now guard it.

The synthetic artwork fixture overrides visibility/attachment queries and uses an opaque coloured drawable. It tests geometry, drawing/layer ordering and release, **not real Activity visibility/lifecycle, real thumbnail selection, Glide cache eviction, artwork loading timing, inset/window geometry or phone frame pacing**. Existing early/late panel-fade fixtures are separate from the shared-artwork fixture; no integrated full-player motion trace is claimed.

Publication held. Real-phone motion/gesture timing is not validated by static synthetic renders. Full-sheet shared shape, shared mini-to-expanded decoded artwork delivery when the expanded image is not ready, spring/velocity response, queue/timer parity and earlier phone-QA gaps remain open.


## Test build identity
[Signed ARM64 APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/53099709280/artifacts/18385128828) — download the artifact ZIP and extract the APK.

- Version 1.17.86 / code 11786; APK 48,610,275 bytes.
- APK SHA-256: `e93585e12514ba99bf36c7b98484ba004b15865ce07a1a76735933a43a5d3140`
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`
- Source ZIP: 5,911,307 bytes; SHA-256 `99ac15365ceb45b355309b94391e887205d2f75576444e7e4c326c1114f63ccb`.
- Published release remains v1.17.75. PR remains open; no merge/publication performed.
