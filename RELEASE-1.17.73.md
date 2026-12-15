# zTube 1.17.73 — player refinement (in progress)

Follow-up to phone feedback on v72: both visual controls and behaviour need closer alignment with the current Metrolist player.

First implementation pass replaces text-button grids with centered icon controls, retains accessible action labels and 48dp minimum targets, and shows Like and repeat-all/list/one selection through tint and appropriate repeat-one glyph. Existing host callbacks remain the action owners. Existing feed/navigation and v71 cleanup are unchanged.

Not yet released or Android-validated. Local 25 archive guards and 215-file syntax parse passed before the additional icon regression test. Required next: Android API compilation, full suite, fresh visual review, detailed control/action audit against the pinned upstream and device verification. Do not present this first pass as full Metrolist functionality or parity. v72 remains the published prerelease.
