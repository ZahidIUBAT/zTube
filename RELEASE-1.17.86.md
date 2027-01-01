# 1.17.86 — Music artwork transition stage (held)

## Change
Expanded-player/mini-player transitions can now carry the same visible artwork along an interpolated rectangle rather than fading it out at one location and appearing at the other. The overlay draws an independent drawable constant-state with uniform centre-crop and interpolated corner clipping. No screenshot bitmap, new playback engine or extra artwork fetch is introduced by the overlay. The existing mini preview still has its existing image loader.

The source image and preview image are hidden only while shared artwork owns the trajectory. Release/cancellation restores source alpha and removes the overlay. Missing, clipped, unlaid-out or non-cloneable artwork uses the existing fade. Drawable replacement/detachment rejects borrowed content before drawing; no recycled Glide resource is intentionally retained after source replacement.

Existing control fade phases remain separate, keeping expanded and mini transport from overlapping. Feed/navigation, normal-video transitions and playback ownership remain unchanged. This is not a whole-sheet shared-shape transform, a replacement gesture physics engine or full Metrolist parity.

## Reference
Reviewed Metrolist `585c28bf6beb9a6933e3f53ebd94a63e1ff69dd7`, `PlayerArtworkHandoff.kt`: identity-scoped artwork sharing rather than an independent mismatched load. Independently implemented for zTube Java Views; no Compose code/assets copied.

## Validation
Pending Android CI and visual inspection. Publication held. Real-phone motion/gesture timing is not validated by static synthetic renders.
