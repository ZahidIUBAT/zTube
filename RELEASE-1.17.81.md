# 1.17.81 — Music header drag candidate (held)

Published v75 is unchanged; PR remains open. This candidate is not approved for publication.

## Implemented changes
- Header-only downward drag with a visible drag handle in the expanded Music player. Existing chevron and lyrics-expand taps remain native buttons. Artwork/lyrics/seek/content regions have no new gesture listener, and horizontal swipes do not change tracks.
- Drag progress delegates to the existing Music transition. Distance or a downward flick can commit; short/reversed gestures return. No new player, queue, timer, provider or service.
- Cancellation on ACTION_CANCEL, additional pointers, focus/visibility loss, rebuild, pause, release and configuration changes. Back during an active header gesture cancels it rather than closing playback. Interrupted settle animations cannot run their old dock callback later.
- Separate fade phases remove the expanded transport controls before showing mini-bar transport controls; intermediate native review caught and corrected the previous overlapping rows.
- Original feed/navigation, normal-video controls/captions and the v80 mini-bar geometry remain unchanged.

## Verification
- Exact Android source: `d0502224d04aaa7e727fb9bf910a08804780a1b0`.
- [Android build 53070757817](https://github.com/ZahidIUBAT/zTube/actions/runs/53070757817): **1,564 tests / 0 failures / 0 errors / 1 skipped**; compilation, signing, APK inventory and runtime audit passed.
- 24 additional native tests versus held80 cover native button/gesture dispatch, first intercepted-MOVE preview, off-axis rejection, distance/flick/reversal policy, slow return, cancellation, multiple pointers, focus loss, fresh gestures, idempotent abort and parent-interception ownership. Content-region dispatch remains outside the header. Panel rebuild/pause/release and actual Activity Music/resume gating, Back cancellation, paused release, interrupted commits, focus loss after release and repeatable return are covered.
- Native fixtures exercise actual Music panel/transition methods without launching a real codec/session/task handoff. A sampled fraction regression prevents expanded and mini transport rows from being simultaneously opaque/visible. Tests do **not** establish end-to-end Android lifecycle/codec behaviour or real gesture feel.
- **37 local Python checks** pass; the same suite was present at the Android source commit. Runtime surface: **224 mobile Java / 267 XML**. ZIP CRC and all mobile resource XML parse checks pass. Three source/test files added, seven changed relative to held80; no deletions. Browse and original mini XML remain unchanged from held80; existing exact Browse exception, original feed and normal-video caption guards pass.
- Foundation `53070757847` and recognition smoke `53070757882` passed.
- [Render transport 53071526025](https://github.com/ZahidIUBAT/zTube/actions/runs/53071526025) verified **19 synthetic fixtures from build 53070757817**. Five final fixtures were freshly inspected: expanded portrait header, early fade, later mini-preview phase, expanded lyrics and light mini-bar endpoint. The remaining fourteen fixtures were not freshly visually inspected in this stage. All use synthetic state/fallback artwork; this is not a recording of a real host/gesture/task transition.

### Findings addressed during development
- The header releases a parent's interception restriction only when it claimed that restriction itself; idle header teardown must not interfere with lyrics/other content gestures.
- The first native tap assertion ran before Android's queued Button click. Tests now flush UI dispatch, including cancelled drags, to check both preserved taps and absence of delayed accidental clicks. No tap-test bypass or runtime-audit exception was added.
- Intermediate visual review exposed two transport rows drawing over one another in the v80 crossfade. Final phases fade the expanded panel out by fraction 0.30 and begin the mini preview after 0.35. This is a staged slide/fade, **not** a shared-artwork/shape morph or exact Metrolist physics.

### Native visual evidence
[Expanded header](design/evidence-1.17.81/music-player-portrait.png) · [Early fade](design/evidence-1.17.81/music-player-collapse-early.png) · [Later mini-preview phase](design/evidence-1.17.81/music-player-collapse-middle.png) · [Expanded lyrics](design/evidence-1.17.81/music-player-lyrics-expanded.png) · [Synthetic mini endpoint](design/evidence-1.17.81/music-player-mini-host.png).

The intermediate captures deliberately show partial opacity over a plain synthetic background. They verify separation of the transport rows, not actual feed visibility, compositor timing, task transitions or real-album-art continuity.

## Signed test artifact and identity
- [ARM64 test APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/53070757817/artifacts/18373369673). Actions artifact only, **not a published GitHub Release**.
- ZIP `zTube-v1.17.81-Source.zip`: 5,896,341 bytes; SHA-256 `4c6edd362aedbf55345f74ad3bc4ba2091ea1d4f0e50804ef73e5edc3ccfae88`.
- APK: 48,589,223 bytes; SHA-256 `f3baf248ec307c93818d792109c00dbcbcb3518b6b5fb619151d5801d834e10a`.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` matches the existing baseline.

## Limits
Synthetic/native tests are not real-phone gesture, predictive Back, Activity/task/codec, rotation/inset/IME, TalkBack or Bluetooth/background validation. This is an independently implemented header gesture over the existing slide/fade, not a full Metrolist shared-shape/physics clone. Body-wide/artwork/lyrics track-switch swipes, shuffle and More/overflow remain excluded. Existing provider/artwork, V3 downgrade and earlier device-QA gaps remain open.

The header/gesture/fade changes are independently implemented. No Metrolist implementation/assets or new third-party code were imported; existing upstream notices remain intact. No measured memory/CPU/battery-savings claim is made.
