# zTube 1.17.71 — regular video player cleanup

## Requested changes
- One gear sheet: Quality, Audio track when available, Subtitles, Lyrics, Sleep timer, Repeat mode, Playback queue, Speed. No More submenu.
- Repeat mode and the existing native Playback queue are promoted, not replaced by a local queue manager.
- Removed implementations: private timestamp notes and their backup tools; imported-caption display/preferences; transcript and subtitle sidecars/import; offline-file exports; local queue editor/saved queue tools; device audio effects; phone system picture-in-picture; regular-video Shuffle (including repeat/settings/playlist entry points). Existing stored shuffle mode falls back to Play all.
- Removed only gear-menu rows for Zoom, Play in background, Save to playlist and Download. Their underlying implementations remain. Pinch zoom, background audio/notification, playlist-add dispatch and watch-page/context-menu downloads remain.
- Native captions and lyric display/import/cache/lookup remain. Lyrics document import is now an import-only component with bounded UTF-8 input; no export implementation is retained.
- In-app mini player remains separate from removed system PiP. It retains video while docked and expands on same-card taps.

## Navigation boundary
Home, Search, Downloads, You and the original Music section retain the recovered navigation. The only browse-source change from 1.17.70 removes the obsolete PiP import and launcher-restore call; the remainder is byte-identical. The rejected standalone Music screen/service remain disabled. This is **not** completion of the Music redesign.

## Validation
- Local: six archive cleanup checks, three navigation checks, Java syntax parse, XML/resource-reference inspection, canonical Music-core identity and runtime-surface audit.
- Android CI [49538332826](https://github.com/ZahidIUBAT/zTube/actions/runs/49538332826): signed ARM64 compilation, signer/baseline-pin verification, APK inventory and runtime audit passed on attempt 1. **1,378 total tests: 1,377 passed, one skipped, zero failures/errors.** Tests exclusively covering deleted features were removed with those implementations; retained lyric-cache, caption/player and mini-return regressions still run.
- Music contracts/core-copy plus six cleanup and three navigation checks: [49538332880](https://github.com/ZahidIUBAT/zTube/actions/runs/49538332880) passed. Shazam fixture: [49538332804](https://github.com/ZahidIUBAT/zTube/actions/runs/49538332804) passed.
- No device/UI verification has been performed; do not treat automated checks as proof of phone behaviour.
- Source version 1.17.71 / 11771. Release remains a prerelease, not stable/latest.

## Published identity
- [Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.71/zTube-1.17.71-arm64-v8a.apk), 48,535,501 bytes.
- Source commit: `15cc59b4367a1e84c4f701c512b32bcbc27f532d`.
- APK SHA-256: `1bc95ecb5b21c584ec15e2d52628564e03def2ac291eeb1dde8b6ed5f9c8aa91`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` (configured key and baseline pin match).
- Source ZIP: 5,818,070 bytes, SHA-256 `529ca89e8926b9bf96c599083ac678e634069a2672390b9777cd38b854f5dc46`.
- Stable latest remains 1.17.68. The 1.17.69 standalone Music preview remains withdrawn.
