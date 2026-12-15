# zTube 1.17.58 — local playback queue manager

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.58/zTube-1.17.58-arm64-v8a.apk) · [Release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.58)

## New queue controls

Open **player gear → Manage local queue**. This is the app's local `Playlist` queue, not a remote YouTube playlist editor. The older Playback queue action remains available under More.

The sheet displays the current local queue item and a numbered upcoming list. Tap an upcoming item to:

- **Move to play next** without immediately skipping the current item.
- **Move up / Move down** one position.
- **Remove from queue** without deleting media or changing a remote playlist.

Sheet actions:

- **Shuffle upcoming**, after confirmation: randomize only the local upcoming tail, retaining all entries.
- **Clear upcoming**, after confirmation: remove the local upcoming tail while keeping history and the current item.
- **Undo**: restore the immediately preceding successful edit while the queue's item references and current item still match the post-edit snapshot.
- **Refresh queue**: reload the snapshot. Explicit refresh discards Undo rather than risking restoration over externally changed data.

## Safety and playback semantics

Every edit passes the complete expected list and current-item identity back to the shared queue. A changed list/current item rejects the whole edit and refreshes the editor; no partial reorder/removal is applied. Undo is subject to the same guard, is one level only, and is lost when the sheet closes. New successful edits replace the previous undo state.

History/current prefix cannot be moved into the upcoming tail. Duplicate object references, invalid/empty videos and edits exceeding the existing device-dependent local queue bound are refused. The engine's existing current index is retained. Editing does not reload, pause/resume, seek or otherwise deliberately change current playback, and no media/account/caption/preferences data is rewritten.

The sheet is a snapshot, **not a live stream of queue changes**. If playback advances or another UI edits the queue, use Refresh; a stale attempted edit is refused rather than silently targeting a different item. Move up/down at a boundary, moving the already-next item to next, shuffle with fewer than two items and clearing an empty tail are no-ops reported by the same generic unavailable/changed message.

### Important distinction: local queue versus remote continuation

Use the existing video **Add to queue** action to populate the local playback queue. A chosen YouTube playlist's visible list is not necessarily fully materialized in this local queue. This manager does not automatically copy a remote playlist into it, fetch all playlist pages or upload changes to YouTube.

The existing shared suggestion controller consults local queued next items before its remote continuation path. Existing repeat/shuffle/queue-respects-playback-mode settings still apply. Clearing the local tail **does not turn off autoplay**, empty a remote playlist or promise that playback will stop at the end of the current video. Remote/autoplay suggestions may continue afterward. The existing remote playlist card below the player is not relabeled as the editable local queue and may still show its original ordering.

No new persistent queue format, cross-session queue save/restore, drag gestures, multi-select, queue search, queue import/export or immediate item-play action was added. These are possible follow-ups, not hidden claims of this batch. No new playback engine, service/session or network request is created by queue edits. New labels use English fallback. Independent Java/XML implementation; no Flow source files copied.

## Phone checklist

1. Use existing Add to queue actions to add several videos. Start playback, gear → Manage local queue. Check the current/upcoming items against the existing Playback queue view.
2. Move the last item to play next. The currently playing item/position must stay unchanged; pressing Next should choose the moved item under the existing applicable playback mode.
3. Move items up/down, remove one, then Undo. Verify ordering, membership, current index and history remain correct. Check boundary no-ops without losing items.
4. Shuffle upcoming, confirm, and verify current/history stay unchanged; Undo restores the exact prior upcoming order. Clear upcoming, cancel once, then confirm and Undo.
5. Make an edit, let playback advance or add an item elsewhere, then try Undo or another stale edit. It must refuse without restoring stale data over the new queue. Refresh should show the new snapshot and disable Undo.
6. Check remote playlist/Mix playback separately. Clearing the local tail must not be represented as remote playlist deletion or an autoplay-off switch. Native playlist ordering, repeat/shuffle preferences and suggestions should retain their existing semantics.
7. Test empty/single-item queues, local/offline items, light/dark themes, portrait/landscape, large fonts, TalkBack and sheet scrolling. Close/reopen: Undo should not survive the sheet.
8. Recheck background playback/PiP, native CC, imported captions, sleep countdown, notes backup/restore, Shazam and navbar-only swiping. No physical-device testing was performed here.

## Validation

- [Build 49263927048](https://github.com/ZahidIUBAT/zTube/actions/runs/49263927048): signed ARM64 compilation, certificate pin, APK inventory, runtime audit, full mobile/shared regression suite and public Release upload passed.
- **1,486 tests total: 1,485 passed, 1 skipped, zero failures/errors.** Eighteen new component tests cover upcoming-only snapshots, play-next/reorder/remove/clear/shuffle, current/history/membership preservation, one-level undo, stale external-addition/queue-advance/undo rejection, refresh invalidation, duplicate/prefix rejection and empty/boundary actions.
- [Live Shazam fixture 49263926946](https://github.com/ZahidIUBAT/zTube/actions/runs/49263926946): passed, Java/NumPy 1349/1349; Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Not a physical microphone test.
- APK **48,543,233 bytes**, SHA-256 `04ae18ad8bd63351beeb9117b47c7ad6bb20f8fa91a328d753185d9176922526`; public asset digest matches successful build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.
- Archive integrity/version/bundled-root workflow equality and mobile XML parsing verified (1,457 entries). Release-verification tooling: nine tests passed.

Source commit: `1b406a6874abfd5386e681233568a4ec4502c0e4`. Archive **5,837,454 bytes**, SHA-256 `0a1e53c7b314ca7967980bcb0899dfb9ff611e059ebaf62c3eeddf65057bd43c`.

Local runtime-surface audit: **207 mobile Java / 262 mobile XML files**. Automated queue-component/regression checks are not proof of physical phone UI, background/PiP behavior, remote playlist integration, actual next-item playback, accessibility/layout or engine lifecycle.
