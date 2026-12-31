# 1.17.79 — held mini-player candidate

Publication is held. Published 1.17.75 is unchanged.

## Candidate changes
- Selectively adapt NewTube v1.17.2 session-texture ownership and released-texture recovery; reuse the existing playback Activity on Android 10 and earlier when expanding.
- Add a Music-only compact artwork/title/artist presentation inside the existing 180 × 102 dp mini-card. Inherits the expanded Music player's artwork-derived palette, play/pause state and progress. Expansion, close and swipe delegate to the existing host; no second engine/session/queue or refresh timer.
- Keep normal-video card layout, morph geometry, caption routing, feed and navigation unchanged. Music mini playback does not hold the host screen awake.
- This is an incremental compact card, **not** a full-width Metrolist mini bar or full transition parity. Those require coordinated geometry/inset work.

## Verification status
Local navigation/player/cleanup guards pass; the Browse boundary now accepts only a checked-in exact mini-card patch against the hash-verified held78 baseline, rather than allowing arbitrary Browse changes. Android compilation, native synthetic renders and full unit tests are pending CI. Real-phone restoration, rotation, swipe, accessibility, Bluetooth/background and transition QA have not been performed.

## Provenance
Surface fixes selectively adapted from MIT-licensed NewTube v1.17.2, pinned a262b710b780e89da5b9a75f4a541cb3875aa30a (surface 964c91be19; mini restoration 023cf5186c). Existing project attribution retained. The compact Music view is independently implemented; no Metrolist code/assets copied.
