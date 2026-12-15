# zTube 1.17.69 — native YouTube Music engineering preview

> **Withdrawn as a recommended build after phone feedback.** The standalone Music screen failed to load and violated the intended app-navigation boundary. Do not treat this as a successful Music implementation. See [1.17.70 navigation recovery](RELEASE-1.17.70.md). The automation results below are historical and do not certify device/provider usability.

**Status: signed native preview released; automated checks passed. Not the complete requested Music product.**

[Download ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.69/zTube-1.17.69-arm64-v8a.apk). Open the existing **Music** destination (You → Music, or the optional Music navbar entry), not the regular video player gear. Published as a prerelease; stable latest remains 1.17.68.

This preview is a substantial native integration after the isolated foundation checkpoint. It must not be described as full Metrolist parity or verified YouTube Music account sync. The user authorized implementation without further confirmation; no additional approval is required to continue.

## Implemented paths

- Existing Music destination opens a separate native Music Activity instead of the ordinary video grid.
- Music Home, Explore, Library and Liked songs request paths, music search and provider-typed album/artist/playlist detail navigation.
- RecyclerView music rows retain shelf headings, entity types, metadata/artwork and explicit continuation actions. Only explicit supported music entity types are accepted; unknown pages report an error instead of falling back to ordinary video results.
- Music-only playback service and queue, separate from the video Playlist/presenter. A selected music track resolves through the existing format service and uses an actual direct AAC audio stream, not a playing video hidden behind artwork. No workaround for unavailable streams/Premium restrictions is supplied.
- Music mini-player, artwork/lyrics player panel, seek/time, Previous/Play-Pause/Next, repeat-one, queue selection/append and stop.
- Foreground media notification and music media session; notification transport actions address the music service. Audio becoming noisy pauses through Media3. Audio focus is enabled for music; regular-video play paths pause music, and music play pauses a docked video player.
- Music-first lyric display with larger lines, current-line emphasis, tap-to-seek and Follow. Existing lookup/import/export/timing controls remain in a separate Lyrics options sheet. Automatic LRCLIB lookup remains conservative and uses the existing user preference/cache; no timings or matches are invented.
- The old manual Music overlay entry and saved-state restore are removed from the ordinary video player. Native captions, video lyric access, existing Like/download and video queue/timer controls are retained.

## Account and network boundary

- Explicit fixed `https://music.youtube.com` origin; redirects disabled. Read-only requests only.
- Music homepage bootstrap obtains the client version instead of bundling an invented version. Consent/unsupported bootstrap responses fail explicitly.
- The existing selected account's short-lived Bearer header is obtained in memory through the existing sign-in service. Only Authorization and branded page-ID headers are copied; no cookies/refresh tokens are read, exported or persisted by this client. This is an attempted OAuth-compatible path, **not proof that TV-device OAuth supports every WEB_REMIX endpoint**.
- Account generation invalidates stale responses; the UI cancels owned work, clears rows/history and rebuilds its provider when identity changes. The playback service clears its queue/stops audio on account change. Account state is checked periodically while active and before response delivery; this is not an atomic cross-service account transaction.
- UTF-8 response limits, JSON depth/node checks, strict renderer classification and artwork host validation. Parser/request fixtures are synthetic unless explicitly stated otherwise.
- No remote playlist mutation is exposed. Local music queue actions are not labeled account playlist edits.

## Still missing / not certified

- Live authenticated YouTube Music catalog/library/account identity and OAuth compatibility have not been verified from this sandbox. Its allowed outbound hosts do not include YouTube/YouTube Music. A page that the parser does not understand is reported, not fabricated.
- Complete renderer/layout coverage, catalog category filters, album/artist library management, account playlist creation/edit/delete/reordering, like/unlike server readback and full two-way sync remain unfinished. Generic/UGC music types and podcasts are conservatively omitted.
- The initial pages use native recycled rows with artwork rather than the final rich carousel/grid presentation. This is not visually equivalent to the full Metrolist app.
- Full music download management, sleep timer integration, persistent music queue restoration, shuffle/radio/autoplay and local saved-queue UI integration are not added in this preview. Existing regular-video features are unchanged apart from removing the manual music overlay and adding playback arbitration hooks.
- No phone/emulator visual, audio, notification, background restriction, PiP/handoff or large-font/inset certification has occurred. Widget/parser tests are not substitutes.
- Audio URLs can be unavailable/expired or require additional provider behavior. The service reports an explicit retry error; automatic signed-URL recovery is not yet added. No bandwidth/battery benchmark is claimed.

## Validation

- [Full signed Android build 49369194496, attempt 2](https://github.com/ZahidIUBAT/zTube/actions/runs/49369194496): **passed**, including signing certificate/pin verification, APK-content audit, runtime-surface audit and full mobile/shared regressions.
- **1,668 tests total: 1,667 passed, one skipped, zero failures/errors**. Includes 12 new Android/Robolectric catalog/transport/JSON/style tests. The obsolete overlay's 14 widget tests were intentionally removed with that widget; the net test count is two lower than 1.17.68, not a relaxed test gate.
- [Canonical core contracts 49369194456](https://github.com/ZahidIUBAT/zTube/actions/runs/49369194456): **passed**, including Java 11-target compilation with warnings-as-errors and byte equality between the canonical core and the Android archive.
- [Live Shazam fixture 49369194450](https://github.com/ZahidIUBAT/zTube/actions/runs/49369194450): **passed**; 1,349/1,349 independent fingerprint agreement and matching track 482734446. This is not a microphone/device test.
- Local checks: 234 Java / 272 XML runtime-surface audit; nine release-tooling tests; XML/string-reference validation; syntax parsing of all new/modified Java; archive CRC/version/workflow/core-copy consistency.
- Android attempt 1 failed on Maven HTTP 429 before compilation. The unchanged-source retry passed. Earlier source builds were cancelled when audit corrections superseded them; none published an obsolete preview.

The 12 new tests cover bounded/escaped/malformed JSON, pre-DOM nesting refusal, fixed music origin and explicit synthetic OAuth headers, 401 session failures, unsupported responses without fallback, bootstrap version discovery/failure, signed-out private-page gating, non-playable shelf headings, compact action styling and thumbnail host restrictions. They do **not** certify the new service's audible/background behavior, UI appearance, live account compatibility, lyrics alignment or video/music handoff.

## Build identity

- Final application source commit: `bbd7d3056579ebdd41a37f1b2b56ff70ca599048`.
- Version: `1.17.69` / code `11769`.
- APK: 48,647,813 bytes; SHA-256 `31f9ec69dbede2e21a3b1fae077c27a6efe3ac5d13f17c6ce27ad4ded4c80086`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin both match.
- Source archive: 5,919,126 bytes / 1,504 entries; SHA-256 `1fd0f4f130cc9c388a820a1658eff908aa6c81b7efcc8788573a0634eb3da7ef`.
- GitHub release verified public and **prerelease=true**; stable `releases/latest` verified as `v1.17.68` after publication.

## Device acceptance checks

1. Music navigation from You and optional navbar; Back returns to unchanged ordinary browsing, including after rotation.
2. Signed-out Home/search; Library sign-in gate; selected account library actually corresponds to the intended YouTube Music account. Unsupported account/API responses remain explicit.
3. Open album/artist/playlist, follow continuations, search while a previous request is delayed; never mix stale rows or route regular videos into music playback.
4. Select a music song, background/lock phone, use notification/headset actions, unplug headphones and switch to regular video playback. At most one audible owner; each queue stays separate.
5. Music seek, queue append/select, end-of-queue and repeat-one; cancel loading by pausing or starting video; delayed stream resolution must not start music afterward.
6. Artwork/Lyrics switch, plain/timed/no-match/imported lyrics and Follow after manual scroll; no cropped controls with short screens/landscape/large fonts.
7. Account switch/sign-out during browsing and format resolution; no old-account rows or resumed old track. Check notification clears when the queue stops.
8. Existing captions, Like/download-on-like, normal-video queue/timer, themes/Pure Black and navbar-only continuous swipes still work.
