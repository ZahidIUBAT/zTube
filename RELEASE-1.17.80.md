# 1.17.80 — full-width Music mini-bar candidate (held)

Published v75 is unchanged; PR remains open. This candidate is not approved for publication.

## Implemented changes
- Full-width 72dp Music mini-bar with artwork, title/artist, native-labelled Play/Pause and Close icons, progress and original swipe-to-dismiss/expand owners. No new playback engine, queue, timer, provider or service.
- Shared host/transition geometry uses the actual parent width, safe side padding, bottom padding and navigation anchor. Normal-video XML/card dimensions are unchanged and restored on presentation changes.
- Dedicated Music expand/collapse transition: expanded Music sheet slides/fades into an exact-size mini-bar preview rather than squashing a video surface or leaving the Music panel opaque. Existing handoff/fold frame gates retained; preview has no playback ownership or update loop.
- Temporary bottom reservations for existing host content prevent list/footer obstruction; removed when the bar hides or switches to normal video. Existing feed/navigation logic is not replaced. Reservations preserve changes made by existing chrome/IME inset owners.
- Music entry to detail hosts skips the video-only watch-page scale animation.

## Verification
- Exact Android source: `529eca1aaca88bbf56bb3be7911769e367ce7b0d`.
- [Build 53020834437](https://github.com/ZahidIUBAT/zTube/actions/runs/53020834437): **1,540 tests / 0 failures / 0 errors / 1 skipped**; release compilation, signing, APK inventory and runtime audit passed.
- 16 additional native tests versus held79 cover full-width layout and restoration, matching host/preview bounds, resize and safe padding, actual Browse nav anchor, tiny-width safety, idempotent/reversible content reservation, updates from existing chrome/IME owners, progress/unknown duration, fraction reversal/clamping, native captures and the real Activity's Music/video transition methods. Activity checks cover hidden video underlay, unsquashed video, preview removal on reset, system-bar fade/restore and the original normal-video transform path. These are tests of methods/fixtures, not a full Activity lifecycle/task/codec integration run.
- All **36 local archive checks** passed; the same suite was present at the Android source commit. Runtime audit: **223 Java / 267 XML**. ZIP CRC and all mobile resource XML parse checks passed. Five source/test files added and seven changed relative to held79; no deletions.
- Browse remains protected against the hash-verified held78 baseline by exact reviewed v79/v80 mini-player patches, with a negative test rejecting unrelated changes. Original Browse/overlay XML, feed presenter and caption routing guards still pass. No new accessibility override or runtime-audit exception.
- Foundation `53020834375` and recognition smoke `53020834380` passed.
- [Render transport 53021690060](https://github.com/ZahidIUBAT/zTube/actions/runs/53021690060) verified **17 synthetic fixtures from build 53020834437**. Four final fixtures were freshly visually inspected: phone-width dark mini, wide mini, 1.5× font mini on a narrower width, and light mini endpoint above a synthetic nav band. The other thirteen fixtures were not freshly visually inspected in this stage. Images use fallback artwork, not a real album-art sample. Intermediate animated frames and actual host/IME integration have not been visually inspected.

### Issues caught before final validation
- Resize tests exposed a stale measured width across a parent-layout change. Geometry now reasserts its layout request after the parent pass. Synthetic size tests use detached, explicitly measured bounds; the separate screen-coordinate test attaches its fixture so screen positions are meaningful. Real-device resize behaviour remains unverified.
- The first native visual review exposed blank controls despite valid state labels. Final controls use the main Music player's foreground-icon convention, retain native Button text labels, and do not re-inflate unchanged glyphs on every tick. Final renders visibly show Pause and Close. Rounded surfaces and a palette-tinted fallback are included.
- Music system-bar backdrops now fade/restore with the dedicated transition, including cancellation. Normal-video system-bar policy was not replaced.

### Final visual evidence
![Full-width dark Music mini-bar](design/evidence-1.17.80/music-player-mini.png)

![Large-font/narrow Music mini-bar](design/evidence-1.17.80/music-player-mini-large-font.png)

The [light synthetic host endpoint](design/evidence-1.17.80/music-player-mini-host.png) shows placement above a 56px nav band, not a screenshot of the real feed/navigation Activity. The [wide fixture](design/evidence-1.17.80/music-player-mini-wide.png) uses 776px available bar width.

## Test artifact and identity
- [Signed ARM64 test APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/53020834437/artifacts/18352248657). This is an Actions artifact, **not a GitHub Release**.
- Source ZIP: `zTube-v1.17.80-Source.zip`, 5,888,252 bytes; SHA-256 `a10122a08ab9877b40dcf33597ab2d1e37662975e76f5ec9baa7ce3088e6eee4`.
- APK: 48,589,199 bytes; SHA-256 `64e25d728ff4808d6264af413277dd4bf63580dae9049d0f0bb6252caa0f8883`.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` matches the existing baseline.

## Limits
No real-phone task/codec/restoration, predictive Back, rotation, IME, gesture-inset, TalkBack, font-scaling or Bluetooth/background QA has been performed. This is an independently implemented Music mini-bar and coordinated slide/fade transition, not copied Metrolist code or a claim of exact pixel/motion parity. Existing artwork/provider, V3 downgrade and earlier device-QA limitations remain.

No new licence import: Music mini layout/geometry/transition are independently implemented. Existing v79 upstream ownership fixes and MIT attribution remain in the archive.
