# zTube 1.17.53 — private timestamp notes

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.53/zTube-1.17.53-arm64-v8a.apk) · [Release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.53)

## What's new

Open **player gear → Private timestamp notes**.

- **Note at current time** captures playback position when pressed, not after typing. Save a multiline note (up to 1,000 UTF-16 code units).
- Tap a saved note to seek back using the existing player. The existing play/pause state is not deliberately changed.
- Hold a note to edit its text or delete it after confirmation. Editing preserves its original timestamp and stable key.
- Notes are sorted by timestamp; notes at identical timestamps are allowed.
- **Export → Timestamp notes text** opens Android's create-document picker. The export contains hour/minute/second/millisecond timestamps and note text. It is a readable text export, not an import/restore format.
- The same export option is available in the existing offline-file export menu whenever that video has notes.

The sheet is pinned to the video ID it opened for. After queue advance, old notes cannot seek the new video, and adding a note is refused until the sheet is reopened for the current video. Exports still refer to the original video's notes. Seeking clamps to a known positive duration.

## Storage and limits

Notes are stored in private app files, separately from subtitle/lyrics/chapter caches and downloaded media. No online API, account sync or clipboard operation was added. Android/OS app-data backup policies can still apply; "local" is not an encryption or backup-exclusion claim.

- Up to **100 notes per video**, **200 video records** and timestamps from zero through seven days.
- New records/notes beyond the bounds are rejected rather than silently evicting user-authored notes.
- Atomic JSON writes; failed validation/writes preserve the existing record. Corrupt/unreadable records produce an error rather than being treated as an empty list that the editor can overwrite.
- Deleting the last note removes that video's record and frees a slot. Deleting notes does not remove media, original documents or previously exported text.
- Notes are not embedded in media or included in metadata JSON. No notes import, automatic recovery, cross-device sync or search UI is included in this batch.
- Recovered files use their existing local video ID; no remote identity is guessed. A different recovered URI/ID does not automatically inherit another record's notes.
- Bounded note reads and writes currently run on the UI thread. Physical-device storage latency has not been measured. Text export writing uses the existing background file worker.
- New labels use the English fallback. This is independently implemented Java/XML work; no Flow implementation files were copied.

Export important notes before clearing app data or uninstalling. A failed export can leave a newly created incomplete destination file; the app reports an error rather than claiming success.

## Phone checklist

1. Update over the existing signed app. During playback, open Private timestamp notes, press Note at current time, type a multiline note, and save. Verify the timestamp was captured when pressed.
2. Add another note while paused; tap both notes and check seek position and play/pause behavior. Edit one note and confirm its timestamp remains unchanged.
3. Close/reopen the sheet and restart the app; notes should remain under the same video. Test offline playback and a recovered local file without assuming remote association.
4. Let the queue advance while the old sheet is open. Old notes must not seek the new video; adding must fail rather than attach the new position to the old video.
5. Export Timestamp notes text through Files and check timestamps, Unicode and line breaks. Cancel another export and ensure no notes are lost.
6. Delete one note, cancel another delete, and delete the final note. Verify media, subtitles, chapters, lyrics and exported files remain untouched.
7. Check light/dark themes, portrait/landscape, large fonts, keyboard reachability, scrolling, long-press accessibility and storage errors.
8. Recheck Shazam, subtitle import/export, native CC, navbar swiping and automatic downloads. No changes to their intended behavior were made.

## Validation

- [Final build 49237934785](https://github.com/ZahidIUBAT/zTube/actions/runs/49237934785): signed ARM64 compilation, certificate verification, APK inventory, runtime audit, regression suite and public Release upload passed.
- **1,388 tests total: 1,387 passed, 1 skipped, zero failures/errors.** Thirteen new component tests cover persistence/sorting/Unicode, video isolation, invalid replacement retention, text/time/count/video limits, duplicate-key rejection, path validation, deletion isolation, corrupt-read errors, stable edit data and formatted text export.
- [Live Shazam fixture test 49237934745](https://github.com/ZahidIUBAT/zTube/actions/runs/49237934745): Java/NumPy agreement 1349/1349; Java/Rust identification of *I Will Survive — Gloria Gaynor*, track 482734446. This is not a phone microphone test.
- Initial build 49236423780 and its retry compiled/signed successfully but were blocked before tests by Maven HTTP 429 dependency downloads. The final source tries the alternate official Maven Central endpoint first; versions and tests remain unchanged. The final full build passed.
- APK: **48,504,101 bytes**, SHA-256 `c7539dec91a75b4bc24e23b2549fe9bd53164e0ebbacb10edaf05d52af305b69`. GitHub asset digest matches the successful build identity.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.
- Local ZIP CRC, version, bundled/root workflow equality and all mobile XML checks passed (1,438 archive entries). Release-verification tooling: 9 tests passed.

Source commit: `81a77b991275e9aef786c2e2e7d2baa1a3116ea1`. Source archive: **5,813,190 bytes**, SHA-256 `2d831d73eb233acc49610b5584f02363bf42392b4a0cd4c708cbc9e903b9c941`.

Local runtime-surface audit passed for **201 mobile Java / 258 mobile XML files**. Automated tests do not establish physical-phone picker, seek, keyboard, accessibility/layout, device storage or microphone behavior. No physical-device test was performed here.
