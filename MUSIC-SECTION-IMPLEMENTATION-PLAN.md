## Latest scope — keep feed intact, adapt only the Music player UI

The user's current request supersedes the older whole-section redesign plan below: preserve the existing Music feed and all navigation, and adapt only the Metrolist-inspired player presentation. No standalone Music screen/service reactivation or provider/account rewrite. See [Music player review](MUSIC-PLAYER-UI-REVIEW.md) and [1.17.72 validation status](RELEASE-1.17.72.md). Earlier entries below are historical, not the scope of this iteration.

## 1.17.71 follow-up — video player cleanup shipped

Signed [1.17.71](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.71) removes the requested player tools and More submenu, promotes native Repeat/Playback queue, and preserves menu-only feature implementations. Home/Search/Downloads/You/Music navigation remains as recovered in 1.17.70; browse source changes only remove the obsolete PiP restore import/call. The standalone Music Activity/service remain disabled and the Music redesign is still unfinished. [Release scope and verification](RELEASE-1.17.71.md): CI passed 1,377 tests plus one skip; no phone UI certification.

# Dedicated YouTube Music section — revised product scope

## User correction after 1.17.69 phone failure — authoritative boundary

**Home, Search, Downloads and You remain unchanged. The regular video player stays simple and separate. Only the existing Music section receives the Metrolist-style experience.** The user rejected the standalone replacement/navigation takeover; do not ask for further confirmation.

Signed 1.17.70 recovery is released (build 49440261738 attempt 2 passed; 1,667 tests passed / one skipped / zero failures/errors; three navigation-boundary checks passed). This is a recovery, not completion: restore the browse shell byte-for-byte to its pre-preview version, disable standalone Music Activity/service, and keep the obsolete regular-video Music overlay removed. The original Music feed is temporarily restored. The 1.17.69 preview is withdrawn as a recommended build. See [navigation recovery notes](RELEASE-1.17.70.md). Prior implementation entries below are historical, not proof of a working or approved product.


Status: **signed native implementation preview released (1.17.69); complete section/account-sync parity still unfinished**. This supersedes the limited player-presentation scope of 1.17.68. The user clarified after phone screenshots that they want a complete Metrolist-style music section, connected to their YouTube Music account, while ordinary video pages/player remain separate and simple.

## Concrete findings from the current source

- `MobileBrowseActivity` and `NavBarPrefs` already have a Music destination/optional bottom-bar entry. `BrowsePresenter` maps `MediaGroup.TYPE_MUSIC` to `ContentService.getMusicObserve()`.
- At the pinned MediaServiceCore revision `52fecea0b697987739813cc747148671bed3f49e`, `YouTubeContentService.getMusicObserve()` checks sign-in, emits a liked-music row and then music browse rows.
- `BrowseService2.getMusic()` calls `getBrowseRowsTV(...)`. Its liked-music path tries a TV continuation and then a WEB browse fallback. This is **not evidence of a complete WEB_REMIX/YouTube Music library implementation or Metrolist-equivalent synchronization**.
- The exposed `SignInService` supports selected accounts and account-change listeners, with an activation-code sign-in flow. A selected YouTube account is not proof that the same credentials authorize the required YouTube Music catalog/library/mutation endpoints.
- `Video.belongsToMusic()` / `TYPE_MUSIC` describe browse/group origin. They must not be treated as a reliable catalog-wide music classifier, nor should title keywords, uploader names, lyric text or a manual mode switch decide membership.
- The 1.17.68 Music UI is an overlay inside `MobilePlaybackActivity`, with the same video Playlist/presenter and an embedded LyricsSheet. This is the wrong product boundary for the clarified request. Existing lyric/cache code may be reusable, but the overlay is not the target architecture.

Source evidence (pinned, representative):

- [YouTubeContentService.getMusicObserve](https://github.com/aleixrodriala/MediaServiceCore/blob/52fecea0b697987739813cc747148671bed3f49e/youtubeapi/src/main/java/com/liskovsoft/youtubeapi/service/YouTubeContentService.java#L374-L382)
- [BrowseService2 music and liked-music routes](https://github.com/aleixrodriala/MediaServiceCore/blob/52fecea0b697987739813cc747148671bed3f49e/youtubeapi/src/main/java/com/liskovsoft/youtubeapi/browse/v2/BrowseService2.kt#L231-L268)
- [SignInService](https://github.com/aleixrodriala/MediaServiceCore/blob/52fecea0b697987739813cc747148671bed3f49e/mediaserviceinterfaces/src/main/java/com/liskovsoft/mediaserviceinterfaces/SignInService.java)

This is source review, not a live authenticated YouTube Music test. No user's account credentials were read, requested or transmitted. No remote playlist mutation was performed.

## Target product boundary

### Regular video

- Restore the regular watch page/player to its prior simple video-focused role; the new music product must not be a global mode available for arbitrary regular videos.
- Do not remove separately requested video features such as captions, notes, existing queue tools, Like/download behavior or sleep timer without an explicit request.
- Ordinary video browsing, search, history, playback state and navbar-only swipe behavior remain intact.

### Music destination

Reuse the existing Music navigation destination rather than adding duplicate navbars or silently remapping physical swipe direction. Inside it:

1. **Home**: authenticated YouTube Music recommendations/shelves, continuation and refresh states.
2. **Explore**: actual music catalog releases/charts/moods when supported, not ordinary YouTube trending renamed Music.
3. **Music search**: song/artist/album/playlist/music-video entity types; no silently mixed regular-video search.
4. **Library**: account-backed playlists, liked songs, albums and artists supported by the authenticated music service. Local downloads/saved queues are clearly separate from account library data.
5. **Detail pages**: album, artist, playlist; correct entity IDs, ordered tracks, pagination and server ownership/edit permissions.
6. **Dedicated music player and mini-player**: artwork-first layout based on the approved visual direction, concise metadata, native transport/queue/lyrics, not the full video-sheet header embedded as the primary music experience.
7. **Lyrics**: spacious current-line presentation, explicit Follow, timed/plain/loading/no-match/error states and existing safe import/lookup controls behind an options affordance. No invented synchronization.

The current scope is musical content from YouTube Music, including songs and music videos that the music service exposes—not arbitrary YouTube uploads, podcasts, or inferred music based on titles. Exact supported item types must come from provider response models. Unknown/unsupported types need an explicit refusal/state, not a fallback to generic YouTube search results.

## Provider/authentication proof before feature claims

First validate these independently, with bounded sanitized fixtures and live checks only through an explicitly authorized in-app account flow:

| Capability | Current claim allowed | Required evidence |
|---|---|---|
| Existing account identity | App has selected YouTube accounts | Music endpoint identity/profile matches the intended selected account |
| Music home/search/catalog | Generic music/liked routes exist | Genuine music-service endpoints, typed entities, continuation/error behavior |
| Read music library/liked songs | Not certified | Correct account-backed lists, pagination and refresh after remote changes |
| Like/unlike | Existing regular-video rating exists | Music library changes appear server-side; failures roll back local optimism |
| Playlist add/remove/reorder/create/rename/delete | Not certified for Music | Explicit supported mutations, ownership checks and post-mutation readback |
| Album/artist library actions | Not certified | Supported entity-specific operations and correct reflected server state |
| Account switching | Existing callback exists | Cancel old requests, isolate caches and forbid cross-account response/mutation leakage |
| Sign-out/session expiry | Existing app flow exists | Clear music private state and explicit reauthentication; no fake successful sync |

Reuse the app's existing account only if it supports the music endpoints safely. Otherwise require a clearly explained supported in-app YouTube Music sign-in flow; never silently convert, scrape or forward credentials, ask for cookies/tokens/passwords in chat, or pretend TV-device auth and music web auth are interchangeable.

“Sync” must mean reading server state and successfully applying supported user-requested writes, with refresh/readback. It does not automatically mean instant background two-way synchronization, shared downloaded files, identical recommendations, or cross-app queue/position mirroring. Unsupported operations remain explicitly unsupported until implemented/tested. Never label local-only playlists or saved queues as synchronized account playlists.

## Playback isolation without competing audio systems

- Introduce typed music entities, music navigation and a music queue/state owner; do not route all music content through the general video Playlist singleton by default.
- Keep regular video and music UI/queue/navigation state separate. Explicitly define handoff behavior, notification actions and returning to each section.
- Reuse low-level playback infrastructure where safe, but one active audio owner/media session at a time. A second competing foreground player is not a requirement for product separation.
- Opening a regular video must not show the music UI; opening a provider-confirmed music item must route to the music player. Do not change a regular video's classification merely because the user enters a Music page.
- Decide renderer/audio-track routing based on actual supported music playback behavior, not an opaque cover over a decoding video. No audio-only bandwidth/battery claim until measured/verified.
- Preserve native PiP/background/notification correctness and the existing sign-in/player behavior. Handoff/engine recreation must have integration tests and phone checks, not only widget-construction tests.

## Work sequence / release gates

1. **Provider and account foundation**: map actual catalog/read/mutation/auth support; typed models, account scoping, sanitized parser fixtures, failure/cancellation tests. No fake Home/Library placeholders backed by generic video rows.
2. **Music pages and account reads**: Home/Explore/Search/Library/detail screens, loading/error/continuation states. The user subsequently authorized implementation without further confirmation. The earlier player mockup approval is not visual certification of these native pages.
3. **Music playback isolation**: dedicated queue/player/mini-player UI, explicit single-session handoff and ordinary video restoration. Prove no inappropriate cross-routing.
4. **Account mutations**: likes and supported playlist/library actions, ownership/confirmation rules, failure rollback and server readback. Do not claim complete account parity based on reads alone.
5. **Integrated lyrics and polish**: usable music-first lyric layout and provider-safe matching, not a settings-heavy embedded video sheet. Artwork/metadata fallbacks, touch targets, theme/inset/large-font/landscape audit.
6. **End-to-end release audit**: signed build, full old/new regressions, account-switch and unavailable-content paths, device playback/PiP/notification checks, explicit remaining limits. Partial engineering checkpoints must be labeled partial; no “complete Music section” release until acceptance criteria are actually met.

## Scope not silently included

No promise of full Metrolist source parity, proprietary Premium entitlement bypass, guaranteed access to unavailable media, a new backend account service, copying GPL implementation into the existing license, syncing local lyrics/notes/queues to Google, or a music title-keyword classifier. Upstream services can change; authentication/provider limitations must be reported rather than hidden.

## Foundation implementation checkpoint

Implemented under [`music-foundation/`](music-foundation/README.md), independently of the Android distribution archive:

- Typed immutable music entities and playable-ID validation.
- Explicit WEB_REMIX read-request specifications with injected client version and separate browse/search continuation routes; no network/authentication claims.
- Strict responsive/two-row music-renderer parsing: explicit ATV/OMV types and album/artist/playlist page types only. Unknown types, generic videos and podcast episodes are not routed into playback.
- Bounded page/shelf traversal preserving shelf identity and continuation, distinguishing recognized empty pages from unsupported responses and rejecting provider errors.
- Account-generation ownership; stale, duplicate and cancelled repository deliveries are rejected. Account coordinator clears the music queue/private-cache adapter and cancels registered requests before the new account can use old state.
- A music-owned bounded queue with immutable snapshots and revision-checked navigation. No video singleton dependency or engine commands.

Validation: [Music foundation contracts, run 49365263377](https://github.com/ZahidIUBAT/zTube/actions/runs/49365263377) **passed**, compiling with Java 11 target and `-Xlint:all -Werror` and executing synthetic positive/negative parser, request, queue and account/cancellation contracts. Earlier initial foundation run 49365043944 also passed. These are not Android UI, authenticated provider, real response-fixture or audible playback tests. Local JDK compilation was unavailable (the downloaded runtime contains no javac), so compilation/execution was verified in CI instead.

The source is not yet wired to the app and deliberately does not trigger an APK release. Existing 1.17.68 behavior, including its earlier overlay, is unchanged at this checkpoint. Transport/auth, broader provider response coverage with real sanitized fixtures, music screens, account read/write verification and playback handoff remain to implement. No completion or sync-parity claim is justified yet.

## Current outcome

Discovery confirms that a Music entry and liked-music routes already exist, but **does not confirm complete YouTube Music account sync**. The next engineering gate is a genuine music provider/auth boundary and typed routing, not another incremental button on the 1.17.68 overlay. No new application version or release was made for this scope correction.

## Native integration checkpoint (1.17.69)

The foundation is now compiled into the Android source archive (canonical-copy CI guard added). Native Music Home/Explore/Library/Liked/search/detail pages, a bounded fixed-origin WEB_REMIX read transport, selected-account credential adapter, separate foreground audio service/music queue, media notification, music mini-player/player and music-first lyric panel are implemented. The obsolete regular-video Music overlay/widget is removed; video play paths include music-pause arbitration.

Read [1.17.69 implementation notes](RELEASE-1.17.69.md) before making any user-facing claims. Existing-account OAuth compatibility, live library correctness, stream playback, notification/handoff and native visuals have **not** been certified on a phone. Full library mutations/sync parity remain absent. A `MUSIC_PREVIEW` marker publishes only a prerelease without replacing stable latest. Validation outcome is recorded in the release notes when CI finishes.

Additional independent response-shape review: InnerTune at `bfba5ecb16795cfc93ecce73d94ca583bcec917c`, `innertube/.../models/{MusicResponsiveListItemRenderer,MusicTwoRowItemRenderer,NavigationEndpoint}.kt`. Used only to verify public response field paths; no GPL implementation/assets copied. The implementation remains independent Java in zTube's existing license.

Validation outcome: signed Android build [49369194496](https://github.com/ZahidIUBAT/zTube/actions/runs/49369194496) passed on unchanged attempt 2 after a Maven 429. 1,668 tests total / 1,667 passed / 1 skipped / zero failures/errors. Core contracts 49369194456 and Shazam fixture 49369194450 passed. Preview published without changing stable latest. See release notes for exact identities and unverified device/account boundaries. This is substantial integration, not completion of the full requested product.
