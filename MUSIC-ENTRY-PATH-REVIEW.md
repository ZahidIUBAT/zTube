# Music presentation entry-path review

## Scope
Follow-up to the held v1.17.76 timer/lyrics/download stage. This is a source review plus targeted regression coverage, not complete device validation or a claim that every nested route retains Music presentation.

## Change
`Video` retains a small UNKNOWN / VIDEO / MUSIC presentation-origin value when explicitly assigned a group. The group itself stays weakly referenced. Both `Video.from(Video)` and lightweight `copy()` preserve the value. A live group wins over the snapshot; explicit reparenting or clearing a group updates it. No title, author, category, artwork or `fromQueue` flag classifies a video as Music. No global video-ID registry or persisted origin is introduced.

`MusicPlayerPolicy` consults this explicit origin. Only UNKNOWN same-ID retries can fall back to the active presentation. A regular-video origin overrides active Music even for the same ID and even after its weak group is collected.

## Paths inspected
| Path | Finding / boundary |
|---|---|
| Existing Music browse row | `BrowsePresenter` supplies a Music section to `VideoGroup`; feed and browse implementation unchanged. |
| Direct item open | `VideoActionPresenter.apply` passes the existing `Video` to `PlaybackPresenter.openVideo`; origin stays attached to that item. |
| Playback next/previous | `VideoLoaderController.openVideoInt` passes the selected item to the existing controller. New test exercises actual `Playlist` next/previous through mixed Music/regular items after deterministic weak-group collection. |
| Video copies | Both copy implementations preserve explicit origin even when the original browse group is gone. Covered directly. |
| Related / autoplay | Explicit regular groups opt out; a different bare item does not inherit Music. Bare `nextMediaItem` construction is not proof of Music origin and remains conservative. No recommendation-based song guessing added. |
| Mini-player | `MiniPlayerBridge.getVideo()` returns the active Activity's current `Video`; no new playback owner or independent classifier added. Source inspection only, not lifecycle/device integration proof. |
| Nested channel/playlist browse | Channel presenters construct new groups from returned media. An outer Music card is not blanket authority to label all nested videos Music. End-to-end nested Music-specific propagation remains pending. |
| Playlist first-item shortcut | `VideoActionPresenter.startFistPlaylistItem` constructs a bare item from returned media; it does not carry verified Music provenance. Remains conservative/pending rather than inheriting the whole session. |
| External string-ID open | `PlaybackPresenter.openVideo(String,...)` constructs a bare item. A fresh policy starts in regular-video presentation. Distinguishing an explicit new same-ID external open from an internal bare same-ID retry remains pending; existing retry retention is unchanged. |
| Process restoration / downloads | This snapshot is not serialized. No cross-process or download-origin retention claim is made. |

## Tests and limits
Seven added deterministic native-policy regressions cover collected groups, both copy paths, regular same-ID overrides, mixed-item transitions, real Playlist next/previous, reparenting, bare queue flags and explicit context clearing. Tests clear WeakReference directly rather than relying on nondeterministic garbage collection. Full suite result is tracked in MUSIC-WORK-STATUS.md.

No Activity lifecycle, live YouTube captions, phone queue interaction, nested network responses, process death or signed-in action validation was performed here. The existing normal-video CC routing tests remain mandatory. v1.17.76 remains held.
