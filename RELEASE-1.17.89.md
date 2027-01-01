# 1.17.89 — Combined Music artwork/control/queue/timer pass (held)

This is a larger combined implementation pass, not a claim of completed Metrolist parity. Publication remains held.

## Implementation
- Expanded artwork uses a cache-only 48dp thumbnail request matching mini-player Glide dimensions/crop/config while the larger image loads. Glide owns resource lifetime; no static bitmap cache, bitmap copying or raw reference handoff. Cache eviction/misses retain normal placeholders/fetches.
- Music controls use native pressed-state scale feedback, without touch interception or elevated-button shadows. Main panel, mini transport, queue actions, timer actions and repeat advanced control adapted.
- Queue uses compact thumbnail/track rows and one expandable upcoming-item editor instead of three permanent actions per row. Existing revision/index/original-object/current/history guards remain; hidden action controls cannot mutate. A visible, attached, active-owner-only 1Hz reconcile refreshes on identity changes, not on every tick. Native long-press drag/drop reorders upcoming items through the same guarded snapshot replacement (with edge scrolling); current/history remain protected. Up/Down/Remove remains available. Title and artist are separately ellipsized within one native accessible button. Original Playlist ownership/capacity unchanged.
- Dedicated Music timer management sheet replaces the generic AlertDialog. Native labelled duration fields, pending end-of-song selection, supported finish/fade/default controls, active countdown, replace/cancel actions. End-of-song does not imply unsupported fade/finish behaviour. Timer actions require the exact resumed Music management-sheet owner; engine/storage unchanged.

## Final validation
- Final source: `a1c481b90c7d02e809ab631b33a1c45171ee63f7`.
- Build [53115139435](https://github.com/ZahidIUBAT/zTube/actions/runs/53115139435): **1646 tests, zero failures/errors, one skipped** (+18 versus held88). Signing, APK inventory, runtime, foundation and recognition checks passed. Intermediate test-only reflective overload failure was corrected, not waived.
- 46 local Python checks passed. Runtime audit: 226 Java/267 XML. ZIP CRC, XML parsing and diff whitespace passed. Compared with88: 10 modified archive entries, four added, none removed.
- Native tests cover mini/expanded managed request models/dimensions/transforms/decode options, pressed-state restoration, active-owner queue reconciliation, stale drag protection and editor-to-existing-session timer duration/end/cancel integration. They do not measure actual cache hit latency, device drag feel, frame pacing or audio output.
- Visual workflow [53115944730](https://github.com/ZahidIUBAT/zTube/actions/runs/53115944730): 47 reconstructed exact-build, digest-verified PNGs. Five freshly inspected/retained under `design/evidence-1.17.89`: queue, queue large-text actions, timer, timer large text, pressed transport. Other42 not freshly reviewed. Queue title/artist remain separate. Timer includes persistent selected duration; centre wheel values remain absent in the synthetic rendering, so native wheel/device behaviour remains a known QA item. At2x text the content scrolls; this is not an inset/IME or scrolled-controls acceptance check.

## Held test APK and identities
[Download ARM64 test APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/53115139435/artifacts/18391592560) (GitHub sign-in may be required).
- APK SHA256: `890ea3941fed874f3f746093e608a69afb154cb1e0965ff6951226d69ff97f6e`.
- Signer SHA256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` (baseline/configured key match).
- Source ZIP: 5,925,394 bytes, SHA256 `25efae40082dfe7718fdb88be341e2f9c8c8d60d76f3e77a20e772d8cc9214cb`.

## Scope and remaining validation
No phone motion/cache timing/full provider/audio-session/IME/inset/device-upgrade validation or measured RAM savings claimed. Native drag/drop, timer wheels and actual network-backed artwork handoff still need phone testing. This is a combined implementation and native regression pass, **not completed Metrolist parity or user acceptance**. Reference reviewed: pinned Metrolist `585c28bf6beb9a6933e3f53ebd94a63e1ff69dd7` queue/controls/track presentation/timer sources; unsupported clock-time/end-of-playlist/shuffle modes are not introduced. Existing feed/navigation, normal-video tools and playback ownership preserved by scope and regression checks.

Publication remains held via `RELEASE_HOLD`; v1.17.75 is still latest published, PR1 remains open. No merge/release performed.
