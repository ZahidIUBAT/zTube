# zTube 1.17.59 — queue search and multi-select

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.59/zTube-1.17.59-arm64-v8a.apk) · [Release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.59)

## New

Player gear → **Manage local queue** now supports:

- **Search upcoming titles**: case-insensitive literal search of the current local queue snapshot, not a network/catalogue search. No automatic keyboard opening.
- **Select items**: switch the list to multiple-choice mode and tap rows to select/deselect. Cancel selection clears it and restores normal per-item actions.
- **Selected next**: move all selected items to the front of upcoming playback, preserving their original queue order, not tap order. Unselected items retain their relative order. Current playback/history remain untouched.
- **Remove selected**: show the selected count and require confirmation before removing all selected upcoming items.
- Bulk edits use the existing whole-queue/current snapshot guard and one-level conditional Undo. External queue edits/advances refuse a stale bulk edit rather than applying it to new rows.

Search maps rows back by object identity, not visible row number or video-ID equality. Original queue numbering is displayed beside filtered results. Selection persists across search changes, including hidden selected rows; the count explicitly includes hidden selection, and the removal confirmation reiterates it. Both bulk operations include hidden selected rows. Successful or failed edit attempts clear selection; explicit Refresh also clears selection and invalidates Undo. Selection/search/Undo are sheet-local and not persisted across reopening.

Search changes visibility only: the existing Shuffle upcoming and Clear upcoming actions still affect the entire local upcoming tail, not just search results. Use Select items and Remove selected for a targeted edit.

No selected rows means the bulk buttons do nothing. Moving already-front selected rows can be an order-preserving successful edit; Undo restores that same prior order. Existing per-row boundary no-ops retain their generic unavailable/changed message.

## Scope

Local upcoming queue only, as in 1.17.58. Use existing Add to queue actions to populate it. This does not fetch a whole remote playlist, mutate a YouTube playlist, change the native remote playlist card, disable autoplay, or save a queue across app restarts. Clearing/removing all local upcoming items may still allow remote/autoplay continuation. Existing repeat/shuffle settings remain authoritative.

The sheet remains a snapshot: Refresh after external queue changes. No drag reorder, select-all button, queue import/export or saved-queue library is included. Media, subtitles, notes, accounts, original documents and playback preferences are not modified. No online request/new playback session is added. New labels use English fallback; independent Java/XML work, no Flow source copied.

## Phone checklist

1. Populate a local queue, open Manage local queue and search a title substring. Verify original queue numbers and correct per-item move/remove actions on filtered results.
2. Enter Select items, select rows under one filter, then change the filter. Confirm the selected count includes hidden rows; clearing the query should restore their checks.
3. Tap Selected next: selected items should move together in original queue order without interrupting current playback. Undo should restore the exact prior order.
4. Select multiple items, choose Remove selected, cancel once, then confirm. Verify hidden selected rows are included, current/history/media remain, and Undo restores all removed items.
5. Let the queue advance/add another item externally before a bulk edit or Undo. The stale operation must fail safely. Refresh should show the current snapshot and clear selection/Undo.
6. Test no matches, empty queue, duplicate titles, different objects with the same video ID, no selection, Cancel selection and selecting every upcoming row manually.
7. Check light/dark themes, large fonts, keyboard reachability, portrait/landscape, list scrolling and checkbox accessibility. Compact controls have not been tested on a physical phone.
8. Recheck next-item playback under existing repeat/shuffle modes, PiP/background playback, Shazam, imported/native captions, sleep countdown and notes backup/restore.

## Validation

- [Build 49270517228, attempt 2](https://github.com/ZahidIUBAT/zTube/actions/runs/49270517228/attempts/2): signed compilation, signing pin, APK inventory, runtime audit, full regression suite and public Release upload passed.
- **1,500 tests total: 1,499 passed, 1 skipped, zero failures/errors.** Fourteen new tests cover literal/case-insensitive/empty search, identity indexing, ordered bulk moves, removals, both bulk Undo paths, empty/invalid/duplicate selections, selecting the whole tail, stale queue advance and search nonmutation.
- Initial attempt failed to download an existing player test's Robolectric Android runtime; the unchanged retry completed all tests. No dependency versions or test requirements were weakened.
- [Live Shazam fixture 49270517240](https://github.com/ZahidIUBAT/zTube/actions/runs/49270517240): passed, Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Not a phone microphone test.
- APK **48,546,825 bytes**, SHA-256 `2834c1941b3359da7818b3fe58f33c5a10a29531fd12433748f94cecd096e7c7`; public asset digest matches build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.

Source commit: `d3018285c4555b66b3913b055fc3a7a50c202d47`. Archive: **5,839,242 bytes**, SHA-256 `f63a5d3f9a1820664bb322ff1a23347b5abcdb0b059906f4c9177f32fe8c4baa`; 1,458 entries. CRC, version, root/bundled workflow equality and mobile XML checks passed. Runtime-surface audit: **207 mobile Java / 263 mobile XML**. Release-verification tooling: nine tests passed.

No physical-device testing was performed. Automated model/regression checks are not proof of actual next playback, checkbox/filter UI, hidden-selection comprehension, keyboard/accessibility/layout, PiP or remote-playlist interaction.
