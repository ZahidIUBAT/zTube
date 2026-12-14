# zTube 1.17.50 — lyrics and offline file tools

## Download

- [Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.50/zTube-1.17.50-arm64-v8a.apk)
- [SHA-256 file](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.50/zTube-1.17.50-arm64-v8a.apk.sha256)
- [Public release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.50)

Version 1.17.50 / 11750. Source implementation commit: `a48111cb32788349ee7de67d39c802270f6e7482`.

## What's new

### Lyrics in the existing player

Open the player's **gear menu → Lyrics**. This is an in-player bottom sheet, not another playback engine or media session. Cached timed lyrics highlight as the existing player progresses, auto-follow until the user scrolls, and support tap-to-seek without intentionally changing play/pause. Plain text remains readable but cannot seek. A sheet opened for one video cannot seek a different video after the queue advances.

Use **−0.5s / +0.5s** to adjust timed lyrics, bounded to ±60 seconds. The adjustment is saved with that video's cache entry. Closing/reopening the sheet resumes auto-follow after manual browsing.

### Import and optional online lookup

- **Import lyrics** copies a user-selected UTF-8 `.lrc` or text file using Android's document picker. No persistent URI grant is taken. The original file is untouched.
- The parser supports minute/second and hour timestamps, fractional seconds, repeated timestamps, LRC metadata, positive/negative global offsets and same-time translated lines. Input is bounded to 128K characters, 2,000 rows/timestamps and a 512 KiB import stream. Binary control characters, malformed UTF-8 and oversized imports are rejected.
- **Find lyrics** opens editable track/artist fields with an inline external-service disclosure. Only pressing **Search LRCLIB** contacts LRCLIB; simply opening Lyrics does not make a lookup request.
- The request sends track and artist fields over HTTPS, not audio, Shazam fingerprints, video ID or account credentials. As with any HTTPS service, the provider receives transport information such as the requesting IP address. The new client has no account cookie jar or redirect following.
- Choose a recording yourself from up to 12 usable results, labelled by artist, duration and timed/plain form. A selected result is cached for the current video; no automatic fuzzy-match choice is made. Wrong recordings, edits and different video intros can still have mismatched timing.
- Closing the lyrics/search sheet cancels the lookup; stale search callbacks are ignored. Network/response parsing is bounded and off the main thread.

**LRCLIB runtime availability was not live-tested in this sandbox.** Automated tests cover request construction and response parsing, not provider uptime, catalogue accuracy or phone connectivity. Import works independently of an online provider.

### Bounded offline cache and file exports

Lyrics are stored separately from downloaded media, using atomic per-video files. The cache is limited to **50 entries / 8 MiB** with oldest-used eviction, including imported lyrics. Export important lyrics to keep a durable personal copy. Remove one video's cache from Lyrics, or use **Settings → Downloads → Clear cached lyrics**. Clearing/removing lyrics does not remove media or original imported/exported files.

The player gear menu and Downloads item menu now offer **Export offline files**:

1. **Metadata JSON sidecar:** schema/version, video ID, title, artist, duration, public watch URL, currently available chapters, and cached lyrics/provenance/adjustment when present. No signed stream URLs, cookies, local file paths or account data are added. Chapter count/title lengths and intent payload fields are bounded.
2. **Lyrics LRC/text sidecar:** available when lyrics are cached. Timed exports bake in both parsed LRC timing and the saved manual adjustment; plain lyrics export as text.
3. **Cached cover JPEG:** available only when a download already has a bounded cached thumbnail. Exporting does not fetch a new cover from the network.

Android's create-document picker lets the user choose each destination. No sidecars are silently written beside every download, and the existing media file is never rewritten by these tools. The Downloads menu also offers Import lyrics directly for that video's ID.

## Scope and limits

- This batch delivers lyrics plus portable offline metadata/file tools. It does **not** add embedded audio/video tag rewriting, subtitle sidecars, an unregistered-media recovery scan or automatic chapter-metadata persistence. These remain follow-up work rather than being claimed complete.
- Chapters in an export are the bounded list currently available to the player. A Downloads-menu export has no additional chapter list. If the player has no duration/chapters, export records the available data, not guessed values.
- Cached lyrics are attached to a video ID, not shared across every recording of a song. Replacing lyrics resets the manual adjustment. Importing/reselecting intentionally replaces that video's previous entry.
- New labels currently use English fallback. Full-screen layout, document providers, process restoration, provider access and physical tap-to-seek behavior need real-device testing.
- External document pickers follow the existing player background policy; the lyrics sheet itself does not replace the player.
- A cancelled picker changes nothing. An I/O failure may leave an incomplete newly created destination document; the UI reports an error instead of claiming success. Import/export does not retain permanent access to that destination.
- Shazam, channel rules, playlist following and the player engine were not intentionally changed. No Flow implementation files were copied; this is independent Java/XML work.

## Phone test checklist

1. Update over the existing signed app. Play a video, open gear → Lyrics, and confirm opening the sheet alone does not start a provider search or interrupt playback.
2. Import a small UTF-8 LRC with known times. Verify highlighting, backward/forward seek, tapping lines while paused, ±0.5s adjustment, and reopening the cache with the network off.
3. Scroll lyrics manually: auto-follow should stop until the sheet is reopened. Let the queue advance while the sheet is open: old lyrics must not seek the new video.
4. Import plain text and verify no timed seeking is offered in practice. Try malformed UTF-8, a binary file, a cancelled picker and an oversized file: expect a safe error/no replacement.
5. Search LRCLIB with clean track and artist fields. Verify candidate durations/versions and manually choose a recording. Test no results, offline/timeout behavior and closing the sheet during lookup. This is an explicit outstanding live-provider check.
6. Export metadata JSON and lyrics to Files. Reimport the exported LRC and verify adjusted timing. If a downloaded item has a cached cover, export it and inspect the image. Confirm the original media bytes were not modified by export.
7. Clear one/all cached lyrics and confirm downloaded media and original files remain. The cache may evict old entries at its documented limits.
8. Exercise portrait/landscape, light/dark/black themes, font scaling, rotation and document-provider cancellation/restoration. Recheck Shazam's microphone flow, player controls, navbar gestures, Likes downloads, channel automation and playlist following.

## Validation

- [Build 49217070310](https://github.com/ZahidIUBAT/zTube/actions/runs/49217070310): signed ARM64 build, signer verification, APK inventory, runtime audit, regression suite and public Release upload all successful.
- **1,321 tests total; 1,320 passed; 1 skipped; zero failures/errors.** Thirty-one new tests cover LRC timing/offsets/translation/metadata/bounds, plain text, cache persistence/eviction/deletion, traversal and malformed-input rejection, adjusted export round trips, bounded metadata, explicit lookup fields and result parsing. These are automated component/regression checks, not a real-device interaction test.
- [Live Shazam fixture smoke 49217070326](https://github.com/ZahidIUBAT/zTube/actions/runs/49217070326): Java/NumPy agreement 1349/1349; Java/Rust both identified *I Will Survive — Gloria Gaynor*, track 482734446. This is not a physical microphone test or an LRCLIB test.
- APK: **48,466,317 bytes**, SHA-256 `d3c7d1b7c258e0b73efff8f05b546165a016b4427425f0e06b7970e28698a5cf`. GitHub asset digest matches build identity.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin both match.
- An intermediate CI compile caught a cache-variable name collision; it was corrected before publication. An obsolete pre-final build was cancelled. Only the final successful source above is the release candidate.

Source ZIP: 1,422 entries; 5,784,029 bytes; SHA-256 `f949fa70ca4d0039827093f0f08c3acd7e1aee9fb5805a4c798d5a0f36aae7e7`. ZIP CRC/version metadata and bundled/root workflow equality verified. Local runtime-surface audit passed for 193 mobile Java files / 255 mobile XML files; XML parsing passed. Release-verification tooling tests: 9 passed.

A successful build is not proof of provider availability, real document-provider behavior, physical device timing, microphone operation or visual correctness.
