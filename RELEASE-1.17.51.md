# zTube 1.17.51 — offline chapters and saved-media recovery

## Download

- [Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.51/zTube-1.17.51-arm64-v8a.apk)
- [SHA-256 file](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.51/zTube-1.17.51-arm64-v8a.apk.sha256)
- [Public release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.51)

Version 1.17.51 / 11751. Implementation/source commit: `b29657efc7135a50ae0aac09581a1b113f0a502e`.

## New: recover user-selected saved media

Open **Settings → Downloads → Recover saved media**. Android's document picker selects up to **20 audio/video files per operation**. The app inspects readable media metadata off the main thread, then shows a selectable preview before anything is registered.

Confirmation adds **read-only document links** to Downloads, not copies or new downloads. The linked entries retain title/artist, media kind, duration and available size/resolution. There is a limit of **100 recovered links**. Unsupported files, duplicates, inaccessible documents and providers that cannot grant persistent read access are skipped. Standard Android media-document aliases are deduplicated against MediaStore URIs; arbitrary provider aliases are not guaranteed to identify the same underlying file.

- No whole-storage traversal or broad storage/media read permission was added.
- No file is rewritten, moved or deleted by recovery.
- The user explicitly grants persistent **read** access only when adding a link. Preview/cancellation does not intentionally take a persistent grant.
- Recovered entries show **Linked media file**. Their menu uses **Remove link (keep original file)**; removal does not call the original-file deletion path. Newly acquired persistent read permission is released when its owning link is removed and no remaining entry needs that exact URI. Previously existing grants are not assumed to belong to recovery.
- The normal download replacement-cleanup path skips recovered entries, preserving external originals.
- A stable local ID is derived from the document URI. The app does **not** guess original YouTube video IDs from titles/filenames. Recovered local IDs are kept out of automatic YouTube suggestions/history and Like/dislike writes. Existing YouTube-backed downloads keep their previous behavior.
- Exported metadata for recovered IDs marks the source as a recovered document and omits a fabricated YouTube watch URL.

This is a **user-selected recovery/import tool**, not an automatic MediaStore index rebuild. It can bring accessible saved files back into the app after a lost registry, but it does not reconstruct original playlist/channel membership, automation attribution, YouTube identity, cached lyrics or chapters from a filename. Those relationships are not guessed. Original download filenames generally do not contain a reliable source ID.

### Access and provider limits

Use locally available files for offline playback. A cloud document provider may fetch data during inspection/playback; choosing its files does not make a local copy. Renaming/moving/deleting files or revoking document access can break a link. Remove the broken link and select the accessible file again. Android/OEM permission quotas and provider behavior can cause files to be skipped.

Media inspection requires a positive, bounded duration and audio/video metadata supported by Android's metadata reader. Inspectability is not proof that every codec will play on every phone. Container/codec, cloud-provider and permission behavior remain explicit device-testing targets.

## New: saved chapter metadata

Non-empty chapter lists received by the existing player are automatically cached by video ID. The metadata-only cache is bounded to **100 videos / 2 MiB**, with at most **200 chapters per video**. Entries contain bounded titles and chapter starts, not artwork, accounts or signed stream URLs. Entries are sorted/deduplicated and invalid starts are rejected.

- Playing an existing local download can restore saved chapters into the existing player chapter controls/time-bar marks.
- Player/Downloads **Export offline files → Metadata JSON** uses saved chapters when no current chapter list is supplied.
- Empty view resets do not erase saved metadata. **Settings → Downloads → Clear saved chapter metadata** explicitly clears the cache without removing lyrics/media; currently displayed chapter controls may remain until reload.
- Chapter writes run on a serialized background executor; reads are bounded and corrupt/missing entries return an empty list.

Chapters must have been received while the video was opened previously. Downloading a file alone does not fetch chapter metadata. Newly recovered documents have independent local IDs, so source-video chapter associations are not silently transferred. Cached chapters can become stale if an upstream video changes; clear/reopen online to obtain fresh data. Oldest-used cache entries can be evicted.

## Device test checklist

1. Update over the existing signed app. With a local copy downloaded, open its original video online and verify chapters arrive. Open the Downloads copy with networking off: verify chapter marks/list and tap-to-seek.
2. Export that item's metadata JSON from Downloads: verify cached chapter titles/start times are present. Clear saved chapter metadata and verify media and lyrics remain.
3. Recover a small local MP4/M4A using Settings. Check preview title/duration/type, deselect a file, confirm, then play the linked entry from Downloads offline.
4. Cancel the picker and preview: no new link or permanent recovery grant should be acquired. Select the same file again, including a standard Android media-document alias: check duplicate handling.
5. Remove a recovered link and inspect its original in Files: it must still exist and be unchanged. Recover it again, restart/reboot, and test durable read permission. Existing app-owned downloads should retain their established Delete behavior.
6. Test revoked grants, moved/deleted files, inaccessible/unsupported containers, cloud providers, multiple selection and permission-quota failures. Counts should report skipped work rather than pretending all files were recovered.
7. Verify a recovered entry does not get a guessed YouTube identity or remote Like/history/suggestions request, and exported JSON does not invent a watch URL. Recovery does not restore original automation or playlist membership.
8. Test portrait/landscape, document-provider cancellation/restoration, backgrounding and returning from the picker. An explicitly confirmed operation may continue off-thread after leaving its Activity.
9. Recheck existing player behavior, Shazam microphone recognition, lyric import/seek/export, navbar-only gestures, themes, Likes downloads, playlist following and channel automation.

## Scope / remaining work

Embedded media tag rewriting, subtitle sidecars, automatic broad library scans and association recovery from exported JSON are **not included**. Lyrics/provider functionality from 1.17.50 is unchanged; its live LRCLIB limitation still applies. New labels currently use English fallback. Implementation is independent Java/XML work; no Flow implementation files were copied.

## Validation and publication

- [Build 49221649854](https://github.com/ZahidIUBAT/zTube/actions/runs/49221649854): successful signed ARM64 compilation, certificate verification, APK inventory, runtime audit, regression suite and public Release upload.
- **1,345 tests total; 1,344 passed; 1 skipped; zero failures/errors.** Twenty-four new component tests cover local document identity, rejected URI schemes, reference/ownership serialization, invalid recovered states, duplicate/media-alias handling, removal-path behavior, budget separation, bounded metadata, local identity classification and chapter normalization/persistence/isolation/eviction/clearing.
- [Live Shazam fixture smoke 49221649869](https://github.com/ZahidIUBAT/zTube/actions/runs/49221649869): passed; Java/NumPy agreement 1349/1349, Java/Rust identified *I Will Survive — Gloria Gaynor*, track 482734446. Not a device-microphone test.
- APK: **48,475,261 bytes**, SHA-256 `325c49f5787ac6eb1551de21090f6ad06341cd1ddf35b9bc82fe4256472bae26`. GitHub asset digest matches the successful build's APK identity.
- Signer: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured signing key and baseline pin both match.
- Source archive: **1,428 entries**, CRC/version/bundled-workflow equality and mobile XML parsing verified. Release-verification tooling tests: **9 passed**.
- The obsolete pre-final build was cancelled before publication. The final source includes recovered-local identity guards and media-alias deduplication.

Source ZIP: **5,796,766 bytes**, SHA-256 `62fe421b3237b79d538d25b2a89635c9bb81a3cb9cd78f5d2d524bff5521fa02`. Local runtime-surface audit: **196 mobile Java / 256 mobile XML files**, passed. XML parsing passed. Source ZIP CRC/version and bundled/root workflow equality are checked before final publication notes.

Automated component/regression tests are not proof of actual Android document-provider grants, native media parsing, original-file retention on a phone, codec playback or visual behavior. No physical-device test was performed in this sandbox.
