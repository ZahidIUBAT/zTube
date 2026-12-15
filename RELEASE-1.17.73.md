# zTube 1.17.73 — player refinement

Follow-up to phone feedback on v72: both visual controls and behaviour need closer alignment with the current Metrolist player.

First implementation pass replaces text-button grids with centered icon controls, retains accessible action labels and 48dp minimum targets, and shows Like and repeat-all/list/one selection through tint and appropriate repeat-one glyph. Existing host callbacks remain the action owners. Existing feed/navigation and v71 cleanup are unchanged.

Published as a prerelease after full Android validation and synthetic render review. Real-device validation and full Metrolist feature parity remain outstanding.

## Validation
Source `3c4e80a845ea001bc81c4e8066d99fda3c3e00c1`, [CI 49597953574](https://github.com/ZahidIUBAT/zTube/actions/runs/49597953574): **1406 tests, 0 failures, 0 errors, 1 skipped**. Build/signing, baseline certificate match, APK inventory and runtime audit passed. All 25 local guards pass; 215 mobile Java/265 XML runtime audit passes. Fresh synthetic light/dark portrait and wide renders visually reviewed after successful CI.

Control audit: Play/previous/next use the existing presenter; Like uses existing rating feedback/undo; Download opens existing download actions; Repeat opens the existing mode chooser (not a new three-state repeat model); Lyrics/queue/sleep open existing sheets; collapse uses existing Back/minimize. No new provider/engine or feed changes. Buttons retain native labels while displaying centered foreground icons, without reviving retired custom accessibility hooks.

Scope limits: no shuffle, volume group, new queue/lyrics providers or exact Metrolist parity added. Device touch/account/network/cutout validation remains unperformed. This is an incremental visual/control-state refinement over v72, not the entire Metrolist feature set. Release hold removed only after tests and render review; final publication build must pass the same gates again.

## Published artifact
Final source: `b015587ac8c543ee1451f565c978ba1c26a83cd1`. [Release CI 49603707379](https://github.com/ZahidIUBAT/zTube/actions/runs/49603707379) passed **1406 tests, 0 failures, 0 errors, 1 skipped**, signing/certificate, inventory and runtime audit. Foundation and live Shazam workflows passed. Dependency-only retries now retain downloaded artifacts on the same runner; failed final tests still block release.

[Download ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.73/zTube-1.17.73-arm64-v8a.apk) — 48,556,491 bytes.
- APK SHA-256: `0f2227c88ea903440f6543dea54c11b9edc51fe70af485208f302d64d41eef59`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` (baseline match).
- Final source ZIP SHA-256: `e42b35ef5cd163b78912e777dd7f1361da6efbfb1d6d9b64455359389fa31437`.
- Prerelease confirmed; stable latest remains v1.17.68.
