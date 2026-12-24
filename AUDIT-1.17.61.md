# 1.17.61 UI consistency / newer-feature audit

## Scope and evidence

Reviewed the newer lyrics, transcript/imported-caption settings, notes/files, local queue, sleep countdown, recognition history, collection/channel automation dialogs, recovery flow and Downloads clear-data confirmations against the existing mobile theme and player sheet conventions. Ran the repository-wide mobile runtime/XML surface guard and comprehensive mobile/shared CI suite. Compared the new archive with released 1.17.60: 17 changed/added entries including version and test files; no recognition engine, navbar, account, download worker, playback controller or storage format changes.

This is source/component/regression validation, **not a claim to have visually inspected every page on a phone**. There is no Android device/emulator screenshot or manual touch test from this sandbox. Live LRCLIB remains unverified.

## Findings and fixes

| Area | Finding | Fix |
|---|---|---|
| Lyrics/transcript/notes/queue/history | Independent ad-hoc sheet headers, button sizes and spacing | Shared `PlayerToolsUi` treatment: handle, 20sp heading, consistent field/action padding and existing theme-derived colors |
| Tool action rows | Equal weights squeezed several long labels into narrow buttons | Natural-width actions inside horizontal scroll rows with visible scroll indicators; 48dp minimum height, sentence case, 14dp rounded-squircle corners and disabled text state |
| Short screens / landscape | Stacked headers could consume list height; fixed child heights could fight parent/keyboard caps | Parent-constrained MATCH_PARENT content under a shared 80% maximum; controls occupy a separately scrollable header capped at half the measured sheet height; list/empty body retains the remainder |
| Transcript search + follow | Field and long action competed for one horizontal row | Stack mixed field/action controls; full-width search with shaped theme-colored field |
| Empty lists | Blank list surfaces did not explain absence of rows | Shared body empty state, preserving recognition history's existing specific message |
| Dialog consistency | New tools used platform AlertDialogs despite existing Material dialog styles | Material builders + inherited `MobileToolAlertDialog` overlay across lyrics, transcripts, notes/backup, caption options, collections, channel rules, recovery, recognition-history and Downloads clear confirmations |
| Dialog semantics | Existing shared alert overlay treated every positive action as destructive | Tool overlay uses the neutral existing button style; confirmation messages remain explicit; validation/cancel handlers preserved |
| Lyrics/transcript reads | Cache IO and parsing during sheet opening/refresh ran on main | Background reads/parsing, loading state, generation/lifetime guards; automatic lyrics lookup waits for cache-read completion |
| Lyrics track transitions | A newly selected track could temporarily retain previously rendered rows while loading | Clear old document/rows before loading the new track; retain request/video guards |
| Queue bulk controls | Empty-selection actions remained enabled but did nothing | Disable Selected next / Remove selected until at least one item is selected; hidden selection counts preserved |
| Notes read errors | Stale note rows could remain after a read failure; filtering could overwrite error status with normal counts | Clear stale rows and preserve read-error status during filtering; reject updates while unreadable |
| Notes dismissal | Worker UI completion could target a dismissed sheet in an otherwise living Activity | Dismiss marks sheet closed, invalidates pending loads, and suppresses late UI completions |
| Recovery wait screen | Padding was hardcoded in pixels | Use 16dp, matching tool spacing |
| Sleep countdown | Default buttons differed from newer tool controls | Apply the same action styling inside the existing scrollable timer scaffold |
| CC routing maintenance | Old comments still described the retired tap-to-toggle behavior | Comments now reflect direct Lyrics tap and native subtitle hold/gear behavior |

## Preservation audit

- No change to navbar-only continuous swipe direction/sensitivity, bottom Search, status-only top, transparency or main navigation arrangement.
- No change to signing keys, app icon, account credentials or package identity.
- No change to Shazam microphone/fingerprint/provider implementation; recognition-history presentation only.
- No new network provider, analytics, service/session, persistent permission or media-writing operation.
- No changes to queue model/guards/Undo semantics, sleep timer state machine, caption timing projection, or notes/lyric/subtitle storage formats.
- Existing app-private saved data remains; clearing caches/deleting notes still uses the prior explicit confirmation paths.
- Existing main theme and Pure Black attributes are reused, not replaced by hardcoded light/dark surfaces. Existing Material sheet shape handling remains authoritative.
- Runtime surface guard preserved; no forbidden debug/accessibility hooks were added to bypass it.

## Automated validation

- [Final build 49289118678](https://github.com/ZahidIUBAT/zTube/actions/runs/49289118678): signed ARM64 compilation, certificate pin, APK inventory, runtime audit, comprehensive mobile/shared regression suite and public Release upload passed.
- **1,527 tests total: 1,526 passed, 1 skipped, zero failures/errors.** Nine new structural UI tests passed: button dimensions/background/disabled colors, header caps, action scroll wrappers, mixed-row wrapper behavior, portrait/short-landscape content space, empty state attachment and parent-constrained sizing.
- [Live Shazam fixture 49289118758](https://github.com/ZahidIUBAT/zTube/actions/runs/49289118758): passed, Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Not a phone microphone or LRCLIB test.
- Earlier source attempts encountered external Robolectric/Maven runtime download failures (including HTTP 429). Superseded builds were cancelled as source corrections were added. The final source completed its full CI checks; no tests or runtime audit requirements were weakened.
- APK **48,549,953 bytes**, SHA-256 `5eb431ebf144363fdd425462f3396955c82ebfd244d0bc61d2fd59c2b0ddeb5f`; public asset digest matches final build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.
- Final archive integrity/version/workflow equality and mobile XML parsing passed (1,465 entries). Release-verification tooling: nine tests passed.

Nine new Robolectric component tests cover button dimensions/background/disabled state, header limits, action-row scroll wrapping, mixed-row preservation in the wrapper, measured portrait/short-landscape list space attached empty state, and parent-constrained sheet sizing. These are structural measurements in a test environment, not screenshot approval or full font-scale coverage.

## Remaining device/provider checks

1. All touched sheets and confirmations in light, dark and Pure Black, portrait/landscape, normal/large fonts and display zoom.
2. Scroll both header/actions and list; verify the split remains understandable and all actions/fields are reachable with the keyboard open.
3. Lyrics auto lookup (live LRCLIB), actual line/audio sync, native CC hold/gear, imported caption switching and queue-track changes.
4. Queue checkbox/filter/hidden selection, disabled actions, bulk confirmation, stale guards and Undo.
5. Notes add/edit/read failure handling, file-provider preview/cancellation/restoration, async dismissal and media retention.
6. Timer screen, engine release and screen-off/Doze; PiP/background return and player sheet orientation caps.
7. Recognition history, recovery/collection/channel dialogs and Downloads confirmations; no account/OEM behavior is certified by component tests.

Cache reads/parsing were moved off-main, but some existing bounded write/adjust/remove paths still run on the main thread. Device storage latency and full-screen reader redesign remain follow-ups, not silently claimed fixed. Long source lyrics/cues and unlocalized fallback labels still need visual inspection.
