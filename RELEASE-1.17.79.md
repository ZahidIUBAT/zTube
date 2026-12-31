# 1.17.79 — held mini-player candidate

Publication is held. Published 1.17.75 is unchanged.

## Candidate changes
- Selectively adapt NewTube v1.17.2 session-texture ownership and released-texture recovery; reuse the existing playback Activity on Android 10 and earlier when expanding.
- Add a Music-only compact artwork/title/artist presentation inside the existing 180 × 102 dp mini-card. Inherits the expanded Music player's artwork-derived palette, play/pause state and progress. Expansion, close and swipe delegate to the existing host; no second engine/session/queue or refresh timer.
- Keep normal-video card layout, morph geometry, caption routing, feed and navigation unchanged. Music mini playback does not hold the host screen awake.
- This is an incremental compact card, **not** a full-width Metrolist mini bar or full transition parity. Those require coordinated geometry/inset work.

## Verification
- Source commit: `8788cf465d7305bce1c6ac705ece359e2d6faf46`.
- [Android build 53016556184](https://github.com/ZahidIUBAT/zTube/actions/runs/53016556184): **1,524 tests / 0 failures / 0 errors / 1 skipped**. Compilation, signing, APK inventory and runtime gates passed.
- Eleven new native tests cover usable/released/null textures, the actual Browse/detail-host destruction callbacks after bridge deactivation, temporary-texture release permission, Android <=10 expand flags, inactive Music identity, mini control dispatch, state labels, touch bounds and synthetic rendering.
- 35 local Python checks pass on final documentation/test HEAD; the Android source build ran the 32 checks present at its source commit. Runtime audit: 221 mobile Java files / 267 XML files. ZIP CRC and mobile XML parse checks passed. No source files removed from v78.
- The Browse boundary accepts only a checked-in exact mini-card patch against the hash-verified held78 baseline. A negative regression rejects unrelated edits; feed presenter and original mini layouts remain protected.
- Foundation run `53016556231` and recognition smoke run `53016556270` passed.
- [Render transport 53017447820](https://github.com/ZahidIUBAT/zTube/actions/runs/53017447820) verified 14 fixtures from that Android build. Mini-card, portrait and landscape fixtures were freshly visually inspected. The other eleven fixtures were **not** freshly visually inspected. The mini-card evidence below uses a placeholder, not real album artwork.

![Native synthetic Music mini-card](design/evidence-1.17.79/music-player-mini.png)

The first candidate build caught an upstream `logPip` diagnostic call whose implementation had deliberately been retired in zTube. Removed that call rather than restoring diagnostics. The local runtime audit also caught custom accessibility hooks during development; those were removed in favour of native labelled buttons, and original video controls are hidden while the Music presentation is visible. No audit exception was added for those hooks.

### Test artifact and identity
- [Signed ARM64 test APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/53016556184/artifacts/18350283454) — Actions artifact, **not a published release**.
- Source ZIP: `zTube-v1.17.79-Source.zip`, 5,878,681 bytes; SHA-256 `e4aab1caf1ac2dd2194022c2e91a86698366a52d8ed7cbb5463569dba88c1f00`.
- APK: 48,589,187 bytes; SHA-256 `c5473e623bc0c36fe9948c9234ccd42ea97ab1e05121fc79a240d24c00f4f031`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` (existing baseline matches).

## Still unverified / deferred
Real-phone restoration, task-stack reuse, rotation, swipe, font scaling, accessibility, Bluetooth/background and transition QA have not been performed. Native callback/intent tests do not establish end-to-end Android task/codec behaviour. Android <26 cannot expose `SurfaceTexture.isReleased`; ownership handling still applies, but released-texture detection is necessarily limited there.

This is **not** a full-width Metrolist mini bar, a redesigned Music morph, exact typography/motion/palette parity or full Metrolist feature parity. Existing morph dimensions and host placement were intentionally retained. Artwork uses existing thumbnail metadata and the expanded Music palette; no new artwork provider or resource-savings measurement is claimed. Further live/HLS/cache/bandwidth/search/channels/chapters/avatar/DeArrow upstream candidates remain deferred. V3 downgrade compatibility and earlier device-QA gaps remain open.

## Provenance
Surface fixes selectively adapted from MIT-licensed NewTube v1.17.2, pinned a262b710b780e89da5b9a75f4a541cb3875aa30a (surface 964c91be19; mini restoration 023cf5186c). Existing project attribution retained. The compact Music view is independently implemented; no Metrolist code/assets copied.
