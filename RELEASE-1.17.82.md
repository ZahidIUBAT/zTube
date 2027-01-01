# v1.17.82 — Music visibility and attachment lifecycle (HELD)

Based on immutable held81. Published v75 remains unchanged; PR stays open.

## Scope
- Existing Music UI update loop stops while detached, hidden by an ancestor, window-hidden, paused or released, and restarts when attached/visible/resumed again. Existing playing/buffering 250ms and paused 1000ms rates are unchanged; callbacks are removed before restarting to avoid duplicate loops.
- Panel detachment and hiding cancel the host's collapse transition, including released/settling gestures. Native header abort remains responsible for its own touch-interception ownership.
- No feed/navigation, video captions, layout, provider, service, playback owner or polling frequency changes. Independently implemented; no new upstream code/assets.

## Validation
Pending Android compilation and native regressions. Four new tests cover detach/reattach, release non-revival, ancestor visibility and no updates while paused, duplicate-loop prevention, detach after header release and parent-hide cancellation. Existing local 37 Python checks and runtime audit (224 mobile Java / 267 XML) pass. These are not real-device lifecycle/codec/task or animation-timing tests. No new visual claim: UI layout remains held81.

## Limits
Real-phone background/task restoration, gesture feel, Android window/inset/rotation behaviour, Bluetooth, accessibility and codec ownership remain unverified. Exact Metrolist shared-shape/artwork/physics parity remains incomplete. Shuffle/overflow/content swipe exclusions and V3 downgrade limits remain unchanged. Publication remains held.
