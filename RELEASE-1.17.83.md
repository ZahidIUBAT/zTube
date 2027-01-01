# v1.17.83 — responsive Music player and artwork callback hardening (HELD)

Based on immutable held82. Published v75 unchanged; PR remains open.

## Implemented scope
- Artwork/lyrics presentation uses the actual measured viewport and measured metadata/transport, rather than only screen-height estimates. Square artwork shrinks toward 120dp before requiring scroll; narrower-than-minimum viewports bound it by actual available width. Text/error overflow remains scrollable instead of forcing content to fit by shrinking text.
- Large-text/narrow layouts use a two-row footer, with font-aware cell heights. Metadata actions move to their own row for large fonts/constrained landscape panes, leaving more room for title/artist. All existing actions remain wired to the same owners.
- Primary transport displays its icon and text where both fit; at extreme width/font constraints it uses an icon with its native Button text retained as the label, not clipped visible text or a reduced font. Normal sizing restores icon+text.
- Embedded lyrics retain touch ownership inside their presentation region; the outer controls can still scroll when content overflows. No content/track swipe or new gesture recognizer is added.
- Artwork requests snapshot immutable id/URL and generation. Late callbacks from previous tracks, artwork URLs or rebuilt panels cannot apply their palette to a newer request. Existing local sampler and conservative provider policy remain unchanged.

## Verification status
Android build/native tests and visual review pending. Local 38 Python guards and runtime audit (224 mobile Java/267 XML) pass. Added native tests cover measured sizing, compact/large-font/footer/transport handling, scroll reachability, resize state preservation, lyrics-region interception, stale palette generations and URL changes. New synthetic fixtures target compact long metadata, 2x portrait text and 1.5x landscape text. These are not phone screenshots or real playback tests.

## Boundaries and limits
No feed, navigation, provider, playback owner, Activity transition, normal-video caption or mini-bar geometry changes. Independent implementation; no upstream code/assets added. This is responsive layout hardening, not exact Metrolist shared-shape/artwork/motion parity. Existing shuffle/overflow/content-swipe exclusions remain. Real-phone gestures/lifecycle/task/codec, window/inset/font/accessibility matrix, Bluetooth/background and V3 downgrade limits remain outstanding. Publication held.
