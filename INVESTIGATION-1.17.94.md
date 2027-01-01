# Remaining multiple-image transition report — v1.17.94 candidate

The user reports multiple images behind the player during minimize/maximize after the 1.17.93 release. The supplied player screenshot is the same filename/image as the prior report; it does not identify the installed version. Version confirmation was requested. The separate services screenshot shows the playback service and a Chromium sandbox service, not evidence of two playback engines. Do not sum/interpret the service-row memory numbers as an established leak or use Stop All Services as a fix.

## Remaining source gaps

1. **Cancelled expansion could leave its frozen host card visible.** v93 correctly invalidates the old expansion's frame-fold callbacks when Back reverses it, but the pending host fold was then left behind. That retains a stationary mini card beneath the moving player throughout the reverse minimize. Candidate folds that pending card before starting or reversing the minimize trajectory.
2. **Outgoing endpoint remained visible during task reorder.** Once the host submitted its card, the playback window kept drawing its frozen endpoint until onStop. Even with one engine and one texture, two independently rendered copies could coexist across translucent windows during Android's reorder interval. Candidate retires the outgoing container and waits for its frame-commit/draw gate before reordering the ready host. Changing visibility and launching in the same callback is not proof that the outgoing window has submitted that state. Stale/paused/non-owning callbacks cannot hide the current player. Stop-time geometry cleanup also preserves retirement: it must not make the outgoing full watch page visible again while Android can still composite its surface. Ordinary resume/explicit reset reveals the current player normally. The existing bounded host-ready draw fallback is retained; on OEMs suppressing paused-window draws it can still produce a short blank interval, which requires device verification.
3. **Video endpoint was guessed in the player's coordinate space.** The video minimize used player-window height and fixed DP/nav assumptions; it did not use the destination host's actual anchor/insets. Candidate resolves the video rectangle from the host parent/navigation anchor and converts it via existing screen-coordinate transform mapping. Saved video dimensions are used even when a paused host is still laid out as a Music bar. RTL end anchoring is respected. Too-narrow hosts use the existing fallback instead of resizing only the outgoing side. No shared texture replacement, second decoder, media-buffer change or global cache flush is introduced.

## Validation pending

Native tests added for outgoing-copy retirement before reorder; stale/paused ready rejection; folding a frozen host after interrupted expansion and Back reversal; exact video endpoint under safe insets, paused Music layout and RTL. Source/fixture checks continue to use the minimal historical baselines from repository cleanup. These tests verify ownership and geometry policies, not the actual phone compositor or complete flicker elimination.

Candidate is held from publication until Android build/regression validation and review complete. Current stable release remains v1.17.93. Private attachments are not copied into the repository or source archive.

## Validation of the held candidate

- Source commit: `0dff3966ed45e34263a884a889a2badb1c31d7c5`.
- CI run: https://github.com/ZahidIUBAT/zTube/actions/runs/53171501195 — successful signed ARM64 build, signing identity/content checks and runtime audit.
- Mobile/shared native regression report: 1,719 tests, zero failures, zero errors, one skipped. This includes the new handoff, interrupted transition, geometry and stop-time retirement coverage.
- Local Python support suite: 67 passing tests.
- Candidate remains held (signed APK is a workflow artifact); latest public release remains 1.17.93. Automated native tests do not establish that an OEM compositor displays no residual frames on a physical phone. The frame gate retains its bounded fallback and can still produce a brief blank interval when paused-window draws are suppressed.

## Follow-up: three privately supplied screen recordings

Reviewed all three MP4 streams locally (despite their `.txt` extensions), then sampled transition intervals at roughly 70 ms spacing. Durations: 10.194 s, 9.163 s and 9.028 s. Recordings and extracted frames remain ignored/private and are not included in the archive or repository. Installed build is not visible in the reviewed footage, so this is not evidence that held 1.17.94 has been exercised.

Visual observations, times relative to each recording:

- Clip 1, approximately 7.66–8.29 s: several old rounded card positions coexist in individual decoded frames while the leading card continues toward the bottom-right. Older positions remain visible across successive frames, not merely as an artifact of a contact sheet. Earlier transitions also show black/gray card copies and a washed-out watch page. The final browse/mini view recovers.
- Clip 2 (Music), approximately 4.89–5.17 s: full artwork disappears/reappears faintly while multiple smaller artwork copies and sheet remnants coexist. Around 5.80–6.09 s, the mini preview appears over a black background before the full panel returns; artwork is temporarily absent/faint again. This cannot be explained exclusively by video texture/decoder ownership.
- Clip 3, approximately 2.79–3.21 s: full-size video disappears before a dark moving card appears, with several dark positions visible before browse returns. Approximately 6.66–7.29 s: repeated old video-card positions form a trail while the front card moves and later displays a newer video frame. Settled browse/mini view subsequently recovers.

Interpretation: investigate mid-morph window opacity, transparent-region/damage handling and shared drawable invalidation as well as endpoint ownership. Multiple visible positions do NOT establish multiple live playback engines. The outgoing-frame handoff changes address endpoint overlap but do not, by themselves, establish a fix for trails that accumulate during movement.

Source lead, not a confirmed device root cause: `WatchBackdropDrawable.getOpacity()` explicitly stays TRANSLUCENT because the code already documents opaque-window trails. However `applyMusicSystemBarColors`, dark portrait video and light landscape video install ordinary opaque `ColorDrawable` decor backgrounds through `setBackgroundColor`. The shared window-format contract needs consistent enforcement and native coverage across these branches, including theme/palette/orientation updates. Even the light portrait custom backdrop path needs device validation: the recordings alone do not identify their exact source build, effective surface format or renderer damage state. Do not turn the observation into a proven opacity diagnosis or a new fixed-release claim without further work.


## Final rendering follow-up and audit

The initial handoff-only candidate and its 1,719-test validation above are superseded by the rendering/artwork/rebuild follow-up. See [AUDIT-1.17.94.md](AUDIT-1.17.94.md) for the complete findings, corrected regressions and limits. Final tested source `f78942b2eaf7eb41663f0f40ff60de86193c48a0`, CI [53176913368](https://github.com/ZahidIUBAT/zTube/actions/runs/53176913368): signed build and 1,735 Android/shared tests successful, zero failures/errors, one skipped; 70 local support checks successful. Candidate remains held pending physical-device visual acceptance; public 1.17.93 is unchanged.
