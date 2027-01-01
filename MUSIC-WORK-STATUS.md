# Music player — current work status

This is the current summary. Older release/review documents retain chronological validation history; their old held/pending statements are not the latest release status.

## Published baseline
v1.17.75 stable: normal-video CC routes to YouTube captions, Lyrics is Music-only, original Music feed/navigation and v71 cleanup are preserved. Last published release suite: 1434 tests, zero failures/errors, one skipped. PR remains open; this document does not authorize or report a merge.

## v1.17.89 combined artwork/control/queue/timer pass (release held)
- Implemented managed cache-only miniature artwork request during expanded load, matching mini-player Glide model/dimensions/transforms/decode options; no raw bitmap cache or new playback owner.
- Native pressed-scale feedback across Music controls. Compact queue title/artist/artwork rows, one expandable editor, guarded native long-press upcoming-item reorder and visible-owner-only reconciliation. Existing identity/history/current/capacity guards preserved.
- Dedicated Music timer sheet delegates existing session engine; duration wheels plus explicit selected-duration label, pending end-of-song selection, finish/fade/defaults/countdown/replace/cancel. Exact sheet/resumed ownership remains required.
- Final source `a1c481b90c7d02e809ab631b33a1c45171ee63f7`, build `53115139435`: **1646 tests/zero failures/errors/one skipped**. Signing/inventory/runtime/foundation/recognition passed;46 Python checks,226Java/267XML, CRC/XML/diff passed.
- Visual `53115944730`:47 exact-build digest-verified images; five freshly inspected/retained,42not freshly reviewed. Timer centre wheel values remain absent in synthetic rendering; explicit selected-duration label now readable at normal/2x text. Device wheel/drag/motion/cache timing/provider/audio/IME/insets remain unvalidated. No full-parity or phone acceptance claim.
- Published75 unchanged; PR1 open. Held APK, exact identities, evidence and limits: RELEASE-1.17.89.md.

## v1.17.88 endpoint-distance header drag and release speed (partial redesign; release held)
- Header samples captured sheet endpoint travel after gesture acceptance. With valid geometry, raw finger delta maps one-to-one to sheet-top movement rather than half-screen normalization. Safe measured fallback retained; existing header-only arbitration and distance/flick commit rules preserved.
- Release speed reaches the existing animator. A 120–320ms distance/velocity policy and monotone cubic curve carry directed speed toward rest, capped against overshoot. Slow directed velocity varies continuously from rest; opposing/invalid velocity uses zero initial slope. No new spring/playback owner; other opening/button/video animation curves unchanged.
- Final source `68dda5da07cdea8b4ebccec6a6c62960263b98e7`, build `53103621493`: 1628 tests, zero failures/errors, one skipped (+9 native). Directed speed/end-rest, sampled monotonicity, duration/density/fallback, actual dispatched header → Activity movement, reversal and interruption ownership covered. Signing/inventory/runtime/foundation/recognition passed; 44 local Python checks, 224 Java/267 XML; CRC/XML/diff passed.
- Final visual `53104372928`: 44 digest-verified exact-build static PNGs, all byte-match held87 layouts. Five freshly inspected/retained, other 39 not freshly inspected. Static images do not validate velocity or timing; no phone/frame-pacing/full lifecycle/Glide/provider/audio-session QA claimed.
- Device tuning/acceptance, decoded-art readiness, detailed control feedback and queue/timer parity remain unfinished. Published v75 unchanged, PR open. Artifact, exact identities and limits: RELEASE-1.17.88.md.

## v1.17.87 unified Music sheet geometry (partial redesign; release held)
- One interpolated surface bounds/radius/colour drives full-size translated/cropped panel contents and shared artwork toward the mini card. No squashed controls, new playback owner or normal-video/feed/navigation changes. Gesture thresholds/settling and existing nonoverlapping content-alpha phases unchanged.
- Temporary panel translation, alpha, Z, clip bounds, outline provider and outline-clipping mode restored on release; missing geometry retains fallback. Native tests cover reversal, full property restoration, unmeasured fallback and an actual MusicPlayerPanel + shared-artwork trajectory. Actual Activity transition-method tests assert new geometry and reset cleanup.
- Final source `3cb037b29c5ad62286fd57bb13dde3be29d9ae74`, build `53101638678`: 1619 tests, zero failures/errors, one skipped (+3 native); signing/inventory/runtime/foundation/recognition passed. 44 local Python checks, 224 Java/267 XML, source CRC/XML/diff pass.
- Final visual `53102392238`: 44 digest-verified exact-build images; nine freshly inspected/retained (seven combined panel/surface/artwork positions including reversal, two Activity-method frames). Reverse 40%/0% byte-match forward positions. Other 35 not freshly reviewed. Explicit AttachInfo visibility, coloured artwork and method-level Activity setup are not full phone/playback/lifecycle/Glide/inset/frame-pacing validation.
- Unified geometry is now implemented, not fully parity/device-accepted. Spring/velocity feel, mini-to-expanded decoded-art availability, control feedback, queue/timer parity and phone QA remain unfinished. Published v75 unchanged, PR open. Artifact, source identities and limits: RELEASE-1.17.87.md.

## v1.17.86 shared-artwork transition stage (partial redesign; release held)
- Music transition borrows the fully visible source drawable while it remains bound, draws a uniform centre-cropped artwork rectangle toward the mini image slot, and interpolates outline clipping. No screenshot bitmap or new playback owner. Existing nonoverlapping transport fade phases remain; this is not a whole-sheet shared-shape/physics replacement.
- Release/cancellation restores source View alpha and removes the overlay. Drawable replacement/detachment rejects stale content; missing/clipped/unlaid-out artwork uses existing fade. Opening exposes the container for geometry capture within the same UI frame before applying the endpoint. Baked rounded-corner image transform removed; existing View outline preserves expanded rounding.
- Validation caught an ImageView integer-alpha overload bug and endpoint artwork hidden below elevated preview. Float View alpha, explicit overlay Z, native endpoint-pixel assertion and alpha restoration tests now cover those failures.
- Final source `b068b1e04bdd3b882624bd4e0b591741be862bac`, build `53099709280`: 1616 tests, zero failures/errors, one skipped (+5 native). Signing/inventory/runtime/foundation/recognition passed; 44 local Python tests; 224 Java/267 XML; ZIP CRC/XML/diff passed.
- Final visual `53100347165`: 37 digest-verified exact-build PNGs; six freshly inspected/retained (five coloured-drawable trajectory frames and default portrait). Other 31 not freshly reviewed. The trajectory fixture overrides visibility/attachment: not integrated full-player motion, real-thumbnail timing/Glide resource lifetime or phone/lifecycle/inset/frame-pacing proof.
- Full-sheet shape, mini-to-expanded decoded-art delivery when expanded artwork is not ready, spring/velocity drag feel, queue/timer parity and phone integration QA remain unfinished. Published v75 unchanged, PR open. Artifact and exact identities: RELEASE-1.17.86.md.

## v1.17.85 screenshot correction (partial redesign; release held)
- User explicitly rejected held84 as nowhere near Metrolist in function, animation and feel. Earlier hardening/test results are **not parity acceptance**. The complete coherent player overhaul remains unfinished.
- Music fresh downloads now use existing audio-only queueing, not video resolution selection. Player lyrics have centred empty/loading/error states, direct find/import, compact options, editable manual studio-title suggestions and flat tonal actions. Automatic matching remains conservative; normal-video captions/feed/navigation preserved.
- Remove native button elevation/state animation on Music controls, queue/repeat/download actions and mini transport. No claim of new shared-artwork/shape motion or complete Metrolist functionality.
- Final source `fc2bbb398ea47cd06d5cbfa464fca9a0587fc18d`, build `53092877453`: 1611 tests, zero failures/errors, one skipped; signing/inventory/runtime/foundation/recognition passed. 44 local Python tests; 224 Java/267 XML audit; CRC/XML/diff passed.
- Final visual transport `53093504721`: 32 digest-verified exact-build images; five freshly inspected/retained (empty/error/options lyrics, embedded lyrics player, download management). No phone/motion validation; other 27 not freshly reviewed. Isolated empty/error and sheet-content fixtures do not validate actual constrained viewport/insets/IME.
- Full player/mini handoff motion, queue and timer feel, complete interaction parity and phone integration QA remain open. Published v75 unchanged, PR open. Artifact, source identities and limits: RELEASE-1.17.85.md.

## v1.17.84 queue and management ownership stage (release held)
- Native recycled queue rows replace eager full-queue View construction. Revision/original-item/position binding blocks old controls after refresh; original Playlist snapshot mutation guards/capacity remain unchanged. Identity scroll anchor retention, autoplay-past-anchor reset on refresh, current/history protection, large-text stacked actions and terminal release cleanup covered.
- Music management actions require the exact showing sheet and resumed/live Music Activity. Queue dismissal releases its adapter; download callbacks bind state/generation and listener registration follows successful show without overriding shared landscape onShow. Natural-height repeat/download scroll content. No new background polling or proactive queue observer.
- Source `282930d0998977c0ac15ec46b9001176f941ba14`, build `53089707249`: **1602 tests / zero failures/errors / one skipped**, 21 added native tests. Signing/inventory/runtime/foundation/recognition passed; 44 local Python checks, 224 Java/267 XML, ZIP CRC/XML/diff pass. Synthetic 1000-item viewport test is not a larger supported queue or RAM benchmark.
- Render `53090343285`: 29 exact-build PNGs reconstructed with digest verification; 10 freshly inspected and retained in design/evidence-1.17.84 (normal/2×/short queue and scrolled actions; default/2× repeat/download; portrait and mini endpoint). Other 19 not freshly reviewed. Bounded numbered transport fixes the large-PNG single-check limit without downscaling. Dialog showing-state tests/source guards are not full real Activity/task/file/codec/device validation.
- Published v75 unchanged; release held, PR open. Evidence, exact artifact and limits: RELEASE-1.17.84.md. This is the completed management-hardening batch, not completion of full Metrolist parity.

## v1.17.83 responsive Music layout/artwork stage (release held)
- Presentation sizes against measured viewport/controls. Width/font-aware footer reflows only when necessary; metadata actions separate when constrained; primary text switches to a native-labelled icon only when icon+text cannot fit. Large-text overflow remains scrollable rather than shrinking text.
- Embedded lyrics own their region while outer controls retain scrolling. Same-track sparse metadata survives view rebuilds; immutable artwork request identity/generation rejects stale palette results. No provider inference/new playback owner or Activity/feed/navigation/caption/transition/mini geometry/resource changes.
- Source `8e2e8d7550e248bc0ba7b3a73c2a38f7c18e7311`, build `53085624381`: **1581 tests / zero failures/errors / one skipped**, including 12 added native tests; signing/inventory/runtime/foundation/recognition passed. 38 local guards, 224 Java/267 XML, CRC/XML pass.
- Exact-build render transport `53086318709`: 24 synthetic fixtures; 12 freshly inspected and retained with hashes in design/evidence-1.17.83. Includes default light/dark/landscape, 1.5× landscape (transport fits without scrolling), 2× narrow portrait top/scrolled transport, compact metadata, embedded/expanded lyrics and early/late collapse. Other 12 not freshly reviewed. Native linear font scaling/fallback art is not device/nonlinear-font/real-art/provider/accessibility validation.
- Published v75 unchanged; release held and PR open. Full evidence, findings, artifact and identities: RELEASE-1.17.83.md. Shared-artwork/shape/motion parity, actual artwork/metadata selection, unsupported tiny-window/locale matrix and earlier device-QA gaps remain open.

## v1.17.82 Music UI visibility lifecycle stage (release held)
- Existing panel update loop restarts after attach/visibility restoration, stays stopped while detached/ancestor-hidden/window-hidden/paused/released, and removes old callbacks before restart. Playing/buffering 250ms and paused 1000ms rates unchanged.
- Hiding/detaching cancels the host collapse transition even after gesture release. No playback owner, Activity, feed/navigation, layout/resource or caption changes.
- Source `1a771ca1c24d193d3bf96e3b2977e287bf89814b`, build `53081142278`: **1569 tests / zero failures/errors / one skipped**, signing/inventory/runtime/foundation/recognition passed. Five added synthetic native tests; 37 local guards, 224 Java/267 XML audit, CRC/XML pass. Fixtures explicitly model Android window visibility because Robolectric's attached window reported GONE; no real-device lifecycle/codec/task validation or fresh render inspection claimed.
- Published v75 unchanged, PR open; no release. Exact artifact, identities and limitations: RELEASE-1.17.82.md. Full shared-artwork/shape/motion parity and earlier device-QA gaps remain open.

## v1.17.81 Music header gesture stage (release held)
- Header-only downward drag and handle over the existing Music transition; chevron/lyrics-expand taps preserved. No artwork/body/lyrics/seek track-swipe handler, replacement playback owner or navigation/feed change.
- Distance/flick commit, upward-reversal/short-drag return; cancellation and transition ownership cleanup on extra pointers, focus loss, Back, pause, configuration change, rebuild and release. Only this header's parent-interception claim is released.
- Intermediate native review caught overlapping expanded/mini controls; final staged fade phases separate those rows. This remains a slide/fade, not shared-shape/artwork or exact Metrolist motion parity.

Source `d0502224d04aaa7e727fb9bf910a08804780a1b0`, build `53070757817`: **1564 tests / zero failures/errors / one skipped**; signing, inventory, runtime, foundation and recognition passed. 37 local guards, 224 Java/267 XML runtime audit, CRC/XML pass. Render `53071526025`: 19 fixtures verified from that build; five portrait/header/early/late/lyrics/endpoint views freshly inspected (portrait includes header). Native method/dispatch tests are not real-phone gesture/lifecycle/task/codec or animation-timing validation. Published v75 unchanged, PR open. Exact artifact, identities and limits: RELEASE-1.17.81.md.

## v1.17.80 full-width Music mini-bar stage (release held)
- Full-width 72dp Music mini-bar: adaptive surface, artwork/title/artist, native-labelled Play/Pause and Close icons, progress, original expand/close/swipe owners.
- Shared geometry derives the Music endpoint from actual host dimensions, safe padding and actual nav anchor. Original normal-video layout restored on presentation changes. Transient content padding prevents obstruction and is removed when the bar hides; no feed/provider/tab routing replacement.
- Dedicated Music slide/fade with exact-size preview, hidden watch-page underlay, system-bar fade/restore, cancellation cleanup and existing frame-gated handoff. Does not squash video or use detail hosts' video-only entry animation. This is not exact Metrolist shared-shape/motion parity or a new drag-to-collapse implementation.

Source `529eca1aaca88bbf56bb3be7911769e367ce7b0d`, build `53020834437`: **1540 tests / zero failures/errors / one skipped**; signing, inventory, runtime, foundation and recognition passed. 36 local guards, 223 Java/267 XML runtime audit, CRC/XML pass. Final render `53021690060` transported 17 fixtures from that build; four mini/host/wide/large-font fixtures freshly inspected. Native tests and first visual review caught resize/blank-control issues, corrected before final validation. Real-phone lifecycle/task/codec, predictive Back, actual inset/IME/font/accessibility behaviour remains unverified. Published v75 unchanged, PR open. Exact test artifact/identities and limits: RELEASE-1.17.80.md.

## v1.17.79 mini-player stage (release held)
- Selective NewTube surface ownership/released-session recovery and Android <=10 expansion reuse. Browse and detail-screen borrowers retain the identity of the adopted texture even after bridge deactivation; Activity remains the owner.
- Independent Music-only compact artwork/title/artist/Play-Pause/Close/progress card, using the existing player, host controls/swipe, polling cadence and expanded Music palette. Original normal-video mini layout and captions are preserved. Music mini playback no longer requests that its host keep the screen awake.
- Existing 180 × 102 dp geometry/host placement retained; **not** a full-width Metrolist mini bar or full transition redesign.

Source `8788cf465d7305bce1c6ac705ece359e2d6faf46`, build `53016556184`: **1524 tests, zero failures/errors, one skipped**, signing/inventory/runtime gates passed; foundation and recognition passed. Final local suite: 35 checks, 221 Java/267 XML runtime audit, CRC/XML passes. Render `53017447820`: 14 synthetic fixtures transported; mini/portrait/landscape freshly inspected. No device/task/codec/large-font QA or full parity claim. Signed test artifact and exact identities: RELEASE-1.17.79.md. Published v75 unchanged; PR open.

## v1.17.78 upstream/Music management stage (release held)
- Selective NewTube v1.17.2 quality-retry/history/remote-completion backports and adapted resumed-download validation. MIT attribution packaged; recovered-local history exclusion retained. Other upstream changes are not blanket imported.
- Dedicated Music queue sheet: original owner/items, current/upcoming presentation, guarded move/remove, current/history protection and stale-action rejection. Short-landscape viewport constrained.
- Dedicated Music playback-behaviour sheet: continue/repeat song/queue-or-playlist-only mapped to actual existing engine modes; other existing modes retained. No invented loop-queue semantics.
- Dedicated Music existing-download management: adaptive controls, guarded existing share/retry/cancel/import/delete owners, confirmation for removal and listener cleanup. New downloads retain existing format picker.
- All three views use Music tonal surfaces; management sheets dismiss when switching to regular video. No replacement engine/service/feed.

Final source `59ec8b4`, build `53003317928`: **1513 tests, zero failures/errors, one skipped**, build/signature/inventory/runtime gates passed. All 32 local archive checks and 267 XML parses passed. Foundation and independent recognition smoke passed. Render `53005122207` transported 13 synthetic fixtures; queue/repeat/download management/landscape/expanded-lyrics fixtures visually reviewed. No phone QA or full Activity integration claim. Full details: UPSTREAM-MUSIC-1.17.78-REVIEW.md.

## v1.17.77 resource-lifecycle follow-up (release held)
Based on the held v76 archive; supplied v76 build/source preserved. Covered watch-page progress loops no longer update behind Music; paused Music UI polls once per second rather than four times per second, with immediate action/resume rendering and unchanged playing/buffering cadence. Playback service/Chromium/network/security behaviour unchanged. Full comparison and limits: RESOURCE-LIFECYCLE-REVIEW.md.

Source `6a869aa`, build `52514196293`: 1477 tests, zero failures/errors, one skipped; build/signing/inventory/runtime gates passed. 30 archive checks and all 267 mobile XML parses passed. Foundation and independent recognition smoke passed. No phone memory/CPU/battery or lifecycle measurement: do not claim measured RAM/battery savings. Publication remains held; PR open.

## v1.17.76 work (release held)
- Advanced Music timer: finish-current-song after deadline, final-minute engine-gain fade, live dialog countdown and saved duration/options defaults.
- Safe gain restoration on cancellation, replacement, expiry and engine detachment. Manual engine-volume changes relinquish timer ownership rather than overwriting the new volume. System volume is never modified.
- Both advanced options fade to silence at deadline and pause at the song end; the UI discloses that combination. Explicit navigation after deadline cancels the item-bound pending end.
- Active countdown/end-of-song status in the Music footer.
- Download footer shows queued/progress/retry text and a completed icon from existing DownloadItem state. Download management itself remains the existing zTube interface.
- Expanded lyrics view, restore control and Back-to-playback-layout behaviour without playback commands. This is not word-level karaoke or a separate lyric provider.
- Explicit opens now default unknown origin to regular video, separately from internal same-ID retries. Mini-player return checks actual presentation as well as stream identity. The playlist first-item shortcut preserves the returned group's own type rather than borrowing the outer card's origin.
- Explicit per-item Music/regular-video provenance survives weak browse-group collection and both Video copy paths. Mixed Playlist next/previous is regression-covered; no title-based classification or new playback owner.
- V3 Video records preserve origin across saved-state reconstruction, while reading V2/legacy records conservatively. Direct downloads capture origin and restore it to cards; Downloads is a neutral container. Old/recovered/unclassified collection entries remain regular video.
- Cumulative audit corrected completed-audio/failed-job lookup, save-after-bare-retry provenance and long timer-footer labels. See MUSIC-1.17.76-AUDIT.md.
- Timer content scrolls on constrained screens. No alarm, wake lock or persistent running schedule is added; process/engine lifetime limitations remain.

## Validation
First feature source `cc7b63b`, run `51514614373`: 1446 mobile/shared tests, zero failures/errors, one skipped; build/signature/inventory/runtime gates passed. New advanced timer tests cover gain restoration, manual volume override, deadline/end semantics, invalid advanced engine support and replacement. Source `b206c6d` / run `51515592934` also passed 1447 tests, zero failures/errors, one skipped, with expanded-lyrics and active-timer captures reviewed. Latest feature source `5faa353`, run `51516901383`: 1449 tests, zero failures/errors, one skipped; build, signing, inventory and runtime audit gates passed. Render transport run `51518043435` succeeded and its download-progress native capture was visually reviewed: readable 45% indicator, unwrapped Play label and intact footer. These are synthetic captures, not phone QA. Publication remains held.

Entry-path follow-up source `e9b9216`, run `51521272953`: 1456 tests, zero failures/errors, one skipped; build, signing, inventory and runtime gates passed. All 27 local archive checks passed. Seven new tests include the real mixed Playlist next/previous path. No layout changes were made in this follow-up; prior synthetic renders are not new phone validation. See MUSIC-ENTRY-PATH-REVIEW.md for source-reviewed paths and explicit remaining gaps.

Explicit-open follow-up source `a4440b2`, run `51524473943`: 1463 tests, zero failures/errors, one skipped; build, signing, inventory and runtime gates passed. All 28 local archive checks passed. Seven added native tests cover explicit-open/retry distinction, returned playlist group types and mini-player same-ID presentation routing. No layout change or new device validation in this follow-up.


Restoration/cumulative-audit final source `a103a15`, run `51529457857`: **1476 tests, zero failures/errors, one skipped**; build, signature, inventory and runtime gates passed. All 29 local archive checks and 267 mobile XML parses passed. Render workflow `51530519662` supplied ten fresh synthetic fixtures, all visually reviewed (see audit for fixture limits). Foundation and independent recognition smoke workflows passed. Direct-download JSON/cards, V3/V2 compatibility, save-after-retry, Music audio/failure/exact-card lookup and compact footer fit now have targeted regressions. V3 is readable by the new app but not by older versions: downgrade/history compatibility needs release consideration. **Publication remains held.** Full findings: MUSIC-1.17.76-AUDIT.md.

## Still pending after this stage
1. Device QA: video CC/language selection, Music/video transitions, audio focus/background/headset behaviour, actual timer expiry/fade, captions and signed-in actions. Automated tests cannot establish these results.
2. End-to-end QA for nested navigation, first-playlist-item shortcuts, same-ID external opens and process restoration/offline URI grants. V3 and direct-download origin retention is now implemented; unclassified collection-page origin remains conservative/unimplemented. Weak-group/copy, mixed queue, explicit-open resolution and mini-player return routing have targeted coverage, not every Activity/network path. Do not guess Music identity from titles.
3. Device/integration validation of Music queue/repeat/existing-download management. v84 adds recycled/revision-bound queue controls, terminal cleanup and exact current-sheet guards; full dialog/presenter/registry/file integration, proactive queue observation and broader font/locale matrices remain open. New-download format picker remains the existing zTube layout; existing action owners remain in use.
4. Better real-artwork/metadata selection, without new provider promises or assumptions that video thumbnails are album artwork.
5. Device/integration hardening of the v80 full-width mini-bar and coordinated slide/fade; exact Metrolist typography/motion/palette and shared-shape parity, accessibility and remaining large-font/device matrix (v83 adds measured sizing and targeted synthetic large-text/landscape coverage). v81 adds header-only Music drag-to-collapse; shared-artwork/shape motion and broader physics parity remain incomplete. Retired custom accessibility hooks must not be restored casually.
6. Lyrics: word-level data/animation, translation/romanization, richer editing/sharing and broader provider coverage. Existing conservative LRCLIB title/artist/duration matching and local LRC/plain-text cache are not universal coverage.
7. Longer timer range, if desired; current range remains 1–120 minutes.
8. PR review/merge as a separate explicit operation.

## Intentionally excluded
Shuffle, overflow/More menu, artwork swipe-to-change-track, rotating artwork, visualizer, EQ and system PiP. Do not add them as incidental parity work without revising the standing scope.

No full Metrolist feature/pixel-parity, exhaustive upstream review, real-device validation or universal lyrics-availability claim is made.
