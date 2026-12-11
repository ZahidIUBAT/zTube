# zTube 1.17.21 — downloads and offline reliability

Status: signed ARM64 APK built successfully; automated regression suite passed. Phone validation pending. Keep user-tested 1.17.20 as fallback.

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

## Verified build
- Actions: https://github.com/ZahidIUBAT/zTube/actions/runs/48853289122
- Build commit: `a10e6ffa78f28f6efc3be750893cd570b007e6e8`.
- Regression check `150229764935`: **95 tests, 0 failures, 0 errors, 0 skipped** (UI plus downloads lane).
- Download artifact: `zTube-1.17.21-arm64-v8a-apk` (48,173,661 compressed bytes).
- Source: `zTube-v1.17.21-Source.zip`, 12,272,942 bytes, 1,419 files; ZIP CRC check passed.
- Source SHA-256: `e1b42250e05ca1454a88f167ffcb73da6fa08492fc47216b188471ed92713110`.
- Archive version: 1.17.21 / 11721. Archived and root workflows match; executable Gradle wrapper preserved.
- All downloads Java sources/tests passed local syntax parsing; 261 mobile XML files parsed successfully.

Automated tests do not substitute for Redmi storage-provider, real CDN, offline playback or foreground-service behavior checks. No measured performance or battery-life claims.
