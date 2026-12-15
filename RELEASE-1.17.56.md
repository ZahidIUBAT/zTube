# zTube 1.17.56 — on-video imported captions

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.56/zTube-1.17.56-arm64-v8a.apk) · [Release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.56)

## Major addition: imported captions over the video

The imported SRT/WebVTT feature now supports both an offline transcript **and on-video text display** using the existing playback engine.

1. Open **player gear → Transcript and sidecars** and import a UTF-8 SRT or WebVTT file for that video.
2. Open **player gear → Imported caption display** and turn Display on.
3. Choose Small/Medium/Large imported text and an optional timing adjustment.

Display defaults **off**. The explicit global switch, text size and timing adjustment persist across app restarts and apply to videos with a cached imported sidecar. Import alone does not silently enable on-video display. Removing a sidecar or visiting a video without one falls back to native captions, if selected.

### Playback behavior

- Text follows the current player position, including seeks forward/backward, pause/resume and speed changes.
- Cue starts are inclusive, ends exclusive; gaps and unavailable/not-ready player positions clear imported text.
- Simultaneous cues are combined into multiline plain text in document order. Rendering is bounded to eight overlapping cues / 16,384 UTF-16 code units. The transcript/export still contains the full imported document.
- Imported display temporarily suppresses only the native subtitle view's alpha while a cached imported document is active. It does not deselect native tracks or change native CC preferences. Turning display off, missing sidecars and view release restore the original alpha; native visibility/track selection still determine whether native captions appear.
- The separate overlay is a Media3 `SubtitleView`, not another media player, audio/video renderer, service or media session. No media source reload or online caption request is needed.
- The caption reader loads the per-video private cache on a background worker. Video ID/revision changes clear the old document immediately on the next display tick; stale worker completions are ignored using a load generation guard.
- Player positions are checked on the main event loop approximately every 100 ms. This is a bounded UI polling display, not sample-accurate embedded subtitle decoding. A video/state transition can take until the next tick to clear/update text; OS/main-thread suspension can delay it.
- On Activity destruction the display stops its callback, rejects pending loads, removes the view and restores native-caption alpha.

### Timing and appearance

Positive timing adjustment displays cues **later**; negative displays them **earlier**. Available choices: -30, -10, -5, -2, -1, -0.5, 0, +0.5, +1, +2, +5, +10 and +30 seconds. The value is globally applied only to imported on-video display and clamped to ±30 seconds.

Transcript cue times, tap-to-seek positions and exported SRT/VTT remain the original normalized source timing; the display adjustment does not rewrite them. Reset the global adjustment to zero when switching to a file that does not need it.

Three viewport-relative text sizes are available. Embedded source styling/font sizing is disabled. Voice/style/timestamp tags were already normalized by the bounded importer; cue payload is passed as literal text, not parsed as HTML. Source positioning/regions/individual overlap placement, color controls, per-video delay, drag positioning and font selection are not implemented. Dense/long multiline cues can still exceed a small display area; the import/transcript/export limits have not been reduced to hide that fact.

The overlay uses the existing player viewport and its clipping/scaling behavior. It does not intentionally render on an external cast device, rewrite a media container or install an imported track in the native CC track selector. **Native online caption selection remains a separate feature.** The old 1.17.52 limitation about no imported on-video text is superseded by this optional display, not by native track installation.

## Privacy, storage and scope

No new network provider, caption scraping, account sync, transcription or translation was added. The existing app-private sidecar cache remains **30 documents / 8 MiB**, with its existing eviction behavior. Export important sidecars rather than relying on the cache as an archive. Original files/media, lyrics and timestamp notes are not modified.

Cloud picker providers and OS backup policies remain outside this feature's control. New labels use English fallback. Implementation is independent Java/XML work; no Flow implementation files were copied.

## Phone checklist

1. Update over the signed app. Confirm imported display is initially Off. Import a short SRT, enable display and compare known first/last/gap/overlapping cues with the source.
2. Pause, resume, seek forward/backward and change speed. Captions must follow the playhead, clear at exclusive ends and not keep old text in gaps.
3. Try +0.5s and -0.5s: positive should delay, negative advance. Export the sidecar and confirm its timestamps and transcript seek positions were not changed. Reset to zero.
4. Select native CC, then enable imported display. Only imported text should be visible while the imported document is present. Disable imported display and verify the native selection/visibility returns without reselecting the track.
5. Advance the queue between videos with different sidecars and to a video with none. Watch for wrong-document flashes beyond the next UI tick; unavailable/not-ready playback should clear imported text. Reimport/replace/remove a sidecar with display enabled and verify refresh/fallback.
6. Check all text sizes, light/dark themes, portrait/landscape, fullscreen, player controls, keyboard/sheets, PiP and background-return behavior. Confirm overlay text does not intercept player gestures. Small viewports/large fonts/dense cues need explicit inspection.
7. Rotate/recreate/close playback and reopen. Native text should not remain invisibly suppressed after display cleanup; global settings should persist, cached text should reload asynchronously.
8. Check actual offline playback after restart. Recheck Shazam, notes backup/restore, sleep countdown, native CC tracks, navbar gestures, download automation and signed update installation.

## Validation

- [Final build 49254218503](https://github.com/ZahidIUBAT/zTube/actions/runs/49254218503): signed ARM64 compilation, certificate pin, APK inventory, runtime audit, comprehensive regression suite and public Release upload passed.
- **1,456 tests total: 1,455 passed, 1 skipped, zero failures/errors.** Thirty new tests: 22 timing/presentation-policy checks for starts/ends, gaps, overlaps, offset direction/bounds, forward/backward seek projection, unavailable positions, multiline/Unicode/literal text, overlap/text caps and size choices; eight Robolectric view-component checks for default-off, enabled text/native suppression, restoration of original alpha, gaps/unavailable positions, offset application, missing-sidecar fallback and release/removal.
- [Live Shazam fixture 49254218454](https://github.com/ZahidIUBAT/zTube/actions/runs/49254218454): passed, Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Not a phone microphone test.
- APK **48,532,609 bytes**, SHA-256 `ca02dae25e12c490d98daacc10ec3b9eba6e021da959cce82a10f82b09ae68ed`; public asset digest matches successful build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.
- Final archive integrity, version, root/bundled workflow equality and mobile XML parsing passed (1,450 entries). Release-verification tooling: 9 tests passed. An initial source audit flagged an unnecessary accessibility setter; it was removed rather than relaxing the audit. Final source and CI audits pass.

Source commit: `1b81cd828e136d8f7fd2eae72d86fc34bb515132`. Archive: **5,829,370 bytes**, SHA-256 `767a4805e5cfed706cf9ecd4e6230a1c85020ccda66a7aeb71d88e1419d13451`.

Local runtime-surface audit: **204 mobile Java / 260 mobile XML files**. No physical-device testing was performed. Automated timing/view checks are not proof of phone video synchronization, PiP, native-caption interoperability, engine/video transitions, accessibility/layout or OEM lifecycle behavior.
