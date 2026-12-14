# zTube 1.17.67 — edit saved queue items

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.67/zTube-1.17.67-arm64-v8a.apk)

## Use

Player gear → Manage local queue → Saved queues → tap a saved queue → **More → Edit saved items**.

Tap an item to choose the available actions:

- **Move to first**, **Move up** or **Move down**. Boundary actions are not offered when they cannot apply.
- **Remove** asks for confirmation and affects only the saved copy. Cancel leaves it unchanged.
- A saved queue must retain at least one item; trying to remove its last item explains how to return to More → Delete saved queue for explicit whole-queue deletion.

Changes save **immediately**, one operation at a time, with **no Undo/staged Save**. This is disclosed in the sheet. IDs, display titles and relative order of other items are retained. Successful edits refresh the parent saved-list snapshot; **Refresh** in the editor reloads the latest saved queue after a stale-data/error state. Editing a different saved copy does not rewrite other entries.

No live Playlist mutation, Play/Append callback, account-playlist edit, media deletion or network request occurs. Changing a saved copy does not rearrange an already-loaded playing copy. Existing Play now/Append confirmations, active-queue stale guards, repeat/shuffle/autoplay modes and unavailable-item error/recovery remain unchanged. Availability is not preflighted; IDs are displayed and titles can be stale.

This batch does not add drag handles, multi-select, adding arbitrary IDs, title editing, automatic snapshots, or Undo. The immediate per-item controls are deliberately narrower than a full playlist editor.

## Stale-data fix and integrity

- Every saved edit re-reads the current store under its synchronized lock and compares the expected **key, name and full ordered ID/title contents** before writing. A changed/deleted queue rejects the operation before any intentional save.
- The same full-content check now protects existing **Rename/Delete** dialogs. Previously those paths needed only matching key/name because item editing did not exist; they now cannot restore old item contents via a stale rename or delete an edited queue using an obsolete dialog.
- Name changes invalidate old item editors too. A successful edit returns the latest immutable snapshot so the next action targets the new contents. The original snapshot is never mutated in place.
- Shared validation still requires a nonempty queue, unique bounded IDs and supported names/titles/counts. Invalid move/remove indices, removing the last item, duplicate IDs or oversized edits reject without intentional store changes.
- Each operation rewrites the bounded saved-library AtomicFile with the existing recovery behavior. Corrupt store data fails rather than resets. A failed operation leaves the editor in an explicit error state, disables item actions and requires Refresh; real storage/power-loss durability is not certified here.
- A queue with the same key/name/contents is treated as the same snapshot even if an external sequence of changes returned it to that exact state; this is content-based guarding, not a persistent revision log.

Edits are included in subsequent saved-queue exports. Import continues deduplicating by ordered IDs: reimporting an older backup with a different order or removed items can intentionally add that older sequence as another saved queue, not overwrite the edited one. Display names may therefore be repeated. Existing external previews are snapshots; reopen them to see new saved contents.

## UI/lifecycle and preservation

Uses the shared responsive player-tool sheet, themed natural-width controls and Material item/removal dialogs. The editor is shown through the player's existing sheet presentation/landscape tracking. IO runs on a serial executor; callbacks suppress editor updates for closed/destroyed/finishing hosts. A confirmed edit already queued/running is not rolled back by closing/rotating the sheet. Reopen/Refresh to inspect the actual saved state after interruption.

No new Activity, broad storage permission, provider, playback service/session, file format or schema version. Existing saved queues and backups remain compatible. Current app-private limits are unchanged: 20 queues, 300 unique IDs per saved queue, 80-character names, 200-character display titles and 4 MiB store; active-playback capacity remains device-dependent. Clearing app data/uninstall still removes local saved data unless separately exported.

No navbar gesture/transparency, theme preference, accounts, notes/backup, captions/lyrics, Shazam fingerprint or sleep timer change. Further EQ work remains skipped.

## Validation

- [Build 49347100304, attempt 2](https://github.com/ZahidIUBAT/zTube/actions/runs/49347100304): signed ARM64 compilation, signing pin, APK inventory, runtime audit, full mobile/shared regression suite and public Release upload passed.
- **1,656 tests total: 1,655 passed, 1 skipped, zero failures/errors.** All 19 new edit model tests passed. This does not imply physical UI/Activity/playback validation.
- Attempt 1 was blocked before compilation by external Maven HTTP 429 fetching a build dependency (`asm-commons:9.9`). Retried unchanged source; attempt 2 passed. No test/dependency requirements were relaxed.
- [Live Shazam fixture 49347100175](https://github.com/ZahidIUBAT/zTube/actions/runs/49347100175): passed; Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Not a physical microphone or saved-editor test.
- APK **48,612,061 bytes**, SHA-256 `035f397df84d2069a1773ae8a7d5813495e74edca293400d345a188520b8079a`; public asset digest matches final build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.

Local runtime-surface audit: **216 mobile Java / 270 XML**. Release-verification tooling: **nine tests passed**. **19 new edit model tests** cover move-first/up/down persistence/order, removal, immutable original snapshots, invalid/last-item operations, stale edit/rename/delete in both directions, missing queues, sequential latest-snapshot edits, duplicate/invalid replacement refusal, unrelated queues and active playback preservation, edited export/import compatibility and title-sensitive stale checks.

Source commit: `2183e7268d4881116fd704933cfb595269c10267`. Archive **5,880,812 bytes**, SHA-256 `b0a996057a876f4b35f187d9bffe9bfa7a142a3887cf5564dafc4285ef7c3422`; 1,482 entries. CRC/version/workflow equality and mobile XML parsing passed.

## Phone checklist / honest limits

No physical phone/emulator screenshot, touch/keyboard, lifecycle, storage-failure or end-to-end playback test was performed here. Automated model tests/source wiring review do not prove OEM behavior or actual visual correctness.

1. Save a three-item online queue, open Edit saved items and move third → first/up/down. Reopen the saved preview and verify persisted IDs/titles/order. Load it with existing Play now to check real progression under a non-shuffle mode.
2. Remove a middle item, cancel once then confirm; only the saved copy changes. Current audio/queue, media files and account playlists must remain untouched. Last-item removal should explain whole-queue deletion instead of creating an empty entry.
3. Hold an old editor/options/rename/delete dialog while changing that queue through another legitimate path; stale operations must reject without restoring old items or deleting the edited copy. Refresh/reopen and retry with current contents.
4. Edit while another saved queue exists; verify it remains unchanged. Export/import after editing: exact edited sequence deduplicates; an older different sequence may be added as a distinct saved queue by design.
5. Close/rotate/background during read/write and reopen/Refresh. Confirm no stale UI callback or unintended extra mutation; remember a confirmed operation may complete after leaving.
6. Use disposable data to test corrupt/unwritable saved storage. Expect explicit refusal/disabled edit actions until Refresh, not an automatic empty-store reset. Verify AtomicFile recovery independently; do not use irreplaceable queues for fault tests.
7. Check light/dark/Pure Black, enlarged fonts, long names/titles/IDs, portrait/landscape, action menus, row scrolling and last-item guidance.
8. Recheck guarded Play/Append, live queue bulk/Undo, queue backup/restore, all-notes backup, end-of-item/countdown timers, captions/lyrics, PiP/notification and Shazam.
