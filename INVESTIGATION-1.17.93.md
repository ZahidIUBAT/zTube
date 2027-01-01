# 1.17.93 — phone-report investigation and corrections

## Scope and status

Follow-up to the private 1.17.92 phone report: audio first, then video; unexpected Music-to-video presentation changes; missing manual updater; screenshots showing ghosted Music cards and multiple video images. These are separate findings, not evidence of simultaneous audible playback.

The published 1.17.92 archive is unchanged. The final 1.17.93 source archive removes RELEASE_HOLD after held Android validation succeeded. It includes the targeted source corrections below. Their source-level reproduction does not establish that every screenshot artifact is eliminated. No new phone acceptance has been run.

## Confirmed updater cause and correction

The personal release uses `zTubePersonalBuild`. This disables `IN_APP_UPDATES`, correctly keeping the inherited automatic updater off. However, the bottom Settings manual zTube release-check row was also conditional on that automatic-update flag. As a result the intended manual entry point was hidden in the actual personal release.

The candidate introduces a separate `MANUAL_RELEASE_CHECK` BuildConfig flag. Personal releases keep manual checks visible, without enabling the inherited automatic updater. F-Droid builds keep both entry points disabled. The existing dialog checks zTube releases; downloading still opens the system browser. This is not a newly implemented embedded APK downloader/installer.

Local regression coverage checks the two independent flags and the Settings row wiring. All 65 local Python checks pass. This is source-level coverage, not Android compilation or phone validation.

## New report analysis

The report identifies version 1.17.92, API 36, and 299478 ms elapsed. It records 12807 app-window frames, 41 over budget, no severe frames, and 964 callback losses. Duplicate callbacks excluded: 12771. These are resumed app-window observations, not display FPS or evidence that pixel flicker is absent.

Samples, in the report's KiB units:

| Metric | First | Maximum | Maximum elapsed ms | Last |
| --- | ---: | ---: | ---: | ---: |
| Process PSS | 379216 | 810582 | 223681 | 451057 |
| Java heap | 136214 | 248190 | 272570 | 56352 |
| Native heap | 71996 | 280406 | 283348 | 177137 |

CPU peaks at 196.30 percent of one core at 223681 ms; last sample is 37.42 percent. ART allocated bytes rise from 309290728 to 1085894256; freed bytes rise from 169806696 to 1028189688; GC count rises from 2 to 15, cumulative GC time from 97 to 1075 ms, blocking GC count from 0 to 7. Counters are process-lifetime values; their deltas do not prove an allocation source or a retained-object leak.

Memory falls after peaks, but substantial native/process memory remains at the end. Session duration and interaction sequence differ from the previous recording, so a lower peak alone does not establish improvement. Do not globally flush caches, force GC, replace the shared session texture or alter buffering based on these samples.

The screenshots visibly contain multiple video/card images and faded underlying controls. Timing summaries do not resolve their origin. The recording contains repeated Music transition markers and a separate central player-cycling interval without those markers, consistent with the user's audio-then-video description.

## Additional source findings and candidate corrections

### Music provenance lost during queue rendering

`appendPlaybackQueueIfNeeded` builds `VideoGroup.from(queue)` and only then assigns `TYPE_PLAYBACK_QUEUE`. `from(list)` reparents items whose weak browse group was collected. Previously an untyped list wrapper (type -1) was classified as regular VIDEO, overwriting the per-item Music snapshot. Even after the wrapper's type became PLAYBACK_QUEUE, the live group still classified it as VIDEO. Thus rendering an ordinary queue could alter subsequent playback presentation. Candidate treats generic list and queue wrappers as origin-neutral, preserving each item's Music/video provenance. Explicit Home/Search reparenting still wins, and mixed queues do not globally become Music.

### Provider-next loses audio presentation

Provider `/next` fallback constructs a new Video from a MediaItem without browse origin. Both the regular next fallback and the delayed metadata-sync continuation took this path. A new bare ID is deliberately not Music in the presentation policy. Candidate marks only these provider-generated continuations with the current Music origin. Explicit related-card taps and mixed queue entries keep their own per-item origin; title/artist strings are not classifiers.

### Delayed transition callbacks outlive ownership

Posted opening callbacks and frame-gated expansion/folding callbacks were not uniformly bound to a resumed transition. A paused-then-resumed window could accept an old callback; `onStop` was relied on for geometry cleanup even though a translucent window may pause without stopping. Candidate assigns a generation to each transition, invalidates it on reset/pause, cancels interrupted animators without invoking their end action, and checks generation plus resumed ownership before opening/folding/reordering. Resume starts from restored geometry. The completed minimize endpoint is kept during host handoff rather than resetting visibly on pause.

### Task launch inconsistency

Mini expansion used the live owner's in-task reorder only below API 30; modern versions returned to ViewManager's app-context NEW_TASK player exception. Fresh phone player launches had the same exception left over from system-PiP task handling, although the current phone player no longer supports system PiP. Candidate reorders the active owner on all versions and opts this phone build into foreground-task player launching; legacy non-opt-in clients retain the previous behavior. This removes an affinity-based launch path that can select the wrong task. Actual Android window-stack behavior still needs device verification.

### Paused mini host can animate below the expanding player

Further review found the detail-host entry callback was posted without cancellation identity. `onHostPause` detached its texture but did not cancel its spatial entry animation, so the retained frozen card could keep moving underneath the translucent expanding player. In addition, `sync` reset X and scale but not the entry's Y translation. The candidate now invalidates pending host entries on pause/fold/close/new sync, stops entry/control animators on pause, and clears both axes on resync. Expansion bounds now include the actual entry scale instead of combining a transformed origin with an unscaled width/height. Added tests explicitly drain captured callbacks after pause and after a superseding sync.

The old comment attributing transform artifacts to a 1.5–3 second asynchronous GL release is not an established cause. AOSP TextureView detachment destroys its hardware layer and RenderProxy's detachSurfaceTexture uses runSync. No shared-surface replacement or forced release has been added.

### Back during opening took the real-finish fallback

`handleBack` only recognized an idle full-size player or predictive-back preview as minimizable. A Back press while the opening animator was running fell through to presenter `onFinish` and Activity `finish`, rather than minimizing the live session. A Back press before the posted open could also start a conflicting gesture. Candidate reverses an in-flight opening from its current geometry, invalidates an unpresented queued opening, and keeps an already-completed handoff single-shot. Predictive-back state is cleared on reset. Native tests exercise Back before the opening post and during an active opening animator without finishing playback.

## Validation

- Local Python guards: 65 passing; runtime surface audit: 235 Java / 268 XML.
- Added Android regression cases for weak-group queue wrapping, mixed origins, provider autoplay versus explicit taps, all-version owner reorder flags, cancellation of queued opens, 100 cancelled openings, and interrupted animation end-action suppression.
- Queued-open fixtures capture and explicitly execute the actual posted callbacks after invalidation; they do not rely on a detached View silently never running its posts.
- First held Android CI run 53165842694 succeeded: 1700 tests / 0 failures / 0 errors / 1 skip. Final held run 53167351680 on source 4256ac678855674520d6811cac6b44789d7dfea7 succeeded: 1709 tests / 0 failures / 0 errors / 1 skip, including host-entry and Back-interruption tests. Signing/inventory/runtime audit passed. Intermediate held runs 53167033229 and 53167168117 were cancelled before publication to include the later review findings. Stable latest remained 1.17.92 throughout held validation. Final publication build 53168441426 on source 240a133a8382ae8c6e93401b23cc7b91bd488e41 also passed 1709 tests / zero failures/errors / one skip. Stable/latest 1.17.93 is published and its asset digest matches the public build identity. See RELEASE-1.17.93.md.
- No phone/GPU/compositor validation available here. Do not claim complete pixel-flicker elimination or fixed RAM/CPU peaks from local tests.

Private diagnostics and screenshots remain local; none are included in the source archive or this repository. Only aggregate measurements are recorded here.
