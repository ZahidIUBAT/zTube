# zTube 1.17.19 — consolidated player, browsing and live-chat polish

Date: 2026-12-11

## Release intent

One larger batch rather than a separate download for each small fix. Based on 1.17.18, whose APK build completed successfully: https://github.com/ZahidIUBAT/zTube/actions/runs/48838069795 . The user previously confirmed 1.17.17 installed over their old app and appeared to work correctly.

## Changes you can notice

### Player sheets and related videos

- Quality/Audio, Speed, Subtitles and Chapters use the same 16dp side inset as the watch page and the same 18sp medium-weight header family as Comments. Live chat follows this header family too.
- Player choice rows, Chapters rows and Speed/Subtitles footer actions have a minimum 48dp touch target without fixing their height, so larger fonts can expand them.
- Related thumbnails remain 16:9 but respond to window width: 128×72dp below 360dp, 144×81dp at 360–399dp, and 160×90dp at 400dp and above. Narrow windows gain space for titles instead of squeezing text beside a fixed 160dp image.
- Advancing a queue updates only old/new playing-row badges through payloads. It no longer invalidates all rows and rebinds their images/metadata just to move the Now playing indicator.

### Live chat that lets you read

- Scrolling away from the bottom pauses automatic following. Incoming messages no longer deliberately scroll you away from older messages you are reading.
- A Jump to latest button resumes following. Added English, Spanish, Romanian, Russian and Simplified Chinese labels.
- Incoming messages are collected until the next animation frame, then applied with range insert/remove notifications and at most one scroll request for that batch.
- Retained rows and pending messages are each limited to 500. Older history is discarded, as in 1.17.17; this does not preserve a complete chat transcript.
- Closing the sheet unregisters the observer, cancels the queued drain, detaches the adapter to recycle image rows, and clears view/host references.

## Under-the-hood cleanup

- Related-row press-prefetch timers are disarmed on rebind, detach and recycling. A row that leaves the screen must not later prefetch for a different binding.
- Feed/search/channel speculative thumbnail targets are released on list detachment, including references held by completed preload requests. The same viewport can preload again after returning.
- Feed thumbnail decode dimensions now follow the current window and grid column count rather than a process-wide cached size from the first screen. Preloader, primary request and fallback keep matching dimensions.
- Like-button pop animations have per-view ownership: repeated taps cancel the previous pop; detachment cancels and resets scale. Detached views and system-disabled animations skip the effect. Shared reduced-motion checking replaces duplicate shimmer logic.
- Each grid owns only one pending skeleton reveal. Replacing one cleans up the previous reveal before capturing the original item animator, preventing an older timeout from restoring it during the newer reveal.

No new app dependencies. No codec/network-stack, account, download, package ID, signing configuration or accessibility removal. Source changes are targeted cleanup, not an indiscriminate deletion of modules or useful tools.

## Validation and automation

Local checks passed:
- Java syntax parsing for all 14 changed/added Java files (not Android compilation).
- All 261 XML files under the mobile source set parsed.
- Resource-name uniqueness checks within edited values XML and presence of the new chat string in all five mobile locales.
- ZIP CRC/integrity, internal version 1.17.19 / 11719, required build paths and executable gradlew.
- Archive excludes submodule checkouts, generated build/Git trees, source ZIPs, local SDK configuration and signing-key file types.

The workflow now runs seven focused UI regression classes after uploading the signed APK, and uploads their XML/HTML reports plus a separate test log. A regression failure fails the job while leaving the already-built APK artifact available for diagnosis. This is not the full Android test suite. Added/extended coverage includes chat batching/retention, queue payload notifications, thumbnail window sizing, preload cancellation, overlapping skeleton reveals and pop-animation lifecycle.

CI status will be recorded below after the pushed run is checked. No local Android SDK/compiler build or physical-device profiling completed. A local JRE was obtained, but a JDK binary download was blocked; do not confuse syntax checks with executed tests. No measured startup, FPS, battery, RAM or APK-size improvement is claimed.

## One installation checklist

1. **Update:** install over your current app; confirm account/settings/downloads remain.
2. **Player:** open Quality, Speed, Subtitles and Chapters. Check spacing, scrolling and tap targets in portrait and landscape; try a larger system font if convenient.
3. **Queue:** play a playlist and advance a few videos. Check that Now playing moves correctly without unrelated thumbnails flashing.
4. **Chat:** on an active live stream, scroll up while messages arrive. It should leave you reading older messages. Tap Jump to latest and confirm following resumes. Close/reopen the panel once.
5. **Browsing:** scroll Home/Search, rotate or use split screen, navigate away/back, and run two searches quickly. Look for stuck placeholders or visibly incorrect thumbnail sizing.
6. **Playback sanity:** play → minimize → restore; background/screen-off playback and return. These engine behaviors are intended to remain unchanged.

If something breaks, report the screen, action sequence and orientation/connection, ideally with a short recording. No need to test every individual code change separately.

## Source artifact

- `zTube-v1.17.19-Source.zip`
- Version code: 11719
- Files: 1,409; rooted under `zTube/`
- Size: 12,258,002 bytes
- SHA-256: `3ec89c3cbb3ffda33db1a04e7d2e0f944e760ce07d3ca07169e8e3d7988c175a`
- Compared with 1.17.18: 6 added files, 28 modified files, no source files removed.

The 1.17.17 source is retained as the previously user-tested fallback; intermediate 1.17.18 source is removed from the current root but remains in Git history.

## CI outcome

Pending the first 1.17.19 run.
