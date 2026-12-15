# zTube 1.17.44 (11744)

## Requested changes
- Feed card horizontal margins reduced from 8dp to 6dp on each side, widening thumbnails by 4dp overall. Vertical card separation remains unchanged.
- Thumbnail-to-title gap reduced from 10dp to 8dp; metadata bottom spacing reduced from 10dp to 8dp. Text sizes and avatar touch behavior retained.
- Repeat and quality controls moved from an independently positioned overlay into the same bottom row as time and fullscreen. These controls share a 48dp height and vertical centering, including fullscreen inset/lift handling. Repeat icon padding is symmetric. Speed control also has a centered 48dp height/minimum width.
- Download actions now support collection cards without requiring a single video ID. Playlist cards enumerate continuation pages and queue each distinct playable video, with audio-only or video-up-to-1080p choices. Individual video/player downloads retain the normal quality picker.
- Mixes are dynamically generated, not finite playlists. The UI explicitly offers a snapshot of up to 100 distinct entries, following continuation pages until the cap, exhaustion, repeated token, or a page without new entries. Finite playlists have no 100-item cap.
- Existing completed/active entries are skipped per media kind. Live/upcoming and unavailable formats are counted, not silently reported as downloaded. Page errors report partial queuing and invite retry; re-requesting the collection skips already queued/completed items.

## Validation
Source commit: `e8326bb424d5f181e077f780b213b3f5a19861af`.

[Full build and regression run](https://github.com/ZahidIUBAT/zTube/actions/runs/48984801294): **success**.

- 1,245 mobile/shared tests: **1,244 passed, 1 skipped, zero failures/errors**. New tests cover collection audio/video option selection and the 1080p limit. Existing regression suite passed; authenticated live collection enumeration was not device-tested.
- Signed release APK built; configured signing key and baseline certificate pin matched.
- APK inventory and runtime-surface audit passed (172 mobile Java files / 252 mobile XML files).
- Local mobile XML parse and control-row parent/height checks passed.
- [Shazam smoke test](https://github.com/ZahidIUBAT/zTube/actions/runs/48984801306): success. Java/NumPy agreement 1,349/1,349; Java and independent Rust both matched I Will Survive — Gloria Gaynor, track 482734446.

## Download
[Signed ARM64 APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/48984801294/artifacts/16620994477). Unzip and install `zTube-1.17.44-arm64-v8a.apk`.

APK SHA-256: `fa176c4abd325152631605ce95b14aa64107e76954cb7682ff2b50f15c4612af`

Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`

Source ZIP: `zTube-v1.17.44-Source.zip`, 1,386 entries, 5,517,989 bytes.
SHA-256: `0af7d57784e35254592db39109c8a154113b7230354eec027c21c8d416fe8a32`.

## Device-validation limitations
No physical device or authenticated YouTube-account test was available. Please verify thumbnail spacing and control alignment in portrait/fullscreen, then request a multi-page playlist from its card menu and check Downloads. The collection summary counts queued items, not completed files; Downloads tracks actual completion/failure.

Collection discovery is process-local: already queued jobs are persisted, but if Android kills the app during page/format discovery, request the collection again to enumerate remaining items. Private/deleted/unavailable videos cannot be downloaded. Continuously generated Mixes cannot truthfully be downloaded in their entirety; the explicit 100-entry snapshot is intentional. No claim of durable whole-collection scheduling across process death or live account/device validation is made.
