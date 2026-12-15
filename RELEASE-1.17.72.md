# zTube 1.17.72 — Music player UI only

**Scope:** existing Music feed/nav/data preserved; independently implemented Metrolist-inspired native artwork player presentation over the existing playback session. No standalone Music reactivation, provider replacement or account-sync claim.

See [detailed source/design review and exclusions](MUSIC-PLAYER-UI-REVIEW.md).

- Artwork-first layout, track details, seek/times, previous/play/next, Like, Download, Repeat, Lyrics, Playback queue and Sleep timer.
- Portrait/compact scrolling and wide two-pane presentation; light/dark palette; buffering/error visibility; live/unknown-duration seek guards; sparse metadata handling.
- Existing playback, account/rating, download, queue, lyrics, sleep and notification paths are reused. No second engine/service. The artwork presentation disables the unused video renderer reversibly.
- UI is scoped to explicit existing Music section/group provenance. Ordinary videos do not gain a manual Music toggle; sparse retries of the current track retain presentation. Contexts without explicit provenance are not guessed from titles.
- Home, Search, Downloads, You, Music feed, native mini player and regular video gear cleanup remain unchanged. No Shuffle/PiP/EQ/visualizer/rotating artwork or new content gestures.
- No GPL implementation or assets copied. Metrolist's Compose player cannot be literally dropped into this native View app; this is an independent adaptation, not pixel-identical import.

## Validation
Pending Android CI and native-render review. Local: 16 archive boundary/cleanup tests, Java syntax and XML/runtime audits passed. New Android tests exercise origin/state/seek/lifecycle/layout and capture synthetic light/dark portrait and wide renders. No phone/provider/account verification; do not describe this preview as perfect parity.
