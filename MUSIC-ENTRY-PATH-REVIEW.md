# Music presentation entry-path review

## Scope
Follow-up to the held v1.17.76 timer/lyrics/download stage. This is a source review plus targeted regression coverage, not complete device validation or a claim that every nested route retains Music presentation.

## Change
`Video` retains a small UNKNOWN / VIDEO / MUSIC presentation-origin value when explicitly assigned a group. The group itself stays weakly referenced. Both `Video.from(Video)` and lightweight `copy()` preserve the value. A live content-origin group wins over the snapshot; explicit reparenting or clearing updates it. Downloads is a neutral storage container and preserves the snapshot. No title, author, category, artwork or `fromQueue` flag classifies a video as Music. No global video-ID registry is introduced. Held v76 now persists the explicit per-item origin in V3 Video records and direct-download registry entries; see MUSIC-1.17.76-AUDIT.md for migration limits.

`MusicPlayerPolicy` consults this explicit origin. Only UNKNOWN same-ID internal retries can fall back to the active presentation. Explicit PlaybackPresenter opens resolve UNKNOWN to VIDEO before entering playback. Direct-item actions resolve before checking the mini-player return shortcut. A regular-video origin overrides active Music even for the same ID and even after its weak group is collected.

## Paths inspected
| Path | Finding / boundary |
|---|---|
| Existing Music browse row | `BrowsePresenter` supplies a Music section to `VideoGroup`; feed and browse implementation unchanged. |
| Direct item open | `VideoActionPresenter.apply` passes the existing `Video` to `PlaybackPresenter.openVideo`; origin stays attached to that item. |
| Playback next/previous | `VideoLoaderController.openVideoInt` passes the selected item to the existing controller. New test exercises actual `Playlist` next/previous through mixed Music/regular items after deterministic weak-group collection. |
| Video copies | Both copy implementations preserve explicit origin even when the original browse group is gone. Covered directly. |
| Related / autoplay | Explicit regular groups opt out; a different bare item does not inherit Music. Bare `nextMediaItem` construction is not proof of Music origin and remains conservative. No recommendation-based song guessing added. |
| Mini-player | Return routing now compares tapped Music origin against the Activity's actual presentation as well as stream/playlist/local identity. Same-ID regular/Music mismatches reopen normally; same-context matches still expand without stream reopen. The actual presentation flag also handles a bare retry whose Video lacks origin. Route tests added; no device lifecycle proof. |
| Nested channel/playlist browse | Channel presenters construct new groups from returned media. An outer Music card is not blanket authority to label all nested videos Music. End-to-end nested Music-specific propagation remains pending. |
| Playlist first-item shortcut | `VideoActionPresenter.startFistPlaylistItem` now constructs a VideoGroup from the response and opens its first eligible item. The returned type supplies provenance; the outer card is not blanket authority. Existing group filtering applies. Returned Music/regular group-policy tests added; no live network validation. |
| External string-ID open | Both String and Video explicit opens resolve previously UNKNOWN origin to VIDEO before playback, so a same-ID external open cannot use the internal Music-retry fallback. Known Music origin is preserved. Native helper/policy regressions plus an archive wiring check cover this; no end-to-end deep-link Activity validation. |
| Process restoration / downloads | V3 Video serialization now saves normalized origin and reads V2/legacy data conservatively. Direct download enqueue/JSON/rebuilt cards carry explicit origin; Downloads is a neutral storage container. Old/recovered/automated and unclassified collection entries remain regular video. No full offline process-death/URI-grant guarantee. |

## Tests and limits
Seven added deterministic native-policy regressions cover collected groups, both copy paths, regular same-ID overrides, mixed-item transitions, real Playlist next/previous, reparenting, bare queue flags and explicit context clearing. Tests clear WeakReference directly rather than relying on nondeterministic garbage collection. Seven further native regressions cover explicit same-ID open versus retry, copied explicit origin, returned Music/regular playlist groups and mini-player presentation mismatches/matches. An archive wiring check verifies resolution precedes playback and return interception. Full suite results are tracked in MUSIC-WORK-STATUS.md.

No Activity lifecycle, live YouTube captions, phone queue interaction, nested network responses, process death or signed-in action validation was performed here. The existing normal-video CC routing tests remain mandatory. v1.17.76 remains held.

Restoration/download follow-up adds V3/V2/tag validation, Downloads-container and JSON/card tests, and audit regressions for audio/failure lookup and save-after-retry. Detailed cumulative findings are in MUSIC-1.17.76-AUDIT.md.
