# v1.17.82 — Music visibility and attachment lifecycle (HELD)

Based on immutable held81. Published v75 remains unchanged; PR stays open.

## Scope
- Existing Music UI update loop stops while detached, hidden by an ancestor, window-hidden, paused or released, and restarts when attached/visible/resumed again. Existing playing/buffering 250ms and paused 1000ms rates are unchanged; callbacks are removed before restarting to avoid duplicate loops.
- Panel detachment and hiding cancel the host's collapse transition, including released/settling gestures. Native header abort remains responsible for its own touch-interception ownership.
- No feed/navigation, video captions, layout, provider, service, playback owner or polling frequency changes. Independently implemented; no new upstream code/assets.

## Validation
- Exact Android source `1a771ca1c24d193d3bf96e3b2977e287bf89814b`; [build 53081142278](https://github.com/ZahidIUBAT/zTube/actions/runs/53081142278) passed **1,569 tests / 0 failures / 0 errors / 1 skipped**.
- Five added native tests cover detach/reattach, release non-revival, ancestor visibility and paused non-revival, duplicate-loop prevention, window hiding/showing, detach after header release and parent-hide cancellation.
- Signing, APK inventory and runtime audit passed. Foundation `53081142265` and live recognition `53081142259` passed. Local 37 Python checks pass; runtime audit: 224 mobile Java / 267 XML. ZIP CRC and mobile XML parse checks pass.
- Initial native attempts exposed a fixture precondition: the synthetic Robolectric window remained `GONE` even with `visible()`. The final fixture asserts attachment, models the platform AttachInfo window-visibility update and dispatches native visibility callbacks. Production visibility guards were retained; tests do not bypass them. This is synthetic View lifecycle coverage, **not real-device window/task/codec validation**.
- Only panel implementation, two native test files and version/hold metadata differ from held81. No layout/resource/feed/Activity/transition implementation changes. No new render inspection or visual parity claim: prior UI evidence remains held81.

## Signed test artifact and identity
- [ARM64 test APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/53081142278/artifacts/18377528726). Actions artifact only, **not a published release**.
- Source ZIP: 5,897,178 bytes; SHA-256 `43992386eba2a0200611583e5900ae800c083dce240689b1e76788cbe0db54bf`.
- APK: 48,589,211 bytes; SHA-256 `cbab73b3a5ad2abf7181f2ceb87a6d5c5023460bbd99b6cc7e4e9f4f0c276a60`.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` matches the existing baseline.

## Limits
Real-phone background/task restoration, gesture feel, Android window/inset/rotation behaviour, Bluetooth, accessibility and codec ownership remain unverified. Exact Metrolist shared-shape/artwork/physics parity remains incomplete. Shuffle/overflow/content swipe exclusions and V3 downgrade limits remain unchanged. Publication remains held.
