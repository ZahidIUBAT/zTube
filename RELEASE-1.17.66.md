# zTube 1.17.66 — saved-queue backup and restore

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.66/zTube-1.17.66-arm64-v8a.apk)

## Use

Player gear → Manage local queue → Saved queues → **Queue backup files**.

Choose **Export saved queues** or **Import saved queues**. The explanatory dialog discloses private data, file-provider behavior and that importing does not start playback/change the active queue. After returning from import, tap **Refresh** in Saved queues to reload the list.

- Export all saved queues as `zTube-saved-queues.json` through Android Create Document. Snapshot contains stored keys, queue names, ordered video IDs and shortened display titles. It is not an export of an unsaved active queue: save that queue first.
- Import through Open Document; UTF-8 JSON is bounded and validated before a confirmation dialog.
- Preview incoming queue count, total item entries, approximately new queue count and duplicate-sequence count. Cancel/back before confirmation applies no imported queues.
- Confirm **Merge saved queues** to re-read current saved data, recompute counts/capacity and merge. Existing queues, names and titles are preserved.
- A queue is a duplicate if its entire ordered video-ID sequence matches an existing or earlier incoming queue, regardless of name/title differences. Same IDs in a different order are a separate queue. Different contents with a colliding stored key receive a fresh key so both survive. Same display names are allowed.
- Repeating the import safely skips duplicate sequences, including previously re-keyed queues. New queues append in file order. Success reports actual added/duplicate counts.
- Import changes only the saved library: it never calls Play/Append, mutates the active Playlist, downloads media or modifies account playlists.

## Limits and storage safety

The portable format is the existing versioned `ztube-saved-queues` v1 envelope; per-item validation remains shared with the saved store. Unknown formats/versions, non-string IDs/names/titles, duplicate keys or per-queue video IDs, invalid IDs/text and oversized/count-limit data are refused. Notes/lyrics/per-video text backups are not queue backups. Excessive JSON nesting (over 32 levels), trailing documents and nonstandard single-quote/comment syntax are refused before applying the import; ordinary braces and escaped quotes inside double-quoted titles remain valid.

Bounds remain **4 MiB UTF-8, 20 saved queues total, 300 unique video IDs per queue, 80-character names and 200-character display titles**. The incoming file and final merged library must both validate. A merge over capacity rejects the entire import, not a silently truncated subset. Empty valid backups are harmless; duplicate-only imports can succeed at full queue capacity without a write. Existing active-device queue capacity still applies later when playing/appending saved queues.

Store operations are synchronized; validation and whole-merge planning precede a single existing AtomicFile write. This is not the all-notes per-video partial-merge model. Corrupt existing saved data blocks import rather than being replaced with an empty default. Storage failure reports failure; AtomicFile is used for rollback/recovery, but no physical power-loss/OS/provider durability guarantee is claimed.

Export reads/encodes the whole saved snapshot before opening the selected output stream. A file-provider write/flush/close failure can leave an incomplete or overwritten destination document; do not rely on failed exports or assume an earlier copy at the same URI survived. Verify backups separately before removing app data. File-provider output is not a universal atomic transaction.

## Privacy, lifecycle and scope

The selected document contains private queue names, IDs and display titles in plain text, **not encrypted**. It contains no deliberate audio/media data, account credentials, stream URLs, local-file URIs, playback positions, remote playlist continuations, notes or lyrics. Extra unrecognized JSON fields are not used to open paths/URLs or start playback. Valid IDs are treated only as identifiers, not filesystem paths.

Uses the explicit chosen content URI only; private transfer Activity is not exported. No broad storage permission, persisted URI grant, storage scan, zTube cloud sync or new provider/network request is added. Choosing a cloud-backed Android file provider may invoke that provider's own upload/download behavior.

IO uses a serial executor; callbacks suppress UI on destroyed/finishing activities. Recreated activities with a selected URI re-read/revalidate/re-preview; they do not automatically confirm import. Once a confirmed import is queued/running, leaving the Activity is not a rollback request. The merge remains idempotent if the same file is retried. URI grants lost after process/task changes can cause an explicit failure; no background transfer schedule is added.

Opening the transfer Activity/file picker follows existing player background/PiP/engine lifecycle policies. Import itself does not issue a playback command, but this release does not override those existing policies or guarantee uninterrupted playback under every configuration/OEM. Refresh saved-list UI explicitly afterward; no automatic list observer was added.

Availability is not preflighted. Import does not fetch metadata or claim videos are available. Existing preview unknown-availability disclosure, Play/Append stale guards, repeat/shuffle/autoplay behavior and error/recovery paths remain unchanged. No navbar gesture/transparency, account, notes, captions/lyrics, Shazam fingerprint or media-session architecture change. Further EQ work remains skipped.

## Validation

- [Final build 49343033467, attempt 2](https://github.com/ZahidIUBAT/zTube/actions/runs/49343033467): signed ARM64 compilation, signing pin, APK inventory, runtime audit, full mobile/shared regression suite and public Release upload passed.
- **1,637 tests total: 1,636 passed, 1 skipped, zero failures/errors.** All 22 new transfer model tests passed. No physical file-provider/Activity-lifecycle test is implied.
- Earlier source builds were superseded/cancelled as parser hardening was added. Final source attempt 1 had two test-class initialization failures fetching Robolectric Android 13/14 instrumented runtimes (1,263 reported tests, two failures); unchanged retry completed the full suite. No test/dependency requirements were relaxed.
- [Live Shazam fixture 49343033377](https://github.com/ZahidIUBAT/zTube/actions/runs/49343033377): passed; Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Not a physical microphone or queue-transfer test.
- APK **48,591,825 bytes**, SHA-256 `4683ff4a53fbb4fc8fe104e82c3fab5d3167fde2d0a1a6cc845a936361883a3f`; public asset digest matches build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.

Local runtime-surface audit: **215 mobile Java / 269 XML**. Release-verification tooling: **nine tests passed**. **22 new transfer model tests** cover Unicode/order export parsing, non-writing preview/counts, preservation/append order, name/title-independent sequence deduplication, reverse-order distinction, colliding keys and retry after rekey, duplicate sequences within input, same-name distinct queues, current-data re-read after rename/save, whole-merge capacity rejection before/after preview, full-store duplicate-only import, corrupt-store refusal, empty input, malformed input/key duplication/oversize refusal no active Playlist mutation, excessive JSON nesting and trailing-document refusal (while braces/escaped quotes in titles remain valid).

Source commit: `23b6421c987f284e3c3013a6198d15199e098444`. Archive **5,875,813 bytes**, SHA-256 `95552565b0ffba197354877aab6f56d1ce536715192577aa04f58fcc6c5a08f6`; 1,479 entries. CRC/version/workflow equality and mobile XML parsing passed.

## Phone checklist / honest limits

No physical phone/file-provider/Activity-lifecycle or real storage-failure test was performed here. Model tests and source wiring review do not prove provider durability, UI behavior or end-to-end queue playback.

1. Save two queues, including Unicode names and distinct item order. Export through the picker, inspect/private-store the JSON, import on a disposable fresh install, and verify names/titles/IDs/order after Refresh.
2. Reimport: same ordered sequences should add zero regardless of renamed incoming labels. Reverse order should remain distinct; key collision with different contents must preserve both. Preview and final counts should be understandable.
3. While preview is open, rename or save another queue through a second legitimate path; confirm and verify current local data is retained and capacity is rechecked. Test exceeding 20 merged queues: reject everything, not a partial import.
4. Cancel picker/preview or press Back before confirmation: no imported entries. Rotate/background during picker, preview, confirmed import and export. Reopen/Refresh to verify actual state; a recreated Activity should require confirmation again.
5. Try wrong-format notes JSON, wrong versions, malformed UTF-8, invalid/traversal-like/non-string IDs, duplicate input keys/IDs, oversized file and corrupt existing store on disposable data. Expect clear refusal and no intentional local reset.
6. Test full/unwritable storage, document-provider denial, unavailable URI and provider write/close failure. Never rely on a failed export. Verify existing saved data/recovery independently; do not use irreplaceable backups for fault testing.
7. With playback active, import without choosing Play/Append. No direct active-queue mutation or automatic playback command. Check existing background/PiP/inactivity behavior while the external picker is open.
8. Check light/dark/Pure Black, large fonts, portrait/landscape, long preview text, file action labels and returning to Saved queues. Recheck guarded Play/Append, all-notes restore, sleep modes, lyrics/imported captions and Shazam.
