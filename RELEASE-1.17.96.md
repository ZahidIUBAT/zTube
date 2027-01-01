# zTube v1.17.96

## Download

- [Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.96/zTube-1.17.96-arm64-v8a.apk)
- [GitHub release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.96)
- [APK checksum](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.96/zTube-1.17.96-arm64-v8a.apk.sha256)

Install the APK to update. Release certificate matches the existing baseline; version 1.17.96 / 11796. ARM64 only.

## Changes since the previous public release, v1.17.93

Includes the held v1.17.94 playback/artwork corrections and v1.17.95 Music continuation, plus this round's lyric race fixes:

- Playback transition/background corrections, artwork replacement ownership, palette-safe alpha and endpoint retirement from v1.17.94. Physical-phone trail elimination is not established.
- Explicit enhanced-LRC word highlighting; long-press selection and bounded text-only lyric sharing through the system chooser.
- Local lyric text editing with validation and optimistic-save protection; existing timing and per-song adjustment retained.
- Ten-second queue-removal undo through the existing playlist owner, with expiry and intervening-mutation checks.
- Late queue/lyric metadata reconciliation; native keyboard/accessibility seek forwarding with stale-control and live/unknown-duration guards.
- **New in this round:** stale offset controls cannot overwrite a new import; stale delete confirmations cannot remove newly replaced or adjusted lyrics. Both use the same cache-version comparison as the editor.
- **New in this round:** lyric tap/long-press actions reject a changed cache revision before seeking or starting selection. A second action can target the refreshed document instead.

No new playback owner, provider, persistent alarm, forced garbage collection or blanket cache-clearing behavior was added.

## Release verification

- Published from source commit `36bc6f41dfff67ae434fe793881c696890072c3b` on the existing working branch; PR1 remains open/unmerged.
- [Successful signed build and regression run](https://github.com/ZahidIUBAT/zTube/actions/runs/53182627666): **1,785 Android/shared tests, zero failures/errors, one skipped**. Signing identity, APK inventory and workflow contract checks passed.
- 77 local Python checks passed, including two new source guards for stale lyric actions. Runtime-surface audit passed (238 mobile Java / 268 XML). Canonical Music core remains byte-identical.
- ZIP CRC, relative-path safety, private-recording exclusion and release-marker checks passed. Previous v1.17.93, v1.17.94 and v1.17.95 archives retain their recorded hashes.
- Source archive: `zTube-v1.17.96-Source.zip`.
- Source SHA-256: `83358cc55a625d91601195af49167b8184a799b242937414ff5a7f3693b2b4da`.
- APK SHA-256: `9507406115983f7e7ab32dc7f71439cdb52aa5134679d8a4d3183b0d908f840b`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`.
- Artifacts: APK `18419475357`; UI regression results `18418652375`; synthetic renders `18419480587`; build log `18418861829`.
- GitHub release verified public, non-draft, non-prerelease and latest, with APK and checksum assets uploaded. Release hold removed for this version with the user's explicit release authorization. Published APKs were not replaced.

## Limits and follow-up testing

This release is authorized without claiming completed phone acceptance. Tests and synthetic renders do not establish full Metrolist parity, physical compositor behavior, lower CPU/RAM usage or universal lyric/provider coverage.

Still open: physical-device rapid Music/video opening and closing (tested separately), gesture reversal/Back, artwork under failures and slow networks, audio focus/background/headsets, timer expiry/fade, real downloads/offline URI grants/process restoration, signed-in actions, TalkBack/keyboard and wider font/locale/inset matrices. Translation/romanization, image lyric sharing, sophisticated timing editing and full word-animation parity are not implemented. Current timer range remains 1–120 minutes without persistent alarm scheduling.

Detailed inherited evidence: [v1.17.94 audit](AUDIT-1.17.94.md), [v1.17.95 audit](AUDIT-1.17.95.md). Their held status describes those historical candidates, not this published release.
