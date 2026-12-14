# YouTube Music core — shared with the native Android preview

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

## Android integration

The canonical Java files above are copied byte-for-byte into `smarttubetv/src/stmobile/java/com/newtube/music/` inside the 1.17.69 source archive. `verify-android-copy.py` checks identity in CI. The native adapter in `com.newtube.mobile.music.catalog` implements bounded JSON conversion, fixed-origin read transport, existing-account header acquisition, native music pages, a separate music playback service/queue, and a music-first lyrics view. See [preview implementation and explicit limits](../RELEASE-1.17.69.md).

The pure-Java contracts are not live provider/authentication certification. The Android transport attempts existing selected-account OAuth only to the fixed music origin and refuses redirects; no refresh tokens/cookies are extracted or persisted. Full music library/write synchronization remains unfinished. No remote mutation API is exposed.

Read-only request specs include detail navigation and separate search/browse continuations. Strict typed renderer parsing now includes the exact music thumbnail play-overlay path, checking for conflicting primary IDs, and extracts artist names only from explicit artist browse links. Thumbnail URLs are restricted to HTTPS provider image hosts. Broader renderer/entity coverage and real sanitized provider fixtures are still needed.

A transport must bind authorization to the captured account ticket, refuse credential forwarding/redirects, bound response sizes and timeouts, report HTTP/session failures, and deliver on the UI state owner's thread. The Android screen uses the account coordinator to invalidate/cancel work and clear private UI state on identity change. The music service also clears playback on identity change; this is not an atomic cross-service transaction or instant cross-device sync.
