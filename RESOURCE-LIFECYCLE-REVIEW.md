# Playback resource-lifecycle comparison and zTube follow-up

## Conclusion
The screenshots do not demonstrate a leak or establish a RAM/battery ranking. The safe optimization found in zTube is redundant UI scheduling, not a proven unnecessary playback service or Chromium process. Held v1.17.77 removes covered watch-page progress work and reduces paused Music-panel polling. No measured MB or battery saving is claimed.

## Evidence and pinned sources
- User screenshots: 1-wave 195.55 MB / playback service; zTube 200.62 MB / playback service plus Chromium sandbox; Music fork 350.55 MB / music service, additional service and Chromium sandbox.
- These are single observations from a third-party monitor, with no confirmed common playback state, cache state, screen state or memory metric. Rows may refer to shared process memory: do not sum every service row. Screenshots do not establish CPU use, wake locks, private memory, leaks or battery drain.
- zTube baseline: held v1.17.76 source at `cd51e343bab83c6c3316c63f26048d9b091c32c2` (session branch). The initially stale local checkout was fast-forwarded to that existing branch before editing. Previously delivered v76 source/build preserved.
- 1-wave: `44147fc9cec83af2872e7136ba09d487ac8a257c`, [PlayService.kt](https://github.com/xskysharma/1-wave/blob/44147fc9cec83af2872e7136ba09d487ac8a257c/android/src/main/kotlin/PlayService.kt).
- Metrolist fork: `5f6f5a4026477417737edb90af2220c52c4ac79a`, [MusicService.kt](https://github.com/ZahidIUBAT/Metrolist/blob/5f6f5a4026477417737edb90af2220c52c4ac79a/androidApp/src/main/kotlin/com/metrolist/android/playback/MusicService.kt).
- Both comparison repositories declare GPL-3.0. This is a targeted lifecycle comparison, not a complete repository review. No upstream implementation/assets were copied. Current repository heads are not proven to match the installed APKs in the screenshots.

## Playback lifecycle comparison
| Area | 1-wave | zTube | Metrolist fork |
|---|---|---|---|
| Playback service | MediaLibraryService with a session and forwarding player interface | Foreground/bound Service reuses the Activity-owned ExoPlayer; it does not create a second playback engine | Music service owns playback initialization, MediaSession and player lifecycle |
| Start policy inspected | TV override returns START_NOT_STICKY; phone delegates to Media3 superclass | START_NOT_STICKY | START_NOT_STICKY with guarded foreground initialization |
| Destruction inspected | Cancels button job; removes/releases session, releases its player interface, clears application service reference | Removes player listener, deactivates/releases MediaSession, clears notification player, invalidates artwork callbacks and clears Glide target | Cancels service scopes, unregisters callbacks/observer, detaches sync playback and releases session/player; final history/podcast checkpoint handling |
| Task removal | Paused phone path calls application hush; active playback policy differs | Lifetime is coordinated by Activity/mini-player and notification cancellation, not a copied task-removal policy | Task removal saves state and delegates lifetime decisions to observers/Media3 |
| Interpretation | Fewer listed services is not proof of lower total resource use | Existing teardown already addresses several obvious retention risks | More responsibilities and process/service entries require measurement, not blind removal |

Scope deliberately excludes changing authentication, token generation, attestation or request security behaviour. Chromium may be used by multiple app features. Its exact owner, active requests and retained renderer cannot be established from the screenshot; this change neither kills Chromium nor changes WebView/security-related lifetimes. No conclusion that the sandbox is unnecessary is made.

## Confirmed zTube scheduling finding
MusicPlayerPanel is an opaque presentation with its own seek/status update loop. Previously, ordinary Activity progress/line loops did not check Music presentation. When scheduled, they could continue updating the covered watch-page controls alongside the Music panel. This is redundant view work, not a demonstrated duplicate decoder or playback engine.

### Held v1.17.77 change
1. `startProgressUpdates` cancels pending ordinary loops and declines to schedule them in Music mode.
2. Both ordinary tick callbacks check Music mode, so already-queued callbacks cannot continue rescheduling covered updates.
3. A presentation transition calls the scheduling entry point: enable Music cancels covered loops; return to video restores ordinary progress updates, subject to the existing stopped-window guard.
4. Music-panel polling remains 250 ms while playing or buffering, and becomes 1000 ms while paused. This reduces its nominal paused scheduling rate from four polls/second to one. Actions still render immediately; external paused-state changes can take up to one second to display.
5. Existing resume logic removes any previous callback before posting a new one; pause/release remove callbacks. Native regression tests exercise these properties.

Unchanged: playback-service start/stop, player ownership, background audio, caption routing, feed/navigation, queue, active timer scheduling, lyrics follow loop, network/security behaviour, audio focus and system volume. No global WebView pause, process kill, forced GC, cache eviction or foreground-service removal was added.

## Validation
- Local archive contract suite: **30 checks passed**.
- Retired runtime-surface audit passed (217 mobile Java files / 267 mobile resource XML files).
- Native panel regression added for paused scheduling, playing cadence, repeated resume without duplicate callbacks and no polling after pause. Archive guard checks hidden-loop cancellation, callback guards and the video-return restart hook.
- Full Android CI: source `6a869aa32698b861803f7f6579dd7fc6b2a22914`, run `52514196293`: **1477 tests, zero failures/errors, one skipped**. Build/signature/inventory/runtime gates passed. Foundation `52514196208` and independent recognition smoke `52514196200` passed. All 267 mobile resource XML files parsed. No layout/resources/service code changed, so no new visual-layout claim is made.
- Built CI APK SHA-256: `a58e7143fc3e837335cf4bedcd51c48e18e96f6566237687e240e56092bf1982`; signer matches pinned baseline. CI artifact only; not a published stable v77 release.
- Archive source SHA-256: `8cfc0f050728de89f1cb8dc5991da4bb74c78074a885e3fca923597dcf54f79e`.
- Source-level scheduling assertions are not an Activity transition/device integration test. No phone/PSS/CPU/battery measurement performed.

## Controlled device verification still required
Use one app at a time, identical audio content/quality, volume, network, screen state and device temperature. Repeat each case at least three times; do not compare warmed caches to cold starts.

1. Cold start; record after idle stabilizes.
2. Play the same stream for five minutes, screen on.
3. Continue for five minutes with screen off.
4. Pause for five minutes; test media-notification resume.
5. Expand/collapse mini-player repeatedly; in zTube switch Music → ordinary video → Music and check progress resumes without duplicated loops.
6. Close playback normally; observe which processes remain and whether CPU settles. Do not force-stop and then call that normal lifecycle behaviour.
7. Repeat with offline playback to separate network overhead; test captions, sleep fade/end, Bluetooth/headset and interruption recovery.

Capture process-specific `dumpsys meminfo`, CPU/thread traces and a Perfetto/battery trace where available. Track total PSS and private dirty consistently across all related PIDs, alongside glitches/rebuffering and wake-lock duration. A retained but idle renderer is not equivalent to an actively spinning renderer. Check foreground-service behaviour on the user's Android version before changing lifetime policy.

## Remaining resource-review work
- Actual allocation/PSS and renderer ownership profiling on the phone; no memory leak diagnosed here.
- Broader Activity/service integration and background-resume testing on Android 12–15+ and OEM restrictions.
- Audit ownership of asynchronous playlist-edit subscriptions in MobilePlaybackService separately: current source uses nested subscriptions without service-scoped disposables. This is a retention-risk candidate, not proof of a permanent leak, and no cancellation change is made here because in-flight user mutations need defined completion semantics.
- Retained artwork/cache sizing and playback-service lifetime changes only after measurement; do not trade reliable background playback for a lower service count.

RELEASE_HOLD remains. No APK publication or PR merge is claimed by this review.
