# YouTube Music foundation — engineering checkpoint, not a shipped section

Independent Java implementation for zTube's clarified music-only product. No upstream GPL source is copied. Dependency-free so the data/state boundary can be tested without Android, network access or account credentials.

Implemented:
- Immutable, explicitly typed music entities; playable IDs validated.
- Strict adapters for decoded `musicResponsiveListItemRenderer` and `musicTwoRowItemRenderer` objects. Only explicit ATV/OMV watch types or album/artist/playlist page types are accepted. No title heuristics, recursive endpoint hunting, podcast/generic-video fallback or assumption that browse origin proves a track is music.
- Read-only WEB_REMIX request specifications for home/explore/library/liked songs/search/browse continuation. Client version is injected, not invented. Fixed music origin; this is not a network client.
- Account-generation tickets, including same-account re-login invalidation, and stale/duplicate/cancelled callback rejection.
- Bounded shelf/page traversal retaining shelf titles, explicit continuation routes, unsupported-response distinction and provider error rejection.
- Owner-thread account coordinator invalidates responses before cancellation and clears the music queue/private-cache adapter.
- Music-owned bounded queue with immutable snapshots and revision-guarded navigation; regular video state is not referenced.

Run with JDK 11+:

```sh
./music-foundation/test.sh
```

## Deliberately not wired yet

The app still uses release 1.17.68. This source is tracked outside the distribution ZIP until its integration is ready; it is not reachable UI and does not claim a new user-facing feature. No account calls, automatic credential reuse or remote mutations occur.

Transport/authentication, bounded JSON decoding, broader page/renderer coverage, real provider fixtures, per-account cache implementation, Android integration, music pages/player, and library mutations are still required. The repository rejects stale delivery; the account coordinator cancels registered work when the selected account changes. UI adapters must register/unregister request handles and use that coordinator for every account change. Request specs and synthetic renderer contracts are not live endpoint certification. Unsupported renderer types are omitted conservatively; catalog coverage is not complete.

A transport must bind authorization to the captured account ticket, refuse credential forwarding/redirects, bound response sizes and timeouts, report HTTP/session failures, and deliver on the UI state owner's thread. All account changes must go through the eventual coordinator, which clears music state/cache and cancels owned requests. No mutation API is exposed before supported authentication and server readback are proven.
