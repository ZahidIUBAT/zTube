# zTube 1.17.55 — one-shot player sleep countdown

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.55/zTube-1.17.55-arm64-v8a.apk) · [Release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.55)

## What's new

Open **player gear → Sleep countdown**.

- Choose **5, 15, 30, 45, 60, 90 or 120 minutes**. Choosing another duration replaces the existing countdown from that moment.
- Reopen the sheet to see a live minute/second remaining-time display. The gear-menu value is a snapshot taken when that menu opens.
- **Cancel countdown** removes it without pausing/resuming playback.
- When due, pause the existing player once. The countdown disarms before issuing the pause; resuming manually does not immediately trigger it again.
- Timing uses monotonic elapsed time, not wall-clock time or media position. Manual seeks, speed changes and pausing do not reset or extend it. Time spent paused counts toward expiry.

This is a session countdown, not the existing inactivity timeout in Settings. The two are independent: the saved inactivity timer remains unchanged and can pause playback sooner. The new timer does not change saved autoplay/repeat preferences, create a second playback service/session, rewrite media, or send an online request.

## Lifetime and background limits

The countdown is owned by the current playback engine. Normal queue transitions retain it **only while that same engine remains initialized**. Engine release/reinitialization cancels it; it is not a per-video preference. Opening the timer before an engine is ready refuses to arm it rather than pretending a timer is running.

The pause callback lives in the shared playback controller, not in an Activity or sheet. Dismissing the menu does not cancel it. Engine release removes callbacks and clears the controller reference. The sheet's display timer stops on detach/dismiss and checks Activity lifetime.

There is no alarm permission, exact alarm, wake lock or persisted schedule. While the app's main event loop is running, the deadline is checked at up to one-second intervals. Device sleep, Doze, process suspension or a blocked main loop can delay execution; elapsed time is rechecked on resumption/player ticks. Force-stop, process death, reboot, closing playback and engine restart do not preserve the timer. This is **not a guaranteed OS-level alarm** and does not promise to stop audio at an exact wall-clock second on every OEM.

A timer expiring during an existing manual pause is consumed without resuming. It does not schedule a later resume. It pauses rather than closing the app, clearing the queue or muting the device globally. Other user/system playback commands can subsequently resume playback. No fade-out or end-of-current-video mode is included in this batch.

New labels use English fallback. Implementation is independent Java/XML work; no Flow source files were copied.

## Phone checklist

1. Update over the signed app. Start a video, gear → Sleep countdown → 5 minutes. Reopen and confirm remaining time decreases; dismiss/reopen the sheet without resetting the deadline.
2. Seek and change speed, then pause briefly. Remaining time should keep decreasing independently of playback position/speed. At expiry, playback should be paused and timer Off. Resume manually and verify there is no repeated timer pause.
3. Replace a running countdown with another duration; it should start fresh from the new choice. Cancel it and verify playback state does not change at the old deadline.
4. Let the queue advance while the same engine stays alive. The deadline should continue. Release/close or reinitialize the engine and verify the timer becomes Off instead of pausing a new unrelated engine later.
5. Test background audio/PiP and screen-off/Doze. Record any OEM suspension delay; no exact-alarm guarantee is made. Force-stop/restart and confirm no old countdown is restored.
6. If a saved Settings inactivity timer is enabled, verify it still works independently and may pause sooner. Confirm repeat/autoplay preferences remain unchanged.
7. Check light/dark themes, portrait/landscape, font scaling, scrolling through durations, sheet cancellation and accessibility. Recheck Shazam, notes backup/restore, native CC, navbar gestures and downloads.

## Validation

- [Signed build 49250105968, attempt 2](https://github.com/ZahidIUBAT/zTube/actions/runs/49250105968/attempts/2): ARM64 compilation, signing pin, APK inventory, runtime audit, comprehensive regression suite and public Release upload passed.
- **1,426 tests total: 1,425 passed, 1 skipped, zero failures/errors.** Twenty new component tests: 12 pure deadline-policy tests for bounds, replacement, cancel/consume, overdue behavior and overflow, plus eight Robolectric scheduler/engine-lifecycle tests covering one-shot pause, early check, cancellation, detach, reattach, invalid choices and replacement deadlines.
- Initial build attempt was blocked before tests by unresolved JUnit/Robolectric runtime-classpath dependencies. An unchanged retry completed all mobile/shared tests; no tests were skipped beyond the preexisting single skip and no dependency versions were loosened.
- [Live Shazam fixture 49250105634, attempt 2](https://github.com/ZahidIUBAT/zTube/actions/runs/49250105634/attempts/2): passed, Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Initial runner decoder installation failed before recognition; unchanged retry passed. Not a phone microphone test.
- APK: **48,526,789 bytes**, SHA-256 `f847fea3b1618961764c3a8c85c498354c4e3286958c43de85087d2411f9744c`; public asset digest matches build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.

Source commit: `58d7be6a5fd266a2eb381982110cd06d78cd4bd0`. Archive: **5,823,278 bytes**, SHA-256 `60a7001011b17aea3ec5f5afaa727687e168bf5874e128b1a3a8a45447418df6`; 1,445 entries. ZIP CRC, version and root/bundled workflow equality verified; all mobile XML parsed. Local runtime-surface audit passed: **202 mobile Java / 259 mobile XML files**. Release-verification tooling: **9 tests passed**.

Automated component/regression tests do not prove phone/OEM background execution, Doze, queue transitions, engine lifecycle, accessibility/layout or physical pause behavior. No physical-device test was performed here.
