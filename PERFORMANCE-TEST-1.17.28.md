# zTube 1.17.28 — device performance test

Use the normal signed ARM64 release APK. No in-app diagnostic, benchmark or network-shaping hooks are required or restored.

## Keep the comparison fair

- Record the actual installed version before updating. If baseline measurements are wanted, collect them **before** installing 1.17.28; do not downgrade or clear app data just for this test.
- Match account, video IDs, quality, playback speed, captions, theme, brightness, display refresh rate/resolution and network. Separate Wi-Fi from mobile-data results.
- Let the phone cool; record battery/charging state. Avoid downloads/updates in the background except in the dedicated download test.
- Separate cold launch from warm return, and first-network/image fetch from cached repeats. Use at least three comparable repeats; do not call a single favorable run an improvement.
- Preserve app data/accounts. Do not use `pm clear`, uninstall, or delete caches between only one side of a comparison.

## Suggested pass (about 20–30 minutes)

| Pass | Actions | Watch for |
|---|---|---|
| Startup/navigation | Cold launch, then Home → Subscriptions → History → You → back; repeat warm. | Time until usable content, blank frames, stale account images, tab/back-state errors. |
| Long lists/search | Scroll several pages; return from a played item; rapidly edit a search, submit once, open/back; try a channel and playlist. | Scroll stalls, duplicate rows, thumbnail flashes, wrong query/title, runaway paging. |
| Playback | Use the same short and long videos; seek forward/back; toggle captions; change speed/quality; open chapters and queue. | Tap-to-visible-video delay, buffering, sync/seek correctness, stalled controls. Keep quality fixed for matched timing runs. |
| Comments/chat | Open/close comments, sort, replies and a timestamp; on a live stream scroll up, background/return and jump to latest. | Frozen content, unexpected reloads, lost scroll position, hidden-sheet CPU work, stopped chat after returning. |
| Background/PiP | Minimize among Browse/Search/Channel; expand; Home/PiP; screen off/audio; restore; dismiss PiP. | Black/stale video surface, audio unexpectedly stopping/continuing, screen held on, incorrect restore destination. |
| Settings/accounts | Settings search → result → back; change theme and rotate; switch account/signed-out if convenient. | Keyboard/scroll-state problems, duplicate screens, old avatar repainting after account change. |
| Downloads/links | One small download: background/return, cancel/retry, open completed file; share a supported YouTube link and open an About link. | Duplicate refreshes, stale progress, transfer stopping unexpectedly, broken destinations. |
| Soak | Repeat open/play/minimize/back for 10–15 minutes, then sit on the same idle page used for the initial memory sample. | Growing retained memory across comparable idle checkpoints, heat, increasing stalls/crashes. |

Optional write actions (posting comments, deleting files/accounts, signing in, installing updates) are not necessary for a timing run. Do them only if you intend their normal effects.

## Optional Android measurements

From a PC with authorized ADB. In a Shizuku shell, use the command after `adb shell` instead. These are Android system measurements, not app diagnostic features.

Record identity first:

```sh
adb shell dumpsys package com.zahid.ztube | grep -E 'versionName=|versionCode='
```

Open the app and bring the test page to the foreground **before** resetting UI-frame statistics:

```sh
adb shell dumpsys gfxinfo com.zahid.ztube reset
```

Check the output. If it says the process is absent or the reset failed, do not use a later cumulative sample as a controlled baseline. Perform the chosen interaction sequence, then collect:

```sh
adb shell dumpsys gfxinfo com.zahid.ztube
adb shell dumpsys meminfo com.zahid.ztube
```

Repeat memory snapshots on the same page/state before and after the soak, and again after a consistent short idle. A single PSS/RSS/bitmap value is not evidence of a leak. UI gfxinfo statistics do not measure decoded-video smoothness, network startup latency or battery drain by themselves. The high-input-latency counter alone is not proof of a defect.

For battery observations use a longer, matched session at fixed brightness/network/quality, with the same charging condition. Do not extrapolate battery-life improvements from this short smoke test.

## Send back

- Installed version/code and phone OS/display settings.
- Exact failing step, video/link if shareable, account state, Wi-Fi/mobile and quality/speed/captions.
- Whether it repeats, and whether it occurs cold, warm, after rotation or after background/PiP.
- Matched timing repeats and the relevant raw Android outputs, if collected.
- For a crash: what happened immediately before it and whether the app restarted. Do not send passwords, tokens, account exports or signed media URLs.

This is the stable candidate for measurement, not a guarantee of zero defects. Actual device results take precedence over code-review expectations.
