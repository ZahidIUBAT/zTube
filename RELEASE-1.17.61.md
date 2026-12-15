# zTube 1.17.61 — newer-feature UI polish and audit

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.61/zTube-1.17.61-arm64-v8a.apk) · [Detailed audit](AUDIT-1.17.61.md)

## Polish and fixes

- Shared treatment across **Lyrics, Transcript, Timestamp notes, Local queue and Recognition history**: matching heading/spacing, sheet handle, shaped search fields and theme-derived action surfaces.
- Natural-width, sentence-case actions with 48dp minimum height and 14dp rounded-squircle corners. Action rows scroll horizontally rather than squeezing several long labels into equal-width slots. Scroll indicators remain visible.
- Parent-constrained tool content with a shared 80% maximum height, respecting the existing tighter player caps rather than forcing fixed child heights.
- Separately scrollable headers capped at half the measured sheet height, keeping space for list content on short screens. Transcript search/follow controls stack instead of competing for width.
- Shared list empty states, preserving the recognition-history-specific message. No automatic search-keyboard opening; tool installation requests resize behavior when the keyboard is shown (subject to OS/window/player orientation behavior).
- Themed Material dialogs across the newer player tools, lyric lookup, note backups, collections/channel rules, recovery, recognition history and Downloads clear confirmations. Existing Material shape/colors are reused; ordinary positive actions no longer inherit the shared destructive-positive style.
- Queue **Selected next / Remove selected** are disabled when no items are selected.
- Notes read failures clear stale rows and keep the error status when filtering. Dismissed notes sheets reject late worker UI updates.
- Saved lyric and transcript reads/parsing now run in the background with loading states and stale/lifetime guards. Automatic lyrics lookup waits for cache loading, avoiding a query before saved lyrics are checked. Old lyric rows clear when the track changes.
- Sleep countdown buttons use the same action treatment. Recovery wait-screen padding uses dp instead of raw pixels.

## Preserved behavior

CC tap still opens Lyrics; hold/gear still opens native subtitles. Auto-lyrics remains optional and metadata-only. Native/imported caption selection, local queue guards/Undo, notes backup/restore and timer semantics remain.

No changes to navbar swipe direction/sensitivity, bottom Search placement, top/status-bar arrangement or transparency. No account, Shazam engine, media-file, package/signing-key or playback-service changes. Existing storage formats and saved data remain compatible.

Header controls can now require vertical scrolling; action rows can require horizontal scrolling. This is deliberate to retain readable text and leave list space, not an assertion that every control fits simultaneously at every font scale. Some bounded cache write/adjust/remove operations still run on the main thread; only reads/parsing were moved in this batch.

Live LRCLIB retrieval, actual audio/lyric synchronization, device/OEM lifecycle and visual/accessibility behavior remain unverified on a physical phone. This audit does not claim universal visual consistency was manually proven on every app page. See the [audit matrix and remaining checks](AUDIT-1.17.61.md).

## Phone checks

1. Open each touched tool in light/dark/Pure Black, portrait/landscape and enlarged text/display settings. Scroll headers/actions and lists independently; confirm shapes/colors and readable labels.
2. Open search keyboards and verify fields/actions/list remain reachable. Check empty/no-match lists and recognition-history-specific empty text.
3. In Local queue, confirm empty-selection actions are disabled, selection enables them, hidden selection counts and Undo still behave correctly.
4. Check lyrics cached/offline open, auto-lookup waiting for cache, track changes, Follow playback, native CC hold/gear and live LRCLIB matching on your phone.
5. Test transcript imports/refresh, notes read/error/dismissal, note backup previews, recovery and collection/channel/clear confirmations. Cancel dialogs and ensure no data changes unexpectedly.
6. Recheck player gestures/navbar, PiP/background return, timer/Doze and signed update installation.

## Validation

- [Final build 49289118678](https://github.com/ZahidIUBAT/zTube/actions/runs/49289118678): signed ARM64 compilation, certificate pin, APK inventory, runtime audit, comprehensive mobile/shared regression suite and public Release upload passed.
- **1,527 tests total: 1,526 passed, 1 skipped, zero failures/errors.** Nine new structural UI tests passed: button dimensions/background/disabled colors, header caps, action scroll wrappers, mixed-row wrapper behavior, portrait/short-landscape content space, empty state attachment and parent-constrained sizing.
- [Live Shazam fixture 49289118758](https://github.com/ZahidIUBAT/zTube/actions/runs/49289118758): passed, Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Not a phone microphone or LRCLIB test.
- Earlier source attempts encountered external Robolectric/Maven runtime download failures (including HTTP 429). Superseded builds were cancelled as source corrections were added. The final source completed its full CI checks; no tests or runtime audit requirements were weakened.
- APK **48,549,953 bytes**, SHA-256 `5eb431ebf144363fdd425462f3396955c82ebfd244d0bc61d2fd59c2b0ddeb5f`; public asset digest matches final build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.
- Final archive integrity/version/workflow equality and mobile XML parsing passed (1,465 entries). Release-verification tooling: nine tests passed.

Source commit: `0009398c6319ee935b34254b8ed0b8cdbbbe1440`. Archive **5,848,676 bytes**, SHA-256 `c211c69fc1a306886d2a8c4eb5dc31de6b66c2fa863cddf0e51c468a701f0bbd`. Mobile runtime-surface audit passed: **209 Java / 265 XML files**. Release-verification tooling: nine tests passed.

No physical-device test or emulator screenshot audit was performed. Structural measurements and automated tests are not substitutes for actual phone layout, keyboard, touch, accessibility, provider or synchronization testing.
