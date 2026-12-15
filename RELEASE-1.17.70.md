# zTube 1.17.70 — navigation recovery

Status: **recovery implementation complete; signed build validation pending**.

The 1.17.69 standalone Music preview did not meet the user's requirement. Its separate navigation took over the app shell and its unvalidated live provider path failed on the user's phone. Phone screenshots also show status-bar overlap. Passing compilation and synthetic tests did not establish a usable Music product.

## Corrected boundary

- Keep the existing Home, Search, Downloads and You pages and navbar behavior unchanged.
- Keep the ordinary video player simple, without the manual Music overlay/toggle introduced in 1.17.68.
- Confine the future Metrolist-style experience to the existing Music section. It must not replace the app's navigation or redesign unrelated pages.
- No further confirmation is required to implement this boundary.

## Recovery changes

- Restore `MobileBrowseActivity.java` **byte-for-byte to the pre-preview 1.17.68 browse shell**. Both standalone-Music routing overrides are removed, including the startup-selection override. This restores the prior Music section routing as well as the surrounding app shell.
- Disable the standalone `MusicHomeActivity` and `MusicPlaybackService` in the manifest. Their unfinished source is retained for repair, but no Music tap should enter that failed replacement or start its audio service.
- Keep the ordinary video's obsolete Music overlay/widget removed. Existing captions, Like/download, queue, timer and other previously requested video tools are not removed.
- The original Music feed is temporarily restored. This does **not** complete the desired native YouTube Music section or certify music-only catalog/account sync.

## Regression checks

Three new archive-level checks pin the exact restored browse-shell SHA-256 (`4ad1c8888073fa98c0bc80df6c6a774c32b3f743130163b9624a70b3d6251980`), require both standalone Music components to be disabled/non-exported, and reject manual Music overlay/standalone routing references in the ordinary video player. These checks run in CI alongside the existing core contracts and canonical-Android-copy guard.

Local archive CRC, core-copy identity and runtime audit (234 Java / 272 XML) passed. Full signed Android compilation, certificate/APK audit and mobile/shared regression outcome will be recorded after CI completes. No phone visual/navigation behavior is claimed certified merely by source equality.

## Next implementation requirement

The Music section must be integrated within the existing browse shell, with its own child-page/player presentation, preserving the unchanged outer navigation. Do not reactivate the standalone Activity as the Music destination. Its insets and provider/bootstrap errors need independently tested corrections before any parts are reused. Distinguish HTTP/bootstrap/configuration/account/parser failures rather than blaming the user's connection with one generic message. Full live provider/account/device verification and Metrolist-style presentation remain unfinished.
