# Dedicated music view — source review and approval proposal

**Superseded scope:** after trying 1.17.68 on a phone, the user requested a complete YouTube Music section/account integration and separate regular video experience. The earlier player-only approval is not approval of a complete music product. See [revised implementation plan](MUSIC-SECTION-IMPLEMENTATION-PLAN.md).

Status: **approved by the user; first native implementation delivered in 1.17.68**. See [release notes and implementation limits](RELEASE-1.17.68.md). At the review/approval stage no playback implementation, APK or tracked source ZIP was changed. The retained HTML/images are illustrative design artifacts, not Android screenshots or a working player.

## Review method

Inspected pinned GitHub repository metadata, licenses and representative player/control/thumbnail/lyrics/queue source files through GitHub's API. This is a focused source-layout/interaction review, not a line-by-line security audit, build, installed-app comparison or claim that upstream providers currently work. Current repository branches can differ substantially from familiar screenshots. In particular, the reviewed Metrolist revision uses a multiplatform `shared` source tree; observations below refer to that actual revision, not an assumed older Android layout.

## Clients reviewed and useful patterns

| Client / pinned revision | Source observations | Recommendation for zTube |
|---|---|---|
| [Metrolist](https://github.com/MetrolistGroup/Metrolist/tree/585c28bf6beb9a6933e3f53ebd94a63e1ff69dd7) | Large player composition separates artwork/video presentation, lyrics visibility, queue panels and timer actions; fullscreen has split content layouts. Lyrics source distinguishes synchronized follow behavior, manual scrolling and seeking. | Clear content modes and lyric-follow state, plus landscape adaptation. Do not bring over its broad theme/animation/settings machinery. |
| [InnerTune](https://github.com/z-huang/InnerTune/tree/bfba5ecb16795cfc93ecce73d94ca583bcec917c) | Prominent central play/pause/replay, timeline and transport controls. Portrait stacks artwork above controls; landscape places artwork beside controls. Artwork, lyrics and errors have separate visible states. Queue provides lyrics and timer affordances. | Best starting point for a calm, readable hierarchy and persistent controls. Retain zTube's real error/loading state rather than showing decorative artwork over failures. |
| [OuterTune](https://github.com/OuterTune/OuterTune/tree/1b91406d758a95271e53c44ddfd9ce88b50a904e) | Separate portrait/landscape composables and adaptive control sizes. Optional swipe-to-skip artwork behavior and lyrics-on-thumbnail interaction. | Responsive sizing, not a fixed screenshot layout. Do **not** adopt page/artwork swipes: user navigation gestures must remain navbar-only. |
| [RiMusic](https://github.com/fast4x/RiMusic/tree/9d1fdbfc115021c0555c4c1b8a2d7f06faad846f) | Multiple Essential/Modern player/control styles, thumbnail presentation options, lyrics, queue and background effects. Repository was marked archived at review. | Useful breadth of reference; avoid style proliferation, rotating covers and visualizer-heavy scope for the first zTube view. |
| [ViMusic](https://github.com/vfsfitvnm/ViMusic/tree/6e83b8b83da13b0c275702a0d6d5bff78e24c07a) | Compact modular controls/thumbnail/lyrics/queue composition; landscape artwork/control split. Thumbnail tap reveals lyrics; long-press exposes stats. Repository was marked archived at review. | Minimalism and lyric access, but keep explicit labeled controls rather than making essential functions depend on hidden gestures. |
| [Harmony Music](https://github.com/anandnet/Harmony-Music/tree/99d750fd521ded1f0555468fa8686ca6ef0466d1) | Flutter standard player separates portrait and landscape compositions, album-art/lyrics content and controls. Its gesture-player alternative is separate from the standard presentation. | Size artwork/content independently from controls; choose predictable explicit interaction for zTube, not a new gesture language. |

### Direct source anchors

- Metrolist: [PlayerScreen.kt](https://github.com/MetrolistGroup/Metrolist/blob/585c28bf6beb9a6933e3f53ebd94a63e1ff69dd7/shared/src/commonMain/kotlin/com/metrolist/shared/ui/player/PlayerScreen.kt), [FullscreenPlayer.kt](https://github.com/MetrolistGroup/Metrolist/blob/585c28bf6beb9a6933e3f53ebd94a63e1ff69dd7/shared/src/commonMain/kotlin/com/metrolist/shared/ui/player/FullscreenPlayer.kt), [LyricsView.kt](https://github.com/MetrolistGroup/Metrolist/blob/585c28bf6beb9a6933e3f53ebd94a63e1ff69dd7/shared/src/commonMain/kotlin/com/metrolist/shared/ui/components/lyrics/LyricsView.kt), [QueueScreen.kt](https://github.com/MetrolistGroup/Metrolist/blob/585c28bf6beb9a6933e3f53ebd94a63e1ff69dd7/shared/src/commonMain/kotlin/com/metrolist/shared/ui/player/QueueScreen.kt).
- InnerTune: [Player.kt](https://github.com/z-huang/InnerTune/blob/bfba5ecb16795cfc93ecce73d94ca583bcec917c/app/src/main/java/com/zionhuang/music/ui/player/Player.kt#L310-L443), [Thumbnail.kt](https://github.com/z-huang/InnerTune/blob/bfba5ecb16795cfc93ecce73d94ca583bcec917c/app/src/main/java/com/zionhuang/music/ui/player/Thumbnail.kt#L36-L110), [Queue.kt](https://github.com/z-huang/InnerTune/blob/bfba5ecb16795cfc93ecce73d94ca583bcec917c/app/src/main/java/com/zionhuang/music/ui/player/Queue.kt#L131-L225).
- OuterTune: [Player.kt](https://github.com/OuterTune/OuterTune/blob/1b91406d758a95271e53c44ddfd9ce88b50a904e/app/src/main/java/com/dd3boh/outertune/ui/player/Player.kt#L247-L550), [PlayerScreen.kt](https://github.com/OuterTune/OuterTune/blob/1b91406d758a95271e53c44ddfd9ce88b50a904e/app/src/main/java/com/dd3boh/outertune/ui/screens/PlayerScreen.kt).
- RiMusic: [Player.kt](https://github.com/fast4x/RiMusic/blob/9d1fdbfc115021c0555c4c1b8a2d7f06faad846f/composeApp/src/androidMain/kotlin/it/fast4x/rimusic/ui/screens/player/Player.kt), [Controls.kt](https://github.com/fast4x/RiMusic/blob/9d1fdbfc115021c0555c4c1b8a2d7f06faad846f/composeApp/src/androidMain/kotlin/it/fast4x/rimusic/ui/screens/player/Controls.kt).
- ViMusic: [Player.kt](https://github.com/vfsfitvnm/ViMusic/blob/6e83b8b83da13b0c275702a0d6d5bff78e24c07a/app/src/main/kotlin/it/vfsfitvnm/vimusic/ui/screens/player/Player.kt#L240-L343), [Thumbnail.kt](https://github.com/vfsfitvnm/ViMusic/blob/6e83b8b83da13b0c275702a0d6d5bff78e24c07a/app/src/main/kotlin/it/vfsfitvnm/vimusic/ui/screens/player/Thumbnail.kt#L123-L146).
- Harmony Music: [standard_player.dart](https://github.com/anandnet/Harmony-Music/blob/99d750fd521ded1f0555468fa8686ca6ef0466d1/lib/ui/player/components/standard_player.dart#L85-L176), [gesture_player.dart](https://github.com/anandnet/Harmony-Music/blob/99d750fd521ded1f0555468fa8686ca6ef0466d1/lib/ui/player/components/gesture_player.dart).

## License boundary

All six reviewed repositories declare GPLv3 licenses in their root license files; repository metadata also identifies GPL-3.0. These are design/behavior references, **not permission to paste their implementation into zTube's current distribution under its existing licensing**. Proposed work is independently written in zTube's current Java/XML/Media3 architecture with original styling/assets. No Kotlin/Compose/Flutter UI, icons, artwork, provider code or branding is being copied. Any future code reuse would need a separate license-compatibility decision.

## Recommended zTube direction: “artwork-first, lyrics-one-tap”

### Portrait

1. Keep Android status bar. A small Music / Video switch **inside player content**, not a restored global topbar.
2. Two explicit content tabs: **Artwork** and **Lyrics**. No content-page or artwork swipe navigation.
3. Large squircle artwork area. Real square artwork, when available, fits naturally; rectangular YouTube thumbnails are contained rather than stretched/cropped. Unknown artwork uses a neutral original placeholder. Do not invent album/artist metadata.
4. Title up to two lines; artist if reliable, otherwise channel/uploader. Full text can be available through existing details rather than endless scrolling by default.
5. Seek control with elapsed/remaining time, using the existing player's seek behavior. Unknown/live duration gets a truthful live/unknown state, not a fabricated progress percentage.
6. One evenly spaced row: **Like · Previous · large Play/Pause/Replay · Next · Repeat**. Like retains existing download-on-like behavior. Repeat opens the existing mode picker rather than introducing incompatible three-state semantics.
7. Secondary squircle actions: **Queue · Timer · More**. More retains existing track tools. Queue uses the existing local queue tooling/saved queues rather than another queue engine. Timer shows its actual active mode.
8. Existing bottom navigation remains unchanged. No extra/lower navbar strip or new Home/Music tab is proposed.

### Lyrics

Replace the large artwork region with a compact track header and spacious lyrics viewport; keep seek/transport/actions reachable. Reuse saved/imported lyric preference, conservative auto lookup, provider disclosure/off switch, playback timing, touch pause and explicit **Follow playback**. Timed lines may seek using existing guards; untimed lyrics must not pretend to synchronize. Loading/no-match/error/import states must be visible. No fabricated word-level karaoke timings, AI alignment or new lyrics provider.

The prototype's text/highlight is a static original example, **not a working timed renderer**. Its Follow button changes only demo state. Real implementation requires factoring reusable lyric content/state from the current sheet rather than duplicating caches/requests.

### Landscape / small screens

Artwork or lyrics on the left, metadata/timeline/transport/actions on the right. Height-aware artwork cap and scrollable content; never shrink essential touch targets to fit a fixed poster. Large-font/short-screen fallback can scroll metadata/content while keeping transport reachable. The browser prototype illustrates the split but is not evidence of Android inset/font-scale measurement correctness.

### Playback and video boundary

Music/Video switches presentation around the same player/session/queue. No forced recognition of videos as music, no engine recreation as a design goal, no guaranteed audio-only network reduction and no new media session. Merely hiding the video surface must not be assumed to stop video downloading/decoding. A production implementation must carefully handle surface ownership, renderer routing, PiP, notification playback, switching during loading/error, orientation and engine recreation.

**Recommended initial entry:** explicit per-player-session Music/Video toggle. Remembering a global default or automatic classification should be a later user choice, not silently enabled. On leaving the player, existing mini-player/background rules remain authoritative; no new mini-player replacement in the first batch.

## Deliberately out of first version

Visualizers, rotating/animated covers, artwork swipe-to-skip, new EQ, translated/word-by-word lyrics, new recommendation/library system, provider rewrite, navigation redesign, multiple selectable player skins and automatic music classification.

## Approved scope

The user approved this direction before implementation:

1. **Artwork-first layout**, with contained rectangular thumbnail fallback and restrained theme-based background (no mandatory artwork blur).
2. **Artwork / Lyrics tabs**, persistent controls, Queue/Timer actions; no new swipe gestures or bottom navigation changes.
3. **Manual Music / Video switching**, same playback engine/session and existing track tools, initially per session rather than automatic/global default.

Prototype: `design/music-view-proposal.html`. Its theme, content-tab, queue-overlay, transport-demo and landscape buttons are interactive; all song/artwork/lyrics content is illustrative. It makes no network requests and plays no audio. The first independent native implementation is documented in RELEASE-1.17.68.md; the prototype itself is not shipped as an Android/WebView player.
