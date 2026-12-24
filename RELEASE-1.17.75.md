# v1.17.75 — normal-video captions / Music lyrics separation

Phone report: the overlay CC button opened LRCLIB Lyrics on an ordinary video. Root cause was an unconditional click binding to `showLyricsSheet()` in MobilePlaybackActivity, despite the original YouTube caption implementation still being present.

Changes:
- CC tap uses the existing YouTube caption toggle: disable selected captions, restore a previously used available track, or open the native captions picker when none can be restored.
- CC long-press remains the YouTube caption picker.
- Lyrics gear entry is present only for explicit Music presentation.
- Lyrics sheet entry also guards the presentation boundary: a normal-video invocation goes to the captions picker, never LRCLIB.
- Music retains its dedicated embedded lyrics toggle and existing adaptive-artwork player. Feed/navigation, playback engine and v71 cleanup are unchanged.

Two archive regressions pin CC tap/long-press routing, the caption-toggle internals, the guarded lyrics menu/entry, and Music embedded-lyrics ownership. Existing origin-policy tests cover Home/Search, Music, same-track metadata retries and Music-to-video transitions.

Validation pending Android CI. Local: 27 Python checks pass; runtime audit 217 Java/267 XML passes. No phone or live caption-provider validation performed. This fixes an actual normal-video regression, not a claim that the Music player now exactly matches every Metrolist feature. Full screenshot parity remains outstanding. Publication held until validation.

Music-only styling refinement: the collapse control is now circular, bottom actions form a connected group with rounded outer corners and narrow inner corners, and the primary transport label/icon are centered as a single unit rather than placing the icon at the far-left inset. No shuffle/overflow feature is reintroduced. Native render review remains required.

First validation (source `2caf22c`, CI `51508401514`) passed 1433 tests with 0 failures/errors and 1 skip. Native render review then caught a wrapped Play label due to half-pixel padding rounding; corrected with a single-line label, conservative inset rounding and an added native text-bounds regression across 320/360/800px and Play/Pause/Replay states. Final source must pass again. This is why initial green tests alone did not lift the release hold.

Final pre-publication validation: source `c9c8a054b6c8f15048f7b069c299090992dfbf01`, CI `51510911862`: **1434 tests, 0 failures, 0 errors, 1 skipped**. Build/signing, certificate, APK inventory and runtime-removal gates passed. All six synthetic renders reviewed (portrait, adaptive, dark, wide, lyrics, embedded lyrics). New native label-bounds regression passes across all three transport states and sizes. The earlier custom padding invalidated text layout after layout; padding now resolves during measurement. No assertion was removed.

Publication hold removed after those checks; final release build must pass the same gates. This is a focused video-caption boundary correction plus Music styling refinement, not complete Metrolist parity or phone validation.
