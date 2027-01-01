# 1.17.81 — Music header drag candidate (held)

Published v75 is unchanged; PR remains open. This candidate is not approved for publication.

## Implemented, awaiting validation
- Header-only downward drag with a visible drag handle in the expanded Music player. Existing chevron and lyrics-expand taps remain native buttons. Artwork/lyrics/seek/content regions have no new gesture listener, and horizontal swipes do not change tracks.
- Drag progress delegates to the existing Music transition. Distance or a downward flick can commit; short/reversed gestures return. No new player, queue, timer, provider or service.
- Cancellation on ACTION_CANCEL, additional pointers, focus/visibility loss, rebuild, pause, release and configuration changes. Back during an active header gesture cancels it rather than closing playback. Interrupted settle animations cannot run their old dock callback later.
- Original feed/navigation, normal-video controls/captions and the v80 mini-bar geometry remain unchanged.

## Verification status
Local source/archive checks, Android compilation, comprehensive native tests and native visual review are pending. New tests exercise native button/gesture dispatch, rejection/cancellation policies, panel teardown, actual Activity transition ownership and an intermediate Music-panel/mini-bar capture.

## Limits
Synthetic/native tests are not real-phone gesture, predictive Back, Activity/task/codec, rotation/inset/IME, TalkBack or Bluetooth/background validation. This is an independently implemented header gesture over the existing slide/fade, not a full Metrolist shared-shape/physics clone. Body-wide/artwork/lyrics track-switch swipes, shuffle and More/overflow remain excluded. Existing provider/artwork, V3 downgrade and earlier device-QA gaps remain open.
