# zTube 1.17.20 — search, settings and dialog reliability

Date: 2026-12-11

## Baseline and scope

Based on 1.17.19, which the user installed and reported as working and improving. This is one consolidated follow-up, with no intended playback-engine, codec/network-stack, signing, package ID, account or download changes. No new application dependencies.

## What to expect

### Video search suggestions

- Reject responses whose query no longer equals the current field text, including the 200ms debounce window before the next request is sent. Previously a response for the old text could briefly replace suggestions for what was now being typed.
- Cancel the delayed suggest reload and invalidate in-flight suggestion callbacks when the screen pauses. Refresh focused suggestions on return; do not update a paused/destroyed search screen with late results.
- Apply history mode and results together, with DiffUtil updates rather than two full-list invalidations. Identical responses do not rebind unchanged rows.
- Snapshot mutable provider Tag objects. Ignore null/blank rows so malformed input cannot crash row binding. Clear recycled suggestion click callbacks/text.

### Settings search

- Each index build has a cancellable one-shot UI request. Leaving the view cancels queued work, drops queued results and releases the view callback. A running build checks cancellation between pages rather than being interrupted during shared service/preference reads.
- A result must belong to the exact current view, not merely a fragment that happens to have a view again after recreation.
- The Clear action reflects input immediately, even before the settings index finishes loading.
- Delayed keyboard requests are removed on pause/destruction and only show for a resumed, attached, focused input. A request made during an enter transition is retried on resume instead of being silently lost. Returning from a settings result retains the existing query/results behavior.
- Destroyed views release the adapter, scroll/insets listeners, search index and view references.

### Matching and highlighting

- Infix matches of three or more Unicode code points are highlighted, consistent with the scorer, rather than only highlighting word prefixes.
- Unicode supplementary letters are preserved during normalization and lowercasing. Match lengths use code points rather than counting a surrogate pair as two letters.
- Highlight offsets cover whole supplementary characters and include decomposed accent marks, including after emoji. Existing accent-insensitive matching remains.
- The settings index snapshots its entry list rather than retaining the caller's mutable list.

### Dialogs, highlights and larger fonts

- Opening a choice dismisses the previous owned dialog; dismissing an old dialog cannot clear the newer dialog reference.
- Cancel delayed settings row highlights on view destruction, and cancel active highlights when their row detaches/recycles.
- Restore the highlighted row's previous foreground/ripple instead of clearing it to null. Skip the animated glow when system animations are disabled.
- Settings title bars, the settings search field/bar and suggestion rows use minimum heights with content-driven expansion, rather than clipping larger text into fixed-height rows. Normal-font minimum sizes are preserved.

## Automation and checks

Local checks:
- All 10 changed/added Java files passed syntax parsing. This is not local Android compilation.
- All 261 mobile source XML files parsed.
- Workflow YAML parsed; the archived and repository workflow copies match.
- Source ZIP CRC, version metadata, executable gradlew and required build paths verified.
- Source packaging excludes checked-out submodules, generated build/Git trees, local SDK configuration and signing-key file types.

The CI regression lane now selects 12 classes: the previous eight plus UiRequestTest, SettingsSearchTest, SearchTagAdapterTest and SearchLayoutSizingTest. New coverage checks cancelled/one-shot/main-thread result delivery, matching/ranking/caps/highlight offsets, suggestion snapshots/diff updates, and large-font layout measurement. This remains a focused suite, not exhaustive Android functional/device coverage.

No measured speed, memory, battery, FPS or APK-size claim. Physical-device behavior remains to be checked by installation feedback.

## One phone-testing round

1. **Search:** type and backspace quickly, including while suggestions are arriving. Refine with the trailing arrow, submit, go back/return, and briefly use voice search if you normally do. Suggestions should follow the current text and normal search should still work.
2. **Settings search:** search for a setting, open it, return, clear the query; then open/close settings search quickly a few times. Query/clear behavior should remain correct with no delayed keyboard popping onto another page.
3. **Choices/highlight:** open a settings result, scroll its highlighted row away, and open/close several choice dialogs. No persistent glow, lost row ripple or overlapping choices.
4. **Larger text:** optionally increase Android font size, then check settings headers/search and video suggestions. Rows should grow instead of cutting text vertically.
5. **Sanity:** play → minimize → restore and background playback, which are intended to remain unchanged.

## Source artifact

- File: `zTube-v1.17.20-Source.zip`
- Internal version: 1.17.20 / 11720
- Files: 1,414, under `zTube/`
- Size: 12,266,503 bytes
- SHA-256: `e48a21728b00c351436625415ee0da9b0ef4f6d5d322efc9950d6e5dd34eb2e5`

Retain 1.17.19 as the latest user-tested source fallback; remove obsolete 1.17.17 ZIP from the current root, keeping its Git history.

## CI outcome

**SUCCESS** — https://github.com/ZahidIUBAT/zTube/actions/runs/48848458494

- Source/build commit: `518740294e8aef88b5cac01acd3bb70825000a34`.
- Signed ARM64 release build passed. The workflow checked package `com.zahid.ztube`, version 1.17.20 / 11720 and APK signature validity. No independent certificate comparison with the previous APK was performed.
- **56 tests passed across 12 focused classes; 0 failures, 0 errors, 0 skipped.** This includes the prior 37 regressions and 19 newly added tests.
- Machine-readable test check: https://github.com/ZahidIUBAT/zTube/runs/150213218303
- Download artifact: `zTube-1.17.20-arm64-v8a-apk` from the successful run above.
- Also uploaded: `zTube-1.17.20-ui-regression-results` (HTML/XML and test log) and `zTube-1.17.20-build-log`.
- One preliminary run was cancelled to include a keyboard enter-transition lifecycle correction before handoff. Use the final successful run above.

Compared with 1.17.19, the source archive has 5 added files, 11 modified files and no removed source files. This report-only update does not change the APK/source archive or trigger another release build.

The build and tests establish compilation, packaging and the selected regression behavior. They do not establish physical-device smoothness, battery use, all dialog/keyboard interactions or complete functional correctness. The short phone checklist remains useful.
