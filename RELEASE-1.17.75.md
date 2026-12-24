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
