# zTube 1.17.63 — stop at end of current video/song

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.63/zTube-1.17.63-arm64-v8a.apk)

## Use

Player gear → **Sleep timer** → **Stop at end of this video/song**.

- The active mode appears in the gear row and the timer sheet: **Active: stop at end of this video/song**.
- When playback reports the end, pause before repeat, queue/autoplay, playback-mode CLOSE, or remote end-state dispatch can run. This does not close the app, delete the queue or permanently change repeat/autoplay preferences.
- One shot: it disarms after stopping. Pressing Play/replaying manually is allowed afterward; it does not silently re-arm.
- Duplicate end events are suppressed after the stop until playback explicitly resumes or an item is loaded. The loader's end handler and deferred end-of-dialog playback-mode callback are guarded too.
- Choosing a countdown replaces end-of-item mode; choosing end-of-item replaces the countdown. Cancel sleep timer clears either mode. Invalid arm requests leave the existing valid timer alone.
- A different video ID loaded through the playback loader cancels end-of-item mode. Same-ID reloads preserve it. Fixed-duration countdowns continue across ordinary item changes, as before.
- Engine restart, closing playback and app/process restart clear it. No persisted timer, alarm, wake lock or new service/player is created. The existing Settings inactivity timer still applies and may pause earlier.
- End-of-item does not guess a deadline or count paused time toward an item ending. A live stream must actually report its end. Seeking/skipping through the remainder to the end counts as reaching the end.
- If error recovery reports an unplayable item as an end, stop instead of advancing. This is intentionally conservative; not a promise to finish playing an unavailable stream.
- While end-of-item is armed/stopped, new next-item prefetch attempts are skipped. Previously cached/in-flight prefetch is not erased; no queued item is deliberately started by the timer.

This release follows the user's choice to move on from further EQ work. It does not extend or redesign the existing optional device-effects entry.

## Implementation/audit

`SessionSleepTimer` owns the mutually exclusive countdown/end modes and one-shot stop latch. The presenter checks end mode before broadcasting end events to controllers (including repeat/autoplay and remote end-state logic); it publishes a pause event instead when the timer intercepts. `VideoLoaderController` protects its direct/synthetic end path and deferred playback-mode callback, and checks identity before loading a new item. The existing engine-owned pause callback remains the only pause action.

The timer sheet captures the displayed video's identity and checks it again when arming, avoiding attaching a stale sheet action to a different item. The active label uses the mode rather than formatting the countdown's zero remaining time.

No navbar, theme preference, queue storage, account, Shazam fingerprint engine, caption/lyrics provider or media-session architecture change. New strings use English fallback; existing timer labels now say Sleep timer/Cancel sleep timer to cover both modes. External commands that explicitly start another item are not blocked: they change identity and cancel this mode, just as a user Next action does.

## Validation

- [Final build 49322116834, attempt 3](https://github.com/ZahidIUBAT/zTube/actions/runs/49322116834): signed ARM64 compilation, signing pin, APK inventory, runtime audit, full mobile/shared regression suite and public Release upload passed.
- **1,556 tests total: 1,555 passed, 1 skipped, zero failures/errors.** Fourteen added timer tests passed. These validate the timer state machine; actual repeat/autoplay/remote/notification integration remains a source-path audit plus phone checklist, not a device playback certification.
- Attempts 1 and 2 were blocked by external Maven HTTP 429 responses (Robolectric native runtime, then build dependencies). Retried unchanged source; attempt 3 passed. No dependency versions, checks or test requirements were weakened.
- [Live Shazam fixture 49322116674](https://github.com/ZahidIUBAT/zTube/actions/runs/49322116674): passed, Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Not a physical microphone/timer test.
- APK **48,571,709 bytes**, SHA-256 `a4485a6fc27f5c40d3640409131702fb6548218b820f88ae500e5e197919917f`; public asset digest matches final build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.
- Archive CRC, version/workflow equality and mobile XML parsing passed: 1,468 entries.

Local runtime-surface audit: **210 mobile Java / 266 XML**. Release-verification tooling: **nine tests passed**. Fourteen added timer tests cover engine/identity validation, mutual replacement, invalid-request preservation, no wall-clock expiry, one-shot/duplicate/reentrant end handling, item identity, cancellation, detach/reattach and manual replay.

Source commit: `df24abb153930ec7af54d599417f7b795158e93d`. Source archive **5,853,805 bytes**, SHA-256 `c0c250af76df0665c1b1f6dd053af6d4a63e8ee40a2f868cd77024685f750d79`.

## Phone checklist / limits

Automated state tests and source-path inspection do not replace real playback under each engine/OEM. No physical phone/emulator end-to-end playback was tested here.

1. Set Repeat one, arm end-of-item near the end of a short track. Verify it pauses without repeating; reopening the sheet shows Off. Replay manually and verify it is not armed again.
2. Repeat with list/all/shuffle/autoplay, a populated queue and finish-on-ended: current item remains stopped, no next item starts, app does not close, queue and repeat preferences remain intact.
3. Test with the options/dialog sheet open at end, close it afterward and verify deferred callbacks cannot start playback. Check background/notification playback and PiP as well.
4. Arm and manually Next/tap a different video: mode should cancel; that next item's natural end should use normal repeat/autoplay. Reload the same video ID without recreating the engine: mode should remain armed.
5. Arm then seek to the end: it should stop. Pause mid-track and wait: it should remain armed until resumed playback ends. Test live/endless streams: no estimated countdown is shown or promised.
6. Replace end mode with a short countdown, then vice versa; verify only the selected mode fires. Cancel and verify normal end behavior. Existing fixed-duration timers include paused time.
7. Test unavailable-media/end-as-error recovery: no unwanted queue advance. Test an engine recreation/finish/process restart: timer cleared, no later stale pause.
8. Check light/dark/Pure Black, enlarged text, portrait/landscape, scrolling, gear status and changing tracks while the sleep sheet is open. Recheck native/imported captions, lyrics, notes, queue Undo and Shazam.
