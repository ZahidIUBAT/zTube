# v1.17.83 — responsive Music player and artwork callback hardening (HELD)

Based on immutable held82. Published v75 unchanged; PR remains open.

## Implemented scope
- Artwork/lyrics presentation uses the actual measured viewport and measured metadata/transport, rather than only screen-height estimates. Square artwork shrinks toward 120dp before requiring scroll; narrower-than-minimum viewports bound it by actual available width. Text/error overflow remains scrollable instead of forcing content to fit by shrinking text.
- Large-text/narrow layouts use a width-aware one/two-row footer, with font-aware cell heights. Metadata actions move to their own row for large fonts/constrained landscape panes, leaving more room for title/artist. All existing actions remain wired to the same owners.
- Primary transport displays its icon and text where both fit; at extreme width/font constraints it uses an icon with its native Button text retained as the label, not clipped visible text or a reduced font. Normal sizing restores icon+text.
- Embedded lyrics retain touch ownership inside their presentation region; the outer controls can still scroll when content overflows. No content/track swipe or new gesture recognizer is added.
- Same-track sparse metadata now survives size/theme/palette rebuilds through an immutable-string cache, cleared on track changes. No metadata inference or cross-track fallback is added.
- Artwork requests snapshot immutable id/URL and generation. Late callbacks from previous tracks, artwork URLs or rebuilt panels cannot apply their palette to a newer request. Existing local sampler and conservative provider policy remain unchanged.

## Verification
- Exact Android source: `8e2e8d7550e248bc0ba7b3a73c2a38f7c18e7311`.
- [Build 53085624381](https://github.com/ZahidIUBAT/zTube/actions/runs/53085624381): **1,581 tests / 0 failures / 0 errors / 1 skipped**, including 12 added native tests versus held82. Compilation, signing, APK inventory and runtime audit passed.
- Foundation `53085624347` and independent recognition smoke `53085624374` passed. Local **38 Python guards** pass; runtime surface **224 mobile Java / 267 XML**. ZIP CRC/all mobile resource XML parse checks and diff whitespace checks pass.
- Archive delta from immutable held82: six entries changed (two implementation files, two existing test files, version and hold metadata), no additions/deletions. Original feed/navigation, Activity, caption routing, mini geometry, transition implementation and resources remain byte-identical to held82. Existing boundary checks pass; one source guard now pins measured-layout and immutable callback invariants.

### New coverage
Measured square artwork shrink/growth; minimum-sized footer actions; 2× footer countdown/retry labels; 3× narrow primary icon fallback and ordinary-size restoration; width-aware footer thresholds; resize without playback commands or state loss; stale palette generations after rebuild/track/URL change; same-track sparse metadata preservation and new-track clearing; lyrics-region interception versus scrollable outer controls; long metadata/error reachability; 1.5× landscape transport fitting without scrolling.

### Findings corrected during review
1. Initial resize fixtures manually sized the panel while a pending attached Activity decor traversal restored its original size. The fixture now constrains real host child layout parameters as well as manual measurement. Production measurement was not replaced with test-only dimensions.
2. Landscape artwork could be vertically centred against taller controls and partly leave its viewport. Wide bodies are top-aligned; square sizing is bounded by measured viewport/width.
3. First large-text landscape review showed an unnecessary two-row footer hiding transport. Reflow now uses available per-cell width and text scale, keeping five controls in one row when space permits. One stale 1.3× threshold expectation was corrected; final native tests cover both sides of that width boundary.
4. The extreme-font fallback test now uses 3× text: the short English Play label genuinely fits at 2× in the tested width and must not be forced into icon-only presentation unnecessarily.
5. A rebuild previously reset view-bound metadata after sparse retries. Independent per-track strings preserve already-known metadata without retaining the host's mutable State object or carrying it across tracks.

## Native visual review
[Render transport 53086318709](https://github.com/ZahidIUBAT/zTube/actions/runs/53086318709) retrieved **24 synthetic fixtures from exact build 53085624381**. Twelve were freshly inspected and retained in `design/evidence-1.17.83/` with source/run identities and PNG hashes in `manifest.json`; the remaining twelve were not freshly visually reviewed at this stage.

| Reviewed fixture | Size / scale | Result and limitation |
| --- | --- | --- |
| Light/dark portrait | 360×800, 1× | Square fallback art, metadata, labelled transport and one-row footer. |
| Normal landscape | 800×360, 1× | Two panes; art/transport/footer fit. |
| Large-text landscape, top and transport | 800×360, 1.5× | All primary controls fit without scrolling; both captures show the same endpoint. |
| Large-text portrait, top and transport | 320×640, 2× | Larger title/artist and two-row footer; main content scrolls to transport. No forced font reduction. |
| Compact long metadata/error | 320×568, 1× | Deliberate two-line title ellipsis; artwork shrinks, error remains scroll-reachable below transport. |
| Embedded and expanded lyrics | 360×800, 1× | Existing lyrics content retained; restore/header/footer visible. |
| Early and later collapse phases | 360×800, 1× | Existing separated slide/fade phases retained; not shared-artwork continuity. |

[Portrait](design/evidence-1.17.83/music-player-portrait.png) · [Landscape 1.5×](design/evidence-1.17.83/music-player-wide-large-text.png) · [Portrait 2× top](design/evidence-1.17.83/music-player-large-text.png) · [Portrait 2× transport](design/evidence-1.17.83/music-player-large-text-transport.png) · [Embedded lyrics](design/evidence-1.17.83/music-player-lyrics-player.png).

These use synthetic metadata/state and fallback art, not authenticated/provider playback, loaded album art or phone screenshots. Font tests use SDK28 linear synthetic scaling, not every modern Android nonlinear font/inset combination. Very small windows beyond this tested matrix may still require further adaptation. This does not prove accessibility or universal translated-label fit.

## Signed test artifact and identity
- [ARM64 test APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/53085624381/artifacts/18380456343) — Actions artifact, **not a published GitHub Release**.
- Source ZIP: 5,900,396 bytes; SHA-256 `b286b2e01b659d842720f883e0e0599912639932543b0a47a9279f91a4c350dc`.
- APK: 48,605,599 bytes; SHA-256 `1c6c549d4dd2bd9b0f7fcfc37a85bc63f5963f9b9292e939a48ac767774793cd`.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` matches the existing baseline. No memory/battery/CPU savings are claimed.

## Boundaries and limits
No feed, navigation, provider, playback owner, Activity transition, normal-video caption or mini-bar geometry changes. Independent implementation; no upstream code/assets added. This is responsive layout hardening, not exact Metrolist shared-shape/artwork/motion parity. Existing shuffle/overflow/content-swipe exclusions remain. Real-phone gestures/lifecycle/task/codec, window/inset/font/accessibility matrix, Bluetooth/background and V3 downgrade limits remain outstanding. Publication held.
