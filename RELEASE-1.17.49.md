# zTube 1.17.49 — opt-in channel auto-downloads

## Install

- [Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.49/zTube-1.17.49-arm64-v8a.apk)
- [Checksum](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.49/zTube-1.17.49-arm64-v8a.apk.sha256)
- [Public release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.49)

Version 1.17.49 / 11749. Implementation/source archive commit: `7faea6970c69527c53423901c8d7401cb695b2f0`.

## What's new

### Separate, explicit channel rules

**Settings → Downloads → Channel auto-downloads** manages up to 20 opted-in channels. Add a canonical `UC…` channel ID or an HTTPS YouTube `/channel/UC…` URL. Channel and video card menus also offer **Channel auto-downloads** when their channel ID is already available and the Download menu action is enabled. Handles, custom URLs and short links are not resolved in this batch.

Every new rule requires explicit consent and a choice of audio-only or maximum 360p/720p/1080p video, followed by a labelled-Shorts inclusion policy. No channel is enabled by default or inferred from subscriptions, Likes or playlist follows. Rules, scheduler and persistence are separate from playlist following; transfers use the existing download queue/service.

### No automatic back-catalogue download

The **first successful check only baselines up to 100 recent uploads and queues no files**. Subsequent checks inspect up to 100 recent uploads from the channel's uploads playlist and retain unseen eligible candidates as pending work. Live/upcoming entries are not queued from discovery. There is no recursive whole-channel crawl.

A persisted Android job requests roughly six-hour network-constrained checks, with additional due checks on Home. **Check recent uploads now** bypasses the cadence, not consent, baseline, network policy or safety limits. Pause, resume, quality changes and forgetting invalidate in-flight rule lookups before they can enqueue further work. Already queued transfers continue unless explicitly cancelled in Downloads.

### Bounded queue and storage admission

- Up to **five newly queued files per channel per check**; at most **20 active automatic downloads globally**.
- Separate automatic-download budget: **1 GiB default**, selectable 512 MiB / 1 GiB / 2 GiB / 5 GiB. Manual and playlist downloads do not consume this budget.
- Automatic files retain their channel attribution and size reservation in the download registry. Completed files and failed/partial downloads still count until removed from the app's Downloads list. Forgetting a channel does not reset this accounting.
- Unknown-size files or source streams larger than 512 MiB are not automatically admitted. They remain visible for manual action.
- Admission reserves the known source size plus 16 MiB output allowance, and requires conservative temporary/output free space plus a 512 MiB free-space floor. Inability to inspect free space blocks automatic admission rather than assuming unlimited storage.
- Automatic transfers are stopped without a transient retry loop if refreshed lengths or downloaded bytes exceed their source-size reservation. Published output is checked against the full reservation. These checks do not alter manual-transfer behavior.
- This is an admission/retention budget, not a system-wide filesystem quota. It does not count unrelated/manual media or transient mux/part duplication as retained output. Lowering the budget never deletes files or cancels already queued transfers; further admission waits until it fits. Concurrent manual activity can still consume disk space.

### Visible pending work and safe retention

The channel manager shows enabled/paused state, quality, last successful check, pending count and status. Its pending list distinguishes queued, format failure, failed transfer, per-check limit, budget/active limit, low space and unknown/oversized media. Candidates can be excluded without deleting files or cancelling already queued transfers; manual downloads remain available.

Removing/cancelling a known tracked video excludes its kind from matching channel rules, including during in-flight lookups. Failed transfers use existing Downloads retry controls instead of resetting their retry budget on every channel check. No automatic file eviction or upstream-removal deletion was added.

Discovery history is capped at 2,000 IDs per channel and pending work at 100 non-excluded candidates. Discovery pauses at those limits without silently evicting history/exclusions; pending work can still be processed. At the history limit, forget/re-add only if a fresh baseline is desired. This intentionally favors bounded/safe operation over an unbounded archive mirror.

## Phone test checklist

1. Update over the current signed app. Check that existing playback, Shazam microphone recognition, Likes downloads, playlist following, navigation and themes still work.
2. In Downloads settings add an active channel, choose quality and labelled-Shorts policy, and run its first check. Refresh status: it should show a saved baseline with no back-catalogue downloads.
3. After that channel publishes a new video, use **Check recent uploads now**. Verify only new eligible items queue, with the chosen media kind/maximum height, and no duplicates on another check. A channel you control makes this test deterministic.
4. Pause during discovery/format lookup: no further stale rule lookups should enqueue after the pause is applied. Already queued transfers can continue. Resume and recheck.
5. Delete/cancel an automatically tracked item, recheck, and verify it does not return. Excluding pending work must not delete a saved file or cancel an existing transfer.
6. Reduce the automatic budget below existing reservations: no files should disappear; new work should wait. Inspect pending reasons and verify unknown-size/oversized files are not automatically fetched. Remove downloads through the app to release accounting.
7. Enable unmetered-only downloads. Test metered/unmetered transitions, reboot, battery restrictions, interrupt/reopen and force-stop/reopen. No exact six-hour timing is promised.
8. Test channels with Shorts, premieres, multiple upload pages, private/unavailable videos and more than five new uploads. Compare the supplied Shorts labels; unlabelled Shorts can pass.
9. Verify forgetting a rule preserves saved/queued files and its files' automatic-budget attribution. Adding it again must create a fresh baseline, not redownload the old catalogue.

## Limits and privacy

- No device/account test was performed in this sandbox. Automated tests and source review do not establish real channel enumeration, Android/OEM scheduling, notification delivery, UI appearance or physical microphone behavior.
- Discovery examines a rolling recent 100-item window. Very active channels can publish items outside that window between checks; historical backfill is not promised. Upstream reordering is not an atomic snapshot.
- Shorts filtering uses the flag supplied by YouTube; it is explicitly labelled as such. Unlabelled Shorts can pass. Changing the setting applies to pending/future work, not queued transfers, and does not backfill previously skipped IDs.
- Configuration changes apply to pending/future candidates, not already queued files. A busy scan may need to finish before a newly requested manual check can start; refresh and check again if needed.
- A force-stopped app must be reopened. Background restrictions may delay or interrupt work; a successful metadata check is not proof a transfer completed.
- Records are local app data. Checking contacts YouTube; no new cloud sync, telemetry, credentials, cookies or stream URLs are persisted by the rule store. New manager labels currently use English fallback.
- Lyrics/offline metadata and later roadmap features are not included. No Flow implementation files were copied; this is an independent extension of the existing Java/XML stack.

## Validation and publication

- [Build 49212557976](https://github.com/ZahidIUBAT/zTube/actions/runs/49212557976): signed ARM64 compilation, certificate pin verification, APK inventory, runtime-surface audit, comprehensive regression tests and public Release upload all passed.
- **1,290 tests total; 1,289 passed; 1 skipped; zero failures/errors.** Twenty new tests cover default opt-out, channel validation, uploads-source mapping, baseline/new-ID semantics, Shorts/live policy, persistence, stale-work invalidation, exclusions, kind separation, config changes, bounded history/pending work, budgets, scheduling, clock safety, attribution, size/queue admission, quality limits and stable job-stop identity.
- Local runtime-surface audit: 187 mobile Java files / 254 mobile XML files; XML parsing passed. Release-verification tooling tests: 9 passed.
- [Live Shazam smoke 49212557971](https://github.com/ZahidIUBAT/zTube/actions/runs/49212557971): Java/NumPy agreement 1349/1349; Java/Rust independently identified *I Will Survive — Gloria Gaynor*, track 482734446, from the public fixture. Not a physical-microphone test.
- APK: **48,435,677 bytes**, SHA-256 `45385e206a75ddb9ca87851f14aba204f9c1850f44b42f6848e96c6136988e50`. GitHub asset digest matches build identity.
- Signer: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.
- Source ZIP: **5,765,736 bytes**, SHA-256 `2dfe9adee6f07282631d8fcaa5436054442897c11619a6bac798c051744104be`; CRC integrity/version verified, bundled workflow synchronized with root workflow.
