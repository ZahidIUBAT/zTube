# zTube 1.17.21 — downloads and offline reliability

Status: candidate; CI build/regression validation pending. Keep user-tested 1.17.20 as fallback.

## Changes
- Strict resumed HTTP range/length checks, verified end-of-stream and safe full-response restart.
- Prompt active-call cancellation, interruptible backoff and preserved parts after system/service interruptions.
- Queue shutdown handoff rechecks work before stopping the foreground service.
- Background, coalesced registry serialization with AtomicFile backup/recovery; malformed rows no longer discard every valid entry.
- MediaStore cleanup/publication checks, muxer resource cleanup and bounded sample buffers.
- Safer completed-file deletion/sharing; overflow-safe progress with existing-part accounting.
- Downloads tests added to the existing UI regression workflow.

Existing registry format retained; no intended history migration. No package identity, account, playback-engine, dependency or signing-material changes. Signing continuity has not been independently certificate-compared. Device behavior needs a phone check.

## Consolidated phone check (after CI passes)
1. Install over 1.17.20; confirm existing Downloads and normal playback still work.
2. Download a video and an audio-only item; play both offline.
3. Interrupt a download (network off/on), Retry if needed; check it finishes and plays.
4. Cancel a running download, then queue another; check cancellation is prompt and the next item starts.
5. Share and delete a completed file; confirm the list and storage agree.
