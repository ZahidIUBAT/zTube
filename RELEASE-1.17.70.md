# zTube 1.17.70 — navigation recovery

Status: **signed navigation recovery released; automated validation passed**.

[Download ARM64 recovery APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.70/zTube-1.17.70-arm64-v8a.apk). This is a recovery build, not the completed Music redesign.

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

Local archive CRC, core-copy identity and runtime audit (234 Java / 272 XML) passed. [Signed build 49440261738, attempt 2](https://github.com/ZahidIUBAT/zTube/actions/runs/49440261738) passed, including compilation, signer/pin/APK/runtime audits and **1,668 tests total: 1,667 passed, one skipped, zero failures/errors**. Attempt 1 compiled/signed but could not download JUnit/Robolectric for the test phase; the unchanged-source retry passed. [Core/copy/navigation CI 49440261571](https://github.com/ZahidIUBAT/zTube/actions/runs/49440261571) and [Shazam fixture 49440261538](https://github.com/ZahidIUBAT/zTube/actions/runs/49440261538) also passed. No phone visual/navigation behavior is claimed certified merely by source equality.

## Next implementation requirement

The Music section must be integrated within the existing browse shell, with its own child-page/player presentation, preserving the unchanged outer navigation. Do not reactivate the standalone Activity as the Music destination. Its insets and provider/bootstrap errors need independently tested corrections before any parts are reused. Distinguish HTTP/bootstrap/configuration/account/parser failures rather than blaming the user's connection with one generic message. Full live provider/account/device verification and Metrolist-style presentation remain unfinished.

## Build identity

- Source commit: `82d842d2ddc726ecdecef82852c21769c5bd1a24`.
- Version/code: `1.17.70` / `11770`.
- APK: 48,647,805 bytes; SHA-256 `c3a44eb92eec0a4951b51fdde32ab5f9bea5f13325a939943006216ff9308e21`.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.
- Source ZIP: 5,919,050 bytes; SHA-256 `6baf74c12991eeb2b1f554364a2d20a2ea321a673c9de4369985acf15641cf18`.
- Published as a prerelease. No claim of native Music visual/provider/device certification is made.
