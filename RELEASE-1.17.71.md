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
- Android compilation, signing and regression suite: pending CI. No device/UI verification has been performed; do not treat static checks as proof of phone behaviour.
- Source version 1.17.71 / 11771. Release remains a prerelease, not stable/latest.
