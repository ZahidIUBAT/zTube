# zTube 1.17.43 (11743)

## Changes
- Player and notification Like actions share a confirmed-rating callback. Audio downloading no longer depends on looking up or modifying the custom favorites playlist.
- Failed ratings do not trigger downloads; a pending later rating for the same video suppresses the older completion's side effects. Unlike does not start a download. Existing downloads are not deleted by Unlike.
- Song eligibility includes music-group/section origin, the configured songs playlist, Liked Music, and explicit Music/MUSIC_VIDEO_TYPE metadata. Live, upcoming and local items are excluded. This remains metadata-based classification: arbitrary music opened without any of those signals cannot reliably be distinguished from ordinary videos.
- Concurrent audio lookups are deduplicated per video rather than cancelling another song's lookup. Existing active/completed audio entries are checked before and after lookup. Lookup timeout/errors/unavailable formats show feedback. Android service-start restrictions leave a visible failed entry with Retry guidance rather than crashing.
- Tapping the progress track seeks absolutely; relative dragging, cancel gestures and keyboard seeking are retained. The hidden portrait progress line has a narrow seek touch band; hidden fullscreen controls do not acquire that band.
- Squircle-style bounded rounded corners applied to watch actions, search/settings fields, central playback and mini-player controls, comments and chapters. Existing shared Material shape settings retained. Avatars and semantic radio/switch/progress shapes intentionally retained.
- Working Shazam implementation, navbar sensitivity/direction and Search behavior retained.

## Validation
Source commit: `d05d0be6dd18443d037c628ad1e4f7eb815bb95b`.

- [Full signed build and mobile/shared regression run](https://github.com/ZahidIUBAT/zTube/actions/runs/48982163221): success.
- **1,243 tests total: 1,242 passed, 1 skipped, zero failures/errors.** Added coverage for rating completion/error/queued undo, song eligibility, tap/clamp/cancel/hidden-line seeking, and rounded control resources.
- Runtime-surface audit: 171 mobile Java / 252 mobile XML files passed.
- Local XML parsing and duplicate style-item check: 253 mobile XML files passed.
- Release-verification Python suite: 9 tests passed.
- APK identity, configured signing-key match, baseline certificate pin and content inventory passed. ARM64 native playback libraries retained.
- [Independent and live Shazam smoke run](https://github.com/ZahidIUBAT/zTube/actions/runs/48982163180): success. Direct-PCM Java/NumPy agreement 1,349/1,349; Java and independent Rust fingerprints both matched Shazam track 482734446, I Will Survive — Gloria Gaynor.
- Earlier attempt hit Maven HTTP 429 before testing; rerun then exposed one obsolete no-tap expectation. Updated it to verify both competing-swipe rejection and intentional tap seeking, then reran the full pipeline successfully.

## APK
[Download signed ARM64 APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/48982163221/artifacts/16619982247) (unzip to install `zTube-1.17.43-arm64-v8a.apk`).

APK SHA-256: `f04b4ecf35e7b115b5f7fecb349b27e3af2b67fb4c2b7c96deb13e7530ffa450`

Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`

Source ZIP: `zTube-v1.17.43-Source.zip`, 1,384 entries, 5,514,572 bytes.
SHA-256: `7b40d37af961a3043d305917fe566b4ab75c31fca22a689410924abc672120e6`.

## Limits / device checks
No physical phone was available for this release. Automated tests do not prove authenticated YouTube Like writes/downloads on the user's account, Android/OEM background-service behavior, or visual appearance on every theme/device. Validate one eligible song from the player and one from the notification with the app backgrounded, then check Downloads for one audio entry each. Also check a tap on the portrait red progress line. No claim of a new on-device microphone test; recognition was user-confirmed on 1.17.42 and the unchanged fingerprint implementation passed this release's live fixture check.

Audit is not a penetration test. Existing app-wide cleartext compatibility and backup behavior were reviewed but not broadly changed; account-secret exclusions remain in the backup rules. No Google recognition fallback or repeated confirmation dialog was reintroduced.
