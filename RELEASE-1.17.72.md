# zTube 1.17.72 — Music player UI only

**Scope:** existing Music feed/nav/data preserved; independently implemented Metrolist-inspired native artwork player presentation over the existing playback session. No standalone Music reactivation, provider replacement or account-sync claim.

See [detailed source/design review and exclusions](MUSIC-PLAYER-UI-REVIEW.md).

- Artwork-first layout, track details, seek/times, previous/play/next, Like, Download, Repeat, Lyrics, Playback queue and Sleep timer.
- Portrait/compact scrolling and wide two-pane presentation; light/dark palette; buffering/error visibility; live/unknown-duration seek guards; sparse metadata handling.
- Existing playback, account/rating, download, queue, lyrics, sleep and notification paths are reused. No second engine/service. The artwork presentation disables the unused video renderer reversibly.
- UI is scoped to explicit existing Music section/group provenance. Ordinary videos do not gain a manual Music toggle; sparse retries of the current track retain presentation. Contexts without explicit provenance are not guessed from titles.
- Home, Search, Downloads, You, Music feed, native mini player and regular video gear cleanup remain unchanged. No Shuffle/PiP/EQ/visualizer/rotating artwork or new content gestures.
- No GPL implementation or assets copied. Metrolist's Compose player cannot be literally dropped into this native View app; this is an independent adaptation, not pixel-identical import.

## Validation

### Latest verification status
- Source `2d9e5eccf1d3c7ae371c6050493cf66d87c96237`; source ZIP SHA-256 `064715317203e2bc6a2a1561b88097c4e0b70a5072084a3589b61ddedaf16216`.
- Android build, signing/certificate verification, APK inventory and removed-runtime audit succeeded in run `49564647892`. Music foundation contracts and live Shazam smoke workflow passed.
- All 25 local archive/contract tests pass; 215 mobile Java files parse without syntax errors.
- Light/dark portrait and wide synthetic native renders reviewed: Play contrast and compact artwork clipping corrected. Latest renders are byte-identical to the reviewed captures. These are not phone screenshots.
- Native-metrics artwork viewport regression passes in the latest executed mobile suite. That attempt executed 1041 tests with two infrastructure failures fetching Robolectric Android 13/14 JARs and one skip; it is **not a full passing suite**. The retry failed before test execution resolving Maven dependencies (including JUnit). Release remains blocked; no 1.17.72 release published.
- Full mobile/shared green run and real-device playback/touch/inset validation remain outstanding. No claim of exact Metrolist parity or exhaustive upstream review.

### Release verification — completed
The final attempt of [Android CI run 49564647892](https://github.com/ZahidIUBAT/zTube/actions/runs/49564647892) passed the complete mobile/shared suite: **1405 tests, 0 failures, 0 errors, 1 skipped**. This supersedes the dependency-download blockers above. Compilation, signing/certificate verification, APK inventory and removed-runtime audit passed. Music foundation and live Shazam workflows also passed on source `2d9e5eccf1d3c7ae371c6050493cf66d87c96237`.

Published **v1.17.72 as a prerelease**; stable latest remains v1.17.68.
- [Download ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.72/zTube-1.17.72-arm64-v8a.apk) — 48,555,265 bytes.
- APK SHA-256: `efec8b63a50b914cb5dd6e4b4bbebd5379f3508e64e827eea19d3705678f5bd8`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` (matches baseline).

Synthetic light/dark portrait and wide renders were reviewed. Real-phone playback, touch, inset/cutout and account/provider behaviour remain unverified; no exact-parity claim. Existing Music feed/navigation and v71 cleanup are retained.
