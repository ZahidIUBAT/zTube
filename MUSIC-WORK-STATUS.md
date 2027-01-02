# Music player — current status

## Published: v1.17.97 (current)

- [Latest signed ARM64 APK/release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.97), version 1.17.97 / 11797; source commit `d328e0de230870b9ed6f68fda915cf1db190be14`.
- Adds bulk queue selection/removal, undoable one-shot upcoming shuffle and local lyric-image sharing. Preserves the existing playback owner, current/history and prior fixes. Large-text selection uses full-width native metadata checkboxes; recycled text binding is idempotent to avoid hidden-control relayout loops.
- [Final signed release run](https://github.com/ZahidIUBAT/zTube/actions/runs/53338816917): 1,809 Android/shared tests, zero failures/errors, one skipped. 80 local Python checks, runtime-surface audit, canonical-core parity, signing and APK inventory passed.
- Actual lyric-card, selected/cleared queue and short/large-font synthetic renders inspected. This is not physical-phone or full Metrolist-parity acceptance.
- [Release notes and hashes](RELEASE-1.17.97.md) · [Detailed audit](AUDIT-1.17.97.md). PR1 remains open/unmerged.

## Published: v1.17.96 (previous)

- [Latest release and signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.96), version 1.17.96 / 11796; app-source commit `36bc6f41dfff67ae434fe793881c696890072c3b`.
- Includes the previously held v1.17.94/v1.17.95 changes and this round's stale lyric offset/delete/seek/selection protections. Published with explicit user authorization; physical-device acceptance remains open, not silently treated as passed.
- [Successful signed build](https://github.com/ZahidIUBAT/zTube/actions/runs/53182627666): 1,785 Android/shared tests, zero failures/errors, one skipped; 77 local Python checks and runtime/canonical-copy checks passed.
- [Release notes, hashes, artifacts and remaining limits](RELEASE-1.17.96.md). PR1 remains open/unmerged. Earlier sections below are historical candidate evidence.

## Previous public baseline: v1.17.93

- Previous stable release: https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.93
- App source: `zTube-v1.17.93-Source.zip`, version 1.17.93 / 11793, release source commit `240a133a8382ae8c6e93401b23cc7b91bd488e41`.
- Final Android pipeline `53168441426`: 1709 mobile/shared tests, zero failures/errors, one skipped. Signing, APK inventory and runtime audit passed.
- Corrected Music origin loss during queue rendering and provider-generated next-track continuation; explicit regular-video selections and mixed queues keep their own presentation.
- Corrected stale opening/folding/handoff callback ownership, paused mini-host entry animations, interrupted vertical transforms, scaled expansion bounds, Back during opening, predictive-back reset and retained-player task routing.
- Restored the personal-build manual updater row: **Settings → Support tools → Check zTube updates**. It checks zTube stable releases and opens the official APK in the browser. It is not a silent or embedded installer. F-Droid builds keep self-update entry points disabled.
- Existing feed/navigation, playback owner, shared session texture, background playback, media quality, global caches and buffer policy are preserved.
- Release identity and validation: [RELEASE-1.17.93.md](RELEASE-1.17.93.md). Source traces and aggregate diagnostics: [INVESTIGATION-1.17.93.md](INVESTIGATION-1.17.93.md).

## Held candidate: v1.17.94

- Addresses recorded mid-motion trails with an explicit alpha-capable window/background contract, scoped full-window morph damage, palette-safe alpha, Music artwork replacement/rebuild ownership, and outgoing/host endpoint retirement.
- Final tested source: `f78942b2eaf7eb41663f0f40ff60de86193c48a0`; [successful build and signed APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/53176913368).
- 1,735 Android/shared tests: zero failures/errors, one skipped. 70 Python checks, signing/content inventory, runtime-surface and canonical-core checks passed.
- Still held: reporting-phone compositor acceptance is not established. Earlier held 1.17.94 artifacts share the version; use this final run, not an older artifact.
- Scope, fixes, audit evidence, hashes and remaining device checks: [AUDIT-1.17.94.md](AUDIT-1.17.94.md). Recording observations: [INVESTIGATION-1.17.94.md](INVESTIGATION-1.17.94.md).

## Held continuation: v1.17.95

- Added explicit enhanced-LRC word highlighting, bounded selected-text sharing, optimistic local lyric editing, safe queue-removal undo, late metadata reconciliation and native non-touch seek forwarding.
- Tested app-source commit `f827010e3a565fb848511a94c429934ea9215dfa`; [successful signed build](https://github.com/ZahidIUBAT/zTube/actions/runs/53180745570): 1,779 Android/shared tests, zero failures/errors, one skipped. 75 Python checks, runtime-surface audit, canonical-core parity and APK identity/content checks passed.
- New lyric and constrained queue synthetic renders inspected; no phone/compositor or complete Metrolist-parity acceptance is implied.
- Held, not released or merged. Full evidence, artifact IDs, source/APK hashes, fixes and remaining gaps: [AUDIT-1.17.95.md](AUDIT-1.17.95.md).

## Open work and limits

Automated tests and synthetic renders do not establish real-phone flicker elimination, reduced RAM/CPU peaks, full Metrolist parity or universal provider coverage. The user's recording tested audio first and video afterward, separately; it did not establish simultaneous audible playback.

1. Phone validation of rapid expand/minimize, Back during opening, Music autoplay, video captions/language selection, signed-in actions, audio focus, background/headset behavior and timer expiry/fade. Numeric frame statistics cannot measure visible ghost images.
2. End-to-end nested navigation, playlist shortcuts, same-ID external opens, process restoration and offline URI grants. V3 saved origin/direct-download retention and targeted weak-group/mixed-queue/explicit-open tests exist; unclassified collection items remain conservative. Do not infer Music identity from titles.
3. Queue/repeat/download integration with real presenters, registries and files; broader accessibility, large-font, locale, small-window and inset matrices. Existing action owners must be preserved.
4. Real artwork/metadata selection and mini-to-expanded decoded-art availability across slow/failed requests. Video thumbnails are not necessarily album artwork.
5. Phone tuning of shared artwork/sheet motion, gesture arbitration, control feedback and timer-wheel behavior. No pixel/feature/physics-parity acceptance is implied by test counts.
6. Lyrics: translation/romanization, richer timing editing, broader providers and full word-animation parity remain. v1.17.95 adds explicit word timings, bounded text sharing and local text editing; v1.17.97 adds local image sharing. These are not universal coverage. Existing conservative LRCLIB matching and local caching remain.
7. Longer timer range if requested; current range is 1–120 minutes. Process/engine lifetime limitations remain; there is no persistent alarm-based schedule.
8. PR review/merge remains a separate explicit operation. PR1 is open/unmerged.

Artwork track swipes were explicitly added in v1.17.90; earlier documents excluding them are superseded. v1.17.97 adds one-shot upcoming queue shuffle. Persistent shuffle mode, full overflow/More parity, rotating artwork, visualizer, EQ and system PiP remain open, not implemented by this release. No forced GC, blanket cache-clearing or shared-texture replacement should be used as a speculative performance workaround.

## Repository housekeeping

The checkout retains the current source archive, build/test tooling, minimal hash-verified historical regression fixtures and current release/investigation notes. Old release archives, superseded design proposals, generated review images and historical working notes have been removed from the branch tip; their original content remains recoverable in Git history. This cleanup does not change the published APK or app source.
