# zTube 1.17.45 (11745)

## Changes
- Replaced the mobile launcher icon with the user's supplied black rounded body/red play artwork. Removed the white studio surround from the foreground; preserved the artwork, resized for mdpi through xxxhdpi, and provided adaptive and legacy icons for both app-icon variants. Adaptive background is white; Android themed icons use a monochrome rounded-body/play-cutout equivalent.
- Build workflow now publishes the signed APK and its SHA-256 checksum to a public GitHub Release after signing verification, APK inventory/runtime audits, and mobile/shared tests pass. A draft is used until both assets upload; reruns do not silently replace a different published APK. Only the build job receives contents-write permission.
- No playback/download/navigation behavior changed.

## Published release
- [Release page](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.45)
- [Direct APK download](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.45/zTube-1.17.45-arm64-v8a.apk)
- [SHA-256 checksum](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.45/zTube-1.17.45-arm64-v8a.apk.sha256)

Source commit: `e648fef863022b6a099a8ea3b506259506470c51`.
[Build, validation and automatic release publication](https://github.com/ZahidIUBAT/zTube/actions/runs/49115130125): success.

## Validation
- 1,245 mobile/shared tests: **1,244 passed, 1 skipped, 0 failures/errors**.
- Signed APK identity/configured key/baseline pin checks passed. GitHub release asset digest agrees with the CI-verified APK SHA-256.
- APK inventory and runtime-surface audit passed (172 mobile Java / 252 mobile XML files).
- Local icon-density dimensions, transparent foreground bounds, mobile XML parsing, workflow parsing/publish ordering, and release shell syntax checks passed. Release-verification Python suite: 9 passed.
- Live Shazam smoke: success; Java/NumPy 1,349/1,349 and independent Java/Rust Shazam match, I Will Survive — Gloria Gaynor.
- Public release confirmed non-draft; APK and checksum assets confirmed uploaded through GitHub API. APK is 48,358,425 bytes. This sandbox blocks the release-assets CDN redirect, so a separate local download round-trip was not possible; GitHub's asset digest was independently compared to the CI identity result instead.
- Launcher appearance inspected in a generated legacy preview, not on a physical phone. OEM adaptive masks and themed colors remain device-dependent; some launchers may cache an older icon after updating.

APK SHA-256: `08d66491b3e924ba594db21e901e6f586d8ba219f91c44153c8680d8355839f2`

Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`

Source ZIP: `zTube-v1.17.45-Source.zip`, 1,391 entries, 5,726,220 bytes.
SHA-256: `a6f23a048adc77733f1640e8c4c4d1fde17a815144a6087095a1fb2bbe840d43`.
