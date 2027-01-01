# 1.17.87 — Whole Music sheet transition stage (held)

The transition now has one interpolated surface rectangle, from the laid-out Music panel to the destination mini card. The surface changes corner radius and colour continuously; full-size panel contents translate and crop within it rather than shrinking transport controls. Shared artwork retains its independent uniform-crop trajectory, above panel and endpoint preview. Existing separated transport fade phases remain.

Temporary panel translation, alpha, Z, clip bounds, outline provider and outline-clipping mode are restored on release. Missing geometry retains the existing fallback. Normal-video transition paths, playback owner, feed/navigation and header gesture thresholds/settling curves are unchanged.

## Reference
Reviewed Metrolist `585c28bf6beb9a6933e3f53ebd94a63e1ff69dd7`, `PlayerSheetContainer.kt` (interpolated container bounds/shape and phased content alpha) and `BottomSheet.kt` (translated, clipped sheet layer). Independently adapted for Java Views; no Compose code/assets copied. Existing zTube content-alpha phases remain rather than importing Metrolist's animation engine.

## Final validation
- Source `3cb037b29c5ad62286fd57bb13dde3be29d9ae74`; [build 53101638678](https://github.com/ZahidIUBAT/zTube/actions/runs/53101638678): **1619 tests, zero failures/errors, one skipped** (+3 native tests). Signing/inventory/runtime/foundation/recognition passed.
- 44 local Python checks; runtime surface 224 Java / 267 XML; ZIP CRC/XML/diff checks passed. Six changed archive entries from held86, no added/removed paths.
- Visual transport `53102392238`: 44 exact-build PNGs reconstructed with complete-part and SHA-256 verification. Nine freshly inspected/retained in `design/evidence-1.17.87/`: seven integrated whole-sheet/artwork positions (forward and reverse) and two actual Activity transition-method frames. Reverse 40% and 0% captures byte-match their forward counterparts. Other 35 final images not freshly inspected.
- The integrated fixture uses actual MusicPlayerPanel, explicit native AttachInfo window visibility and an opaque coloured drawable. The Activity fixture exercises actual transition methods but not the complete playback/network/lifecycle setup; artwork there retains fallback fade. Neither establishes real-phone visibility, thumbnail loading, inset behaviour, gesture/frame pacing, provider or audio-session correctness.
- Run 53100878918 cancelled; run 53100959473 failed an obsolete slide-offset expectation. The Activity test now asserts interpolated translation/clipping and verifies reset cleanup, rather than dropping the check. Intermediate review 53101644622 is superseded by the final exact-build review.

## Test build
[Signed ARM64 APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/53101638678/artifacts/18386142732) — download the ZIP and extract the APK.

- Version 1.17.87 / code 11787; APK 48,610,311 bytes.
- APK SHA-256: `45eee3c1f158be7b2637cb592ed4d37c76baee807f1b8d6f54b5b5f6bb455eb0`
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`
- Source ZIP: 5,913,261 bytes; SHA-256 `bf9f7bbba7e3192eb21f75c46389195cdebaf4435fa250b8c0ce96e548470dbb`.

## Remaining
Publication remains held; published v1.17.75 unchanged, PR open. This implements a unified sheet geometry but does not establish complete Metrolist parity or real-phone motion quality. Spring/velocity tuning, decoded mini-art delivery when expanded artwork is not ready, detailed control feedback, queue/timer parity and earlier phone integration QA remain open.
