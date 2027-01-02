# zTube v1.17.97

## Download

- [Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.97/zTube-1.17.97-arm64-v8a.apk)
- [Release page](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.97)
- [APK SHA-256 file](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.97/zTube-1.17.97-arm64-v8a.apk.sha256)

Version 1.17.97 / 11797, signed with the existing baseline certificate. ARM64 only. Published as the latest stable release; v1.17.96 remains unchanged.

## New Music capabilities

### Bulk queue editing

- Open the Music queue and tap **Select songs**, or hold an upcoming song.
- Select individual songs using native song-labelled checkboxes; **Select all** selects the upcoming range.
- **Remove (n)** performs one owner-validated queue change. **Cancel** exits without changing playback.
- Current playback and history stay untouched. A **10-second Undo queue change** restores the original upcoming objects when no intervening queue/current-owner change has invalidated it.
- Same-ID replacements, autoplay and other structural queue changes invalidate old selection rather than removing unrelated items. Metadata-only updates retain the selection.
- Selection controls adapt to constrained widths and large text. Selection rows use full-width native checkboxes so song metadata does not compete with a generic selection label.

### Shuffle upcoming

- **Shuffle upcoming** reorders only the existing upcoming queue and offers the same safe undo.
- It does not restart the current song, modify history, enable a persistent shuffle mode or shuffle a remote provider's future recommendations.
- Clearing the upcoming queue does not override recommendation continuation; the existing playback mode still governs what happens when it ends.

### Share lyric images

- Long-press lyrics to select an excerpt, then open the lyrics options and choose **Share selection as image**. Existing text sharing remains available from the selection toolbar.
- Creates a local PNG containing selected lyrics, song title and artist. No artwork fetch, external rendering service or automatic network request is involved.
- Up to six physical lines / 2,000 UTF-16 characters; image size is capped at 720 × 2,560. Unicode and RTL rendering have native regression coverage.
- Uses a private cache subdirectory and an unexported, narrowly scoped FileProvider with temporary read permission. No write grant, original import URI or lyric-cache file is shared.
- Track/document/cache/selection changes while rendering invalidate the result and delete the stale image instead of opening a chooser for another song.
- Cards are temporary cache files, not permanent gallery saves. Later generation prunes old/excess cards; Android may evict the cache.

All v1.17.96 playback/artwork, explicit word timing, lyric editing/sharing, queue undo and stale lyric-action protections remain included.

## Verified release identity

- App-source commit: `d328e0de230870b9ed6f68fda915cf1db190be14`.
- Source archive: `zTube-v1.17.97-Source.zip`.
- Source SHA-256: `991b09b0c6260d2894c921d1733a869d9f52879136dab0db1bba5b268ef52591`.
- APK SHA-256: `8f5d39c8be37e8d3553c703a236f9a3c4308151ae5d06ddf74046242440fb9c6`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`.
- [Final signed release pipeline](https://github.com/ZahidIUBAT/zTube/actions/runs/53338816917): **1,809 Android/shared tests, zero failures/errors, one skipped**. Signing/pin checks, APK inventory and workflow contracts passed.
- **80 Python checks** passed locally. Runtime-surface audit passed (240 mobile Java / 269 XML). Canonical Music core is byte-identical; ZIP CRC/path/private-recording checks passed. Prior v1.17.93–v1.17.96 archives retain their recorded hashes.
- Final build artifacts: APK `18481229161`, UI regression results `18481174511`, synthetic visual review `18482471475`, build log `18482810720`.
- [Pre-publication final visual review](https://github.com/ZahidIUBAT/zTube/actions/runs/53338650113): 54 SHA-256-verified native synthetic PNGs. Inspected actual lyric image, bulk selection, cleared queue/undo, constrained landscape and large-font layouts. Final release preparation removed only RELEASE_HOLD from that code/test archive, followed by the complete signed release run above.
- GitHub release confirmed public, non-draft, non-prerelease and latest, with APK and checksum assets uploaded. PR1 remains open/unmerged.

## Remaining implementation and device limits

This is a substantive implementation round, **not complete Metrolist feature/pixel/physics parity**. Translation/romanization, broader lyric providers, sophisticated timing editing, continuously animated word fill, persistent shuffle semantics, full overflow-menu parity, rotating artwork, visualizer, EQ and system PiP remain open.

No physical phone was connected. Native tests and synthetic renders do not establish full gesture feel, compositor trail elimination, lower CPU/RAM use, complete TalkBack quality, background/audio-focus/headset behavior, timer expiry/fade, real downloads, signed-in actions or process/offline-grant restoration. These remain device acceptance items, not implicitly passed checks.

[Detailed implementation audit and intermediate failures/corrections](AUDIT-1.17.97.md) · [Current work status](MUSIC-WORK-STATUS.md)
