# 1.17.89 — Combined Music artwork/control/queue/timer pass (held)

This is a larger combined implementation pass, not a claim of completed Metrolist parity. Publication remains held.

## Implementation
- Expanded artwork uses a cache-only 48dp thumbnail request matching mini-player Glide dimensions/crop/config while the larger image loads. Glide owns resource lifetime; no static bitmap cache, bitmap copying or raw reference handoff. Cache eviction/misses retain normal placeholders/fetches.
- Music controls use native pressed-state scale feedback, without touch interception or elevated-button shadows. Main panel, mini transport, queue actions, timer actions and repeat advanced control adapted.
- Queue uses compact thumbnail/track rows and one expandable upcoming-item editor instead of three permanent actions per row. Existing revision/index/original-object/current/history guards remain; hidden action controls cannot mutate. A visible, attached, active-owner-only 1Hz reconcile refreshes on identity changes, not on every tick. Original Playlist ownership/capacity unchanged.
- Dedicated Music timer management sheet replaces the generic AlertDialog. Native labelled duration fields, pending end-of-song selection, supported finish/fade/default controls, active countdown, replace/cancel actions. End-of-song does not imply unsupported fade/finish behaviour. Timer actions require the exact resumed Music management-sheet owner; engine/storage unchanged.

## Validation
Pending Android build, regressions and combined visual review. No device/phone motion, cache-hit timing, full lifecycle/provider/audio-session or inset/IME validation yet. Original feed/navigation, normal-video captions/downloads and playback owner preserved. Clock-time/end-of-playlist/shuffle modes are not introduced.
