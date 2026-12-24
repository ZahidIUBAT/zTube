# Music lyrics controller — v1.17.74

## Reference and boundary
The supplied Metrolist screenshots and the pinned reference review set (`585c28bf6beb9a6933e3f53ebd94a63e1ff69dd7`) guide the presentation and behaviour. Relevant references: `LyricsView.kt`, `LyricsLineSync.kt`, `LyricsListIndexing.kt`, `LyricsOffsetEditor.kt` and the scroll/position helpers. The Java implementation is independent; no upstream code or assets are copied. This is not a claim of word-for-word review or complete feature/pixel parity.

Home, Music feed, Search, Downloads, You and their navigation remain unchanged. Lyrics use the existing playback position/seek callbacks, not a new player or provider engine.

## Implemented behaviour
- Embedded lyrics retain transport, seek, track metadata and miniature artwork. Ordinary lyrics management remains available through Lyrics options.
- Line-synchronized LRC highlighting, centered follow target and distance-based inactive-line fading. Constant text size avoids layout jumps on each active-line change. Empty timed rows display a musical gap rather than retaining the preceding words as active.
- Dragging/flinging suppresses programmatic scrolling. Follow playback resumes immediately; otherwise follow resumes five seconds after manual scrolling stops. Programmatic scrolling does not itself suppress follow.
- Tap-to-seek uses the saved offset, clamps to the current duration and rejects unknown duration, plain text and stale track identity.
- Plain lyrics remain fully readable without fabricated highlighting or word timings.
- Local UTF-8 LRC/text import, bounded per-track cache, source attribution, deletion and persistent ±0.5-second timing adjustments/reset reuse the existing storage system.
- Automatic LRCLIB matching sends title/artist only and can be disabled. A unique title/artist/duration match is required. A unique synced result is preferred; a unique plain-text result is a fallback. Ambiguous matches are not automatically chosen. Manual search/selection is available when metadata does not match.
- Distinct loading, waiting-for-duration, empty, unmatched, failed, timed and plain states; explicit retry after failure.
- Lookup generations and immutable request track IDs reject late results, old selections and stale deletion confirmations. Hidden/detached views stop polling and reject network callbacks; returning visible views can restart pending lookup.

## Validation
Deterministic tests use fake search callbacks and a direct cache executor, not live provider data. Coverage includes cache-to-view highlighting and gaps; plain-text no-seek behaviour; offset and duration guards; track changes; lookup failure/retry; stale results; hide/resume and detach; actual ListView follow callbacks; stale deletion; and native synthetic captures of both lyrics alone and lyrics inside the real Music player.

Provider availability, real-phone gestures/cutouts, authenticated playback and universal song coverage cannot be certified by these tests. Word-level karaoke, translation/romanization providers and the entire Metrolist lyrics editor/sharing system are not implemented or claimed.

Final run/source, counts, render review and release identity are recorded in `RELEASE-1.17.74.md` when validation completes.

## Completed release checks
Full stable v1.17.74 published from `cf289636dcbc33ec4d8ae7b17e24d21b166b62e3`, run `49674689745`: **1433 tests, zero failures/errors, one skipped**. All six published-source native captures match the reviewed render bytes. API confirms v1.17.74 is latest stable, not a prerelease. See the release document for verified APK/signing identity. Real-device/provider limitations above remain unchanged.
