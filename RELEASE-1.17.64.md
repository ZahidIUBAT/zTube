# zTube 1.17.64 — all-notes JSON backup and restore

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.64/zTube-1.17.64-arm64-v8a.apk)

## Use

Player gear → Private timestamp notes → **Files** → **Back up all notes JSON** / **Restore all-notes JSON**.

The existing single-video JSON backup, single-video restore and text export remain. The new backup includes all readable notes in zTube's private timestamp-notes directory, including recoverable AtomicFile backup entries. No device-storage scan is performed, and no filename from the chosen backup is trusted as a storage path.

Export uses Android's Create Document picker, suggested filename `zTube-all-notes.json`. Restore uses Open Document. Only the explicitly chosen content URI is used; no persisted URI permission, broad storage permission or new network call. File-provider behavior/cloud synchronization, if the user chooses such a provider, is controlled by that provider. This is not zTube cloud sync.

## Format and limits

A versioned `ztube-notes-library` JSON envelope contains per-video `ztube-timestamp-notes` v1 records. Each record carries an exact string video ID, note keys, timestamps and text. No media/audio, account tokens, titles, lyrics or captions are deliberately included. Notes and IDs are plain text, **not encrypted**: store/share this private file carefully.

- At most **8 MiB UTF-8**, **200 distinct videos**, **100 notes per video**, existing text/timestamp/key limits retained.
- Export rejects unreadable/corrupt local note files or an oversized library; it does not silently skip records or truncate notes. Libraries exceeding the combined file limit need the existing per-video backups.
- Export serializes/validates the snapshot before opening the selected output stream for writing. Provider write/flush/close failure may leave an incomplete or overwritten destination document; Android providers do not offer a universal atomic export transaction. Do not rely on a failed export. Previously separate backup files are not deliberately deleted.
- Import validates the format/version, exact string IDs, duplicate video IDs, per-video limits, key uniqueness and timestamp/text types using the existing note validator. Unknown formats or malformed records reject the backup. A single-video backup is intentionally not accepted by the all-notes importer; use the per-video option for that format.

## Restore preview and preservation

Before confirmation, display **video count, note count and approximately how many new notes would be added**, plus limits/privacy/merge behavior. Cancel/back dismisses without applying the imported notes.

Merge matches **exact video IDs only**; no cross-video migration or title/filename inference. Existing notes are retained. Incoming notes with the same timestamp and text are skipped even if their keys differ. A key collision with different content preserves both notes by assigning a new key to the incoming one. Same text at another timestamp is a separate note.

On confirmation, re-read current target notes under the same lock used by normal note edits, re-run capacity checks, and preflight every target merge before the first save. Edits made while the preview was open are preserved; counts may change. An over-capacity or corrupt target rejects the operation before committing imported notes. Untargeted notes are not overwritten.

Each changed video's save uses the existing AtomicFile mechanism. A whole-library merge is **not a single disk transaction**. If storage fails during writing, earlier video merges remain committed; a dedicated **Restore incomplete** dialog reports processed-video and newly-added-note counts and does not claim success. Retrying the same file safely skips already-imported duplicate content. No automatic rollback deletes the earlier merges. Once confirmation starts a merge, leaving/rotating the activity is not a request to roll back writes.

An empty valid library is a harmless zero-count restore. Files with no new content do not rewrite existing videos. Success reports actual processed-video/new-note counts. Export and import work runs on the existing serial IO executor; lifecycle guards suppress UI callbacks for destroyed/finishing activities. The shared note-storage lock serializes operations against edits; no claim that every pre-existing note I/O path is off-main or that contention was benchmarked.

## Preserved behavior

No player, queue, repeat, end-of-item/countdown timer, navbar gesture/transparency, theme preference, Shazam engine, account, lyrics/caption provider or stored per-video note schema change. English fallback labels are added; existing Notes count/help now mentions both file scopes. Further EQ work remains skipped.

## Validation

- [Build 49331989786](https://github.com/ZahidIUBAT/zTube/actions/runs/49331989786): signed ARM64 compilation, signing pin, APK inventory, runtime audit, full mobile/shared regression suite and public Release upload passed on the first attempt.
- **1,580 tests total: 1,579 passed, 1 skipped, zero failures/errors.** All 24 new library model tests passed, including injected first/mid-write failure counts and idempotent retry. No physical provider/Activity lifecycle test is implied.
- [Live Shazam fixture 49331989459](https://github.com/ZahidIUBAT/zTube/actions/runs/49331989459): passed; Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Not a physical microphone or notes-transfer test.
- APK **48,576,297 bytes**, SHA-256 `06a2f685f5b9b6646615c4829beaca5512cbd83a15f0b278c88cbc51e8797ff6`; public asset digest matches build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.

Local runtime-surface audit: **211 mobile Java / 267 XML**. Release-verification tooling: **nine tests passed**. **24 new library tests** cover empty/multi-video Unicode round trips, wrong format/version/scope, duplicate/invalid/numeric IDs, malformed timestamps and duplicate note keys, bounds, non-writing preview, existing-note preservation, content dedup/key conflicts, post-preview edits, preflight limits, corrupt local export refusal, AtomicFile backup recovery, unrelated-file exclusion, immutable video lists, injected first/mid-write failures and idempotent retry.

Source commit: `3dbc42931cfe12431b72d6b987038b9c9b648773`. Source archive **5,859,572 bytes**, SHA-256 `b95d44d05743f860c626b9eb97616bdb27c2501e5196b606b244a30ea0abb910`; 1,471 entries. Archive CRC/version/workflow equality and mobile XML parsing passed.

## Phone checklist / honest limits

No physical phone/file-provider lifecycle or storage-failure test was performed here. Injected save failures verify reporting/model semantics, not real filesystem/power-loss recovery. Automated tests do not establish provider durability or visual correctness.

1. Create notes on two videos, including Bangla/newlines and different timestamps. Back up all notes through the file picker; inspect/store the JSON privately, then restore and confirm preview counts. Existing duplicate notes should add zero.
2. Restore into a fresh/private test installation with the same video IDs. Check note text/timestamps, seek/edit/delete and both video associations. Verify the actual exported document before removing any app data.
3. Make a new note while a restore preview is open, then confirm. The new existing note must remain. Import conflicting keys and repeated content, then repeat the restore: both conflicting contents remain, second import adds zero.
4. Cancel picker/preview or press Back before merge. No imported notes should be applied. Rotate/background during picker, preview, export and confirmed merge; check result/lifecycle handling and avoid treating an interrupted export as reliable.
5. Try wrong-scope per-video JSON, malformed/oversized file, duplicate IDs, traversal-like IDs and a merge exceeding note/video capacity. Expect refusal, no partial imported writes from preflight failures, and no unrelated-note loss.
6. Test full/unwritable storage and provider write/close failures on disposable data. Export must not claim success on failure; a mid-restore write failure should explicitly report incomplete counts. Retry and verify deduplication. Do not use irreplaceable notes for fault testing.
7. Check empty library, light/dark/Pure Black, large fonts, portrait/landscape, Files labels/dialog scrolling, and returning to the Notes sheet after restore. Existing revision-based refresh should show merged notes.
8. Recheck per-video JSON/text options, note edit/search/seek, lyrics/imported captions, queue Undo, end-of-item sleep timer and Shazam.
