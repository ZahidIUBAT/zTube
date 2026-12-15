# zTube 1.17.54 — timestamp-note backups, restore and search

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.54/zTube-1.17.54-arm64-v8a.apk) · [Release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.54)

## What's new

Open **player gear → Private timestamp notes**.

- **Search this video’s notes**: local, case-insensitive literal text search. Tapping or editing a filtered row acts on the correct note, not the original unfiltered index.
- **Files → Backup notes JSON**: save a versioned portable backup of this video's notes through Android's create-document picker. Stable note keys, exact millisecond positions and Unicode/multiline text are retained.
- **Files → Restore notes JSON**: select a backup with Android's open-document picker. A preview shows video ID, incoming count and approximate new-note count. Nothing is written before **Merge notes** is pressed.
- Existing text export remains available under **Files → Timestamp notes text**, through the existing export menu.
- Note reads and writes now run on background workers. The existing offline-file export-choice scan also runs off the main thread. Text search operates on the already-loaded in-memory list.

The sheet no longer refreshes the list on every timer tick. It checks an in-process revision counter and reloads changed note records in the background; existing scroll position is not periodically reset when data is unchanged. The search keyboard does not automatically open when entering the sheet. Worker completions guard activity lifetime and stale load generations.

## Safe merge rules

- A backup must identify the **exact same video ID** as the opened notes sheet. Wrong-video files are refused; there is no automatic remapping, remote lookup or guessed association.
- Same timestamp and exact text means duplicate content and is skipped even if keys differ.
- Different content with a conflicting key is kept as an additional note with a fresh key. Existing notes are not overwritten by restore.
- Same text at different timestamps is kept as separate notes.
- Restore re-reads current storage before merging, within the storage lock. New notes saved since the preview are preserved; preview counts are approximate.
- Restoring the same backup again does not duplicate its unchanged content. If the local note was edited since export, restoring its old content intentionally keeps both versions, rather than guessing which is authoritative.
- The entire merged record must fit the existing **100 notes/video and 200 video-record bounds**. An over-limit merge is rejected as a whole; existing data is not trimmed or automatically evicted.
- Individual add/edit/delete now reads and updates the latest stored record rather than writing a stale whole-sheet snapshot. Other keys are preserved. Same-key edits remain last-successful-write-wins; this is not a multi-user conflict resolution system.

## Format, privacy and limits

Backups use `format: ztube-timestamp-notes`, `version: 1`, `videoId`, and a `notes` array with `key`, integer millisecond `time`, and `text`. Restore is bounded to **1 MiB of UTF-8 input**, 100 notes, existing key/text/time limits, and rejects unsupported formats/versions, fractional/string timestamps, invalid keys, duplicate keys and video mismatches. The readable `.txt` export is not a restore format.

JSON export contains only this video's ID and note records, not media, accounts, credentials, playback history, lyrics or subtitles. Exported JSON/text is **plain, unencrypted data**: choose destinations accordingly. This feature adds no network request or automatic sync; cloud document providers and OS app-data backups may use their own network/storage policies.

No persistent URI permission is retained. Original documents are not edited by restore; only the app's private atomic note record is updated after confirmation. Canceling the picker or preview does not merge data. Empty backups add nothing. Invalid input and corrupt/unreadable existing storage produce an error, not an empty replacement. Failed exports may leave an incomplete destination file. Activity/process recreation can re-read an outstanding selected document and show its preview again, or retry an outstanding export; it does not silently restore without the merge confirmation.

Recovered files must retain the same local ID to accept their backup. Cross-video migration, all-library backup, notes sync, encrypted exports, importing readable text and embedded media-tag rewriting remain outside this batch. New labels use English fallback. Implementation is independent Java/XML work; no Flow source files were copied.

## Phone checklist

1. Update over the signed app. Add multiple notes, including Unicode/multiline text and repeated words. Filter by a word, tap a result and verify the correct seek; edit/delete a filtered result and verify no other note changes.
2. Files → Backup notes JSON, choose Files, inspect ID/timestamps/text, then restore it into the same video. Preview should show no new unchanged notes. Cancel the preview and verify no write.
3. Add/edit a note after export, then restore the older backup. Check that new notes remain and an older conflicting version is kept as another note rather than overwriting the edit.
4. Select the backup while viewing another video. It must fail without changing either video's notes. Try readable text, malformed/oversized JSON and invalid timestamps; all must leave current notes unchanged.
5. Test the 100-note bound with a merge that would exceed it: no partial import or eviction. Removing notes and retrying should permit a fitting merge.
6. Back up, delete one note, and restore the backup. Confirm the missing note returns; restoring twice should not duplicate unchanged content.
7. Test cloud/local providers, picker cancellation, activity backgrounding and restoration. Verify preview confirmation is still required and exported source files are unchanged.
8. Recheck large fonts, light/dark themes, keyboard reachability, long lists, queue-advance guards and paused/playing seeks. Shazam, native CC, subtitle import/export, navbar gestures and auto-downloads should retain their existing behavior.

## Validation

- [Signed build 49240006211, attempt 2](https://github.com/ZahidIUBAT/zTube/actions/runs/49240006211/attempts/2): ARM64 compilation, certificate pin, APK inventory, runtime audit, regression suite and public Release upload passed.
- **1,406 tests total; 1,405 passed, 1 skipped, zero failures/errors.** Eighteen new component tests cover backup round trips/Unicode, format/version/type rejection, duplicate keys, content deduplication, conflicting-key preservation, distinct-time retention, over-limit and wrong-video rollback, repeat-restore idempotence, key-level updates/deletes, literal case-insensitive search, empty files and size bounds.
- The first attempt reached the mobile suite but an existing player test could not download its Robolectric Android runtime artifact. The unchanged rerun completed the entire mobile/shared suite; no tests/dependencies were disabled or loosened.
- [Live Shazam smoke 49240006326, attempt 2](https://github.com/ZahidIUBAT/zTube/actions/runs/49240006326/attempts/2): passed, Java/NumPy 1349/1349; Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. The first attempt failed in the runner audio-decoder install step before recognition; its retry passed. This is not a device microphone test.
- APK **48,522,641 bytes**, SHA-256 `21dc2d3a5a68d731ed8a4dc0180f3eb83cf559bfbaa7f0c2c006150306a2b2c6`; GitHub asset digest matches build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.

Source commit: `9db3d9f1a9a8a86d81e4ff2f3f5c395e308fbd11`. Archive: **5,818,664 bytes**, SHA-256 `f2f8b7121075d80b3bd037b5bcb7983362711ead9906296edb76d261b3508198`; 1,440 entries. ZIP CRC, version, root/bundled workflow equality and mobile XML verified. Local runtime-surface audit: **202 mobile Java / 258 mobile XML**. Release-verification tooling: **9 tests passed**.

Automated component checks are not proof of phone picker, accessibility/layout, keyboard, process-death, storage-latency or physical seek behavior. No physical-device test was performed here.
