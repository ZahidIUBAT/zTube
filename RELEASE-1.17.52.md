# zTube 1.17.52 — offline transcripts and subtitle sidecars

## Install

- [Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.52/zTube-1.17.52-arm64-v8a.apk)
- [Checksum](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.52/zTube-1.17.52-arm64-v8a.apk.sha256)
- [Public release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.52)

Version 1.17.52 / 11752. Implementation/source commit: `85a5d277e0b186ce6826ae4eab964a437eb056d9`.

## New: searchable offline transcript

Open **player gear → Transcript and sidecars**. Import a UTF-8 SRT or WebVTT file for that video, then:

- Search cue text locally, case-insensitively.
- Tap a cue to seek the current video without deliberately changing play/pause.
- Long-press a cue to copy its text to the system clipboard. Copy is explicit, not automatic.
- Highlight the currently active cue, respecting end times and gaps. With overlapping cues, one currently active cue is highlighted while all cues remain in the transcript/export.
- Follow playback until manually browsing; **Follow playback** clears the search and resumes tracking.
- Keep the sheet pinned to the video it was opened for. A queue advance cannot make its old cue seek the new video.

The existing player's bottom-sheet presentation is used; no second player, media session or renderer is created. Opening the transcript does not automatically open the keyboard or make an online caption request.

**Important distinction:** this batch is an offline transcript/sidecar manager. Imported cues are **not installed as a native on-video CC track**. The existing Subtitles/CC selection remains separate and unchanged. There is no automatic YouTube caption retrieval, speech transcription or translation in this batch.

## Import, cache and export

**Import SRT/VTT** is available in the transcript sheet and a Downloads item's menu. Android's document picker reads a user-selected file; the app stores a parsed copy without retaining persistent access to the original. Valid imports intentionally replace that video's previous sidecar. Failed/invalid imports do not overwrite a valid cached document.

Supported basic data includes SRT sequence numbers, WebVTT cue identifiers/settings, fractional timestamps, multiline text, overlapping cues, BOM/CRLF normalization and a bounded timestamp range. Styling/voice/inline-timestamp tags are stripped; basic entities are decoded into inert text. WebVTT NOTE/STYLE/REGION blocks are excluded. Layout/style settings are not reproduced, and this is not a full WebVTT rendering implementation. Malformed cue ranges or blocks are rejected rather than silently inventing timing.

Bounds:

- Up to **1 MiB input stream / 512K characters**, 20,000 input rows and **3,000 cues**.
- Cue text at most 4,096 characters; timestamps at most seven days.
- Normalized sidecar sizes are checked so supported VTT/SRT exports can be reimported within the parser's character bound.
- Atomic per-video cache: **30 videos / 8 MiB**, oldest-used eviction. Export important files rather than treating an evictable cache as a permanent archive.

**Export offline files**, available from the player and Downloads menu, now adds:

1. **Subtitle WebVTT sidecar** (`.vtt`, `text/vtt`).
2. **Subtitle SRT sidecar** (`.srt`, `application/x-subrip`).
3. **Timestamped transcript text** (`-transcript.txt`). This is readable text, not a caption-file import format.

Exports normalize cue timing/text; they do not preserve original styling, cue IDs, notes or layout directives. Timing/text and overlapping cues are retained. Sidecar text is escaped appropriately for normalized exports, not interpreted as executable markup. Metadata JSON exports also include the cached normalized WebVTT, cue count and saved timestamp when available.

The user chooses each export destination through Android's create-document picker. No sidecars are silently written beside media, and no media container/tags are rewritten. Subtitle import/export uses the existing off-main-thread file-operation worker. Failed exports can leave an incomplete newly created destination document; the UI reports an error rather than claiming success.

## Removal and privacy

Remove a video's sidecar from its transcript sheet, or use **Settings → Downloads → Clear imported subtitle sidecars**. Media, lyrics, chapters and original imported/exported files are kept. Cache changes refresh an open transcript sheet.

This feature makes no new online-service request. A user-selected cloud document provider may still use its own network while opening/saving a document. Transcript search stays local. The system clipboard receives a cue only after an explicit long-press; normal OS clipboard visibility rules then apply.

Recovered media references use their stable local ID as the cache key. Original YouTube associations are not guessed. Moving/reselecting a document under a new URI can give it a different recovered ID and does not automatically transfer sidecars.

## Phone checklist

1. Update over the current signed app. Open a video, gear → Transcript and sidecars, and import a small known UTF-8 SRT. Verify cue counts/times, search, long-press copying and seeking while both playing and paused.
2. Turn networking off and reopen the same video/download and transcript. Cached imported text should remain readable. No caption-provider lookup is required.
3. Test a WebVTT with multiline/overlapping cues and timing gaps. Verify end-exclusive highlighting, following, manual browsing and Follow playback. Let the queue advance with the sheet open: old cues must not seek the new video.
4. Export VTT, SRT and transcript text through Files. Reimport VTT/SRT and compare cue times/text. Confirm the media file and original import were not modified.
5. Export metadata JSON and verify the normalized subtitle data is present. Remove one/all cached sidecars and confirm media/lyrics/chapters/original documents remain.
6. Cancel import/export pickers; try invalid UTF-8, malformed ranges, binary/oversized input and inaccessible/cloud documents. Existing cached subtitles should survive a rejected import.
7. Check portrait/landscape, font scaling, light/dark/black themes, keyboard behavior and document-provider restoration. Layout and physical interactions were not tested on a phone here.
8. Recheck the separate native CC track selector, lyrics, saved chapters, recovered-media links, Shazam microphone flow, navbar gestures and download automation.

## Scope / remaining work

Native on-video playback of imported subtitle tracks, automatic caption retrieval, private timestamp notes, embedded-tag rewriting and association recovery from exported metadata remain separate follow-ups. New labels use English fallback. Implementation is independent Java/XML work; no Flow implementation files were copied.

## Validation

- [Build 49233709850, attempt 2](https://github.com/ZahidIUBAT/zTube/actions/runs/49233709850/attempts/2): signed ARM64 build, certificate pin, APK inventory, runtime audit, comprehensive mobile/shared regression suite and public Release upload all passed.
- **1,375 tests total; 1,374 passed; 1 skipped; zero failures/errors.** Thirty new component tests cover SRT/VTT timestamps, identifiers/settings, notes/styles, text normalization, overlap/gap timing, round-trip exports, bounds/rejected input, cache persistence/isolation/corruption, invalid replacement retention, count/byte budgets and safe clearing.
- Attempt 1 was blocked before test execution by Maven HTTP 429 while downloading Robolectric's native runtime. The failed job was rerun unchanged; attempt 2 completed successfully. No dependency/test checks were weakened to bypass the failure. Obsolete pre-final builds were cancelled before release publication.
- [Live Shazam fixture smoke 49233709696](https://github.com/ZahidIUBAT/zTube/actions/runs/49233709696): passed, with Java/NumPy agreement 1349/1349 and Java/Rust identification of *I Will Survive — Gloria Gaynor*, track 482734446. Not a physical microphone test.
- APK: **48,499,417 bytes**, SHA-256 `bd3de574d0db41aad15f4e2b0c50c9e6b5d84f8787e17fa3937c26bf6ade730b`. GitHub's asset digest matches the successful build identity.
- Signer: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.

Source archive: **1,434 entries; 5,807,622 bytes**, SHA-256 `de29d7d7e4a371f02aa88b595acc5440918c55ac658da4c04bbdf5c144728002`. ZIP CRC/version metadata, bundled/root build-workflow equality and mobile XML parsing verified. Local runtime-surface audit passed for **199 mobile Java / 257 mobile XML files**. Release-verification tooling tests: **9 passed**.

Automated component/regression checks are not proof of physical file-picker, clipboard, seek, accessibility/layout or native CC behavior. No physical-device test was performed in this sandbox.
