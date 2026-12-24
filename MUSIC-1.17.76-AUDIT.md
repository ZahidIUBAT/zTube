# Held v1.17.76 — cumulative Music audit

## Verdict
**Not a full Metrolist completion or device-QA sign-off. Keep RELEASE_HOLD.** Source review and automated evidence cover the changes below; phone behaviour, exact styling parity and several larger backlog items remain unverified or unimplemented.

This review compares the v1.17.76 source archive against the published v1.17.75 source, then inspects adjacent entry, queue, registry and lyrics ownership paths. It is not an exhaustive audit of the whole repository or current upstream Metrolist.

## Changes checked
- Advanced engine-owned timer: finish-at-end, final-minute gain fade, restoration/manual-volume ownership, saved dialog defaults and monotonic deadline.
- Music footer timer/download feedback; reversible expanded lyrics and Back handling.
- Explicit item provenance, weak browse-group collection, both copy implementations, direct opens, same-ID mini-player return and playlist first-item shortcut.
- New V3 Video persistence and direct-download registry/card reconstruction.
- Existing normal-video CC routing and Music-only Lyrics entry guards.

## Findings corrected during this audit
1. **Music completed-audio/failure feedback was unreachable through the existing lookup.** The old player lookup only chose active jobs or completed video downloads. Music now uses exact download-card identity first, then newest active, completed (audio or video), then failed job for that video. No cross-video identity match. Ordinary-video lookup is unchanged. Processing gets its own label rather than Queued. Three selector tests and an archive wiring check cover the correction.
2. **Bare internal retry could lose Music again on save/download.** Same-ID retry presentation previously lived only in policy memory. Once a retry resolves as Music, the item now carries that origin into serialization, copies and subsequent downloads. Explicit ordinary opens are resolved before binding, so they cannot take this fallback. Regression added.

3. **Long timer end-status could overflow the footer.** The footer now has compact native Sleep/countdown and Song/end labels separate from the full dialog text. A native 320/360dp line-width/ellipsis regression and end-state capture were added. Larger fonts/locales still need a broader matrix.

## Persistence behaviour and compatibility
- V3 appends an explicit origin tag to the existing encoded Video fields. Legacy positional and V2 records remain readable with UNKNOWN origin; explicit opens default UNKNOWN to regular video.
- Only the exact supported Music tag opts in. Invalid tags do not classify media as Music.
- Downloads registry captures explicit origin in both direct picker enqueue paths. Old/recovered/automated and unclassified collection entries default to regular video, regardless of audio-only format or title.
- Downloads is a storage container: attaching its group preserves saved origin. Explicit Home/Search reparenting still overrides Music.
- This is new-reader/old-data compatibility. **Older app versions do not understand V3 records**; downgrading can lose access to newly serialized history/restore entries. No reverse migration was added.
- Local URI/download identity was not part of the existing Video serialized schema and is not newly included. Origin round-trip is not proof of offline process-death recovery or persisted URI permission behaviour. Running sleep schedules remain in-process only.

## Invariants checked
| Area | Result / scope |
|---|---|
| Feed/navigation | MobileBrowseActivity and BrowsePresenter byte-identical to v75. Home/Search/Downloads/You shell not replaced. |
| Playback ownership | Existing Activity/controller/Playlist/DownloadRegistry owners retained. No new production Java classes, engines, services or providers added in this version. |
| Video captions | Existing normal CC tap/long-press routing and Music-only Lyrics guards remain under archive regression checks. Live YouTube language/caption behaviour not tested on a phone. |
| Music identity | No title/artist/audio-format classification or global ID registry. Explicit regular context wins; unknown new IDs do not inherit Music. |
| Queue/mini-player | Targeted native tests cover actual mixed Playlist next/previous and same-ID mini-player presentation routing. Not full Activity lifecycle integration. |
| Timer | Reviewed callback ownership, cancellation/replacement/detach, gain restoration and finish-at-expiry transition; targeted timer regressions cover these. No system volume, alarm, wake lock or persistent running schedule added. |
| Lyrics | Existing provider/cache/follow implementation retained; expanded mode rebuilds presentation without sending playback commands. Existing LyricsSheet retargets current ID and guards asynchronous results. No new word-level sync/provider claims. |
| Resources/build | All 267 mobile resource XML files parse. Manifest, module build files, LICENSE and THIRD_PARTY_NOTICES unchanged from v75. No dependency or copied upstream asset addition in this stage. |
| Runtime removals | Existing retired-surface audit remains mandatory; do not restore removed custom accessibility hooks, shuffle/overflow or standalone Music components. |
| Archive | Deterministic package CRC verification; no source files deleted relative to v75. See release notes for source digest and CI commit. |

## Remaining findings / work
### Before claiming release readiness
- **Device QA not performed:** ordinary-video captions/language selection; Music/video same-ID and nested transitions; offline playback and process death; actual timer expiry/fade/end under background/audio-focus/Bluetooth/headset conditions; upgrade and URI grants; touch, keyboard, gesture, system-bar/inset and large-font behaviour.
- **UI matrix still partial:** default-font 320/360dp timer footer labels now have explicit fit assertions; larger fonts, locales and constrained landscape/inset combinations remain unverified.
- **Persistence scope:** collection download pages are bare/unclassified and remain regular video. No blanket Music inheritance from outer playlists. Verified per-returned-item collection provenance is still a follow-up.
- **Backward app downgrade:** V3 records require the new reader; old app readability is not maintained. Assess downgrade expectations before publishing.

### Larger Metrolist goal still incomplete
- Music-specific queue/repeat/download management dialogs still use zTube's existing owners and layouts.
- Mini-player styling, exact typography/motion/palette parity, real-artwork quality/metadata selection and broader accessibility/device matrix remain unfinished.
- Lyrics word-level data/animation, translation/romanization, richer editing/sharing and provider coverage remain absent. Line-level lookup/cache is not universal availability.
- Timer range remains 1–120 minutes. Fade plus finish deliberately fades to silence at the deadline and pauses at the eventual song end; disclosed in the dialog.
- Shuffle, overflow/More, artwork track-swipes, rotating art, EQ, visualizer and system PiP remain excluded under the standing scope.
- PR remains open; no merge is authorized or reported by this audit.

## Evidence
- Local archive checks: **29 passed**; retired runtime audit passed; 267 mobile XML files parsed; working diff whitespace check passed.
- Initial restoration source `b399e8c`, build `51528035533`: **1471 tests, 0 failures, 0 errors, 1 skipped**; build/signature/inventory/runtime gates passed.
- Final source `a103a158fe77a8c067bb39954b96be795a126e43`, build `51529457857`: **1476 tests, 0 failures, 0 errors, 1 skipped**; build/signature/inventory/runtime gates passed. Includes the 320/360dp timer label fit regression.
- Final source foundation workflow `51529457842` and independent recognition smoke workflow `51529457840`: passed. No microphone/device claim.
- Render transport `51530519662`: passed; all ten fixtures checked against source build `51529457857` and visually reviewed: portrait, wide, dark, adaptive, active timer, song-end timer, download progress, standalone lyrics, integrated lyrics and expanded lyrics. Play/Pause labels remained unwrapped, compact song-end status readable, restore affordance/footer intact. The active-countdown capture still uses the older verbose fixture string; the native fit test uses the new production compact resource strings. Synthetic placeholder artwork/manual palette seed is not real-artwork validation.
- Source archive SHA-256: `db61f4334e18f1218f39af06f9f663721e5f50114894e3fa86ea72bdd7d0803f`.
- Built APK SHA-256: `48781381a86807ae6673634dcba6d0e633572855b526fdb86c876a45decfae02`; signer matches the pinned baseline. CI artifact only: RELEASE_HOLD remains, not a published v76 release.
- Earlier synthetic renders are not device screenshots. No real album-art, account/provider or phone validation is implied.
