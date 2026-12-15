# zTube 1.17.73 — player refinement

Follow-up to phone feedback on v72: both visual controls and behaviour need closer alignment with the current Metrolist player.

First implementation pass replaces text-button grids with centered icon controls, retains accessible action labels and 48dp minimum targets, and shows Like and repeat-all/list/one selection through tint and appropriate repeat-one glyph. Existing host callbacks remain the action owners. Existing feed/navigation and v71 cleanup are unchanged.

Not yet released or Android-validated. Local 25 archive guards and 215-file syntax parse passed before the additional icon regression test. Required next: Android API compilation, full suite, fresh visual review, detailed control/action audit against the pinned upstream and device verification. Do not present this first pass as full Metrolist functionality or parity. v72 remains the published prerelease.

## Validation
Source `3c4e80a845ea001bc81c4e8066d99fda3c3e00c1`, [CI 49597953574](https://github.com/ZahidIUBAT/zTube/actions/runs/49597953574): **1406 tests, 0 failures, 0 errors, 1 skipped**. Build/signing, baseline certificate match, APK inventory and runtime audit passed. All 25 local guards pass; 215 mobile Java/265 XML runtime audit passes. Fresh synthetic light/dark portrait and wide renders visually reviewed after successful CI.

Control audit: Play/previous/next use the existing presenter; Like uses existing rating feedback/undo; Download opens existing download actions; Repeat opens the existing mode chooser (not a new three-state repeat model); Lyrics/queue/sleep open existing sheets; collapse uses existing Back/minimize. No new provider/engine or feed changes. Buttons retain native labels while displaying centered foreground icons, without reviving retired custom accessibility hooks.

Scope limits: no shuffle, volume group, new queue/lyrics providers or exact Metrolist parity added. Device touch/account/network/cutout validation remains unperformed. This is an incremental visual/control-state refinement over v72, not the entire Metrolist feature set. Release hold removed only after tests and render review; final publication build must pass the same gates again.
