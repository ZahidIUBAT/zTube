# zTube 1.17.47 — roadmap batch 1

[Direct signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.47/zTube-1.17.47-arm64-v8a.apk)

[GitHub Release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.47)

## What's new

### Download recovery and network policy
- Added a persisted native Android JobScheduler recovery job, protected with the system BIND_JOB_SERVICE permission. This runs queued transfers when Android permits and can be restored after reboot. It uses the existing downloader, not a second extraction/transfer implementation.
- Foreground and scheduled transfers share a lock to prevent downloading the same queued item concurrently. A scheduled watchdog defers while the foreground download service is alive.
- Interrupted DOWNLOADING/PROCESSING records return to the queue on registry reload. Existing partial-file validation/resume remains in place.
- Notification/background service-start restrictions no longer immediately mark a newly enqueued request failed: the request remains queued for scheduled execution.
- Temporary I/O transfer errors and system interruptions get up to 3 automatic retries, with 30/60/120-second minimum waits. Android scheduler backoff/quotas can make actual waits longer. Unavailable links/formats, storage exhaustion and other terminal errors still need explicit Retry. Manual Retry resets the retry budget.
- Added Settings → Downloads: unmetered-only transfers, retry failed downloads, resume saved collection requests and forget saved collection requests.
- Unmetered-only is OFF by default to preserve current behavior. When ON, metered Wi-Fi and mobile connections are excluded. It also accepts unmetered Ethernet. Transfers check the network policy at progress boundaries; already buffered/in-flight bytes may arrive before a network change is noticed. Playback and ordinary searches are unaffected.
- Queued entries show waiting for network/unmetered connection/retry rather than an unexplained generic queued state. Background transfers have a progress notification when Android notification permission allows it.

### Saved collection requests
- Collection identity, audio/video choice and source metadata are saved before discovery begins; no stream URLs, cookies or credentials are stored in this request journal.
- Reopening Home resumes saved collection discovery on an allowed connection. It restarts listing from the beginning and skips files already queued/completed rather than relying on a stale serialized continuation token.
- Settings → Downloads lets the user resume or forget saved requests. Forgetting does not cancel files already queued or an already running discovery.
- Fixed finite playlist cards with a badge like “500 videos” being mistaken for generated Mixes. Finite playlists are not capped at 100; dynamic Mix snapshots retain their explicit 100-entry limit.
- Successful enumeration clears the saved request. Page/network interruption retains it. Individually unavailable formats are counted in the result; this release does not persist a separate retry record for every format-lookup failure.

### Recognition history
- Search → Recognition history shows up to 100 unique successful matches, newest first, with recognition date and case-insensitive title/artist filtering.
- Re-recognizing the same title/artist moves it to the top instead of adding a duplicate.
- Tap an entry to search YouTube; long-press to delete; Clear history asks once before deleting the entire local history.
- Stores title, artist and match time only, not microphone audio or fingerprints. History uses the app's private preferences and existing Android backup policy; it is not a new account-synchronized history service.
- Existing Shazam engine, foreground microphone lifecycle, inline disclosure and no-auto-keyboard Search behavior are unchanged. No new recording confirmation was added.

## Final lifecycle hardening
- Corrected the scheduler stop callback to match the stable job ID, not the identity of a parcelled `JobParameters` object. This ensures Android network/quota stops interrupt the correct transfer and retain partial data for retry.
- 1.17.46 was marked prerelease/superseded. Use this 1.17.47 APK for testing.

## Validation
Source commit: `e35c4bfe95a2631acd01052c811a034d41c9c44c`.

[Full signed build, audit, regression and automatic Release publication](https://github.com/ZahidIUBAT/zTube/actions/runs/49196983033): success.

- **1,258 tests total: 1,257 passed, 1 skipped, zero failures/errors.** Added 13 tests covering the metering policy matrix, persisted retry state/budget/backoff, persisted scheduler constraints, request deduplication and kinds, finite-playlist versus Mix classification, request contents, history search/order/deduplication/cap/delete/corruption handling, and system job stop callbacks with distinct parameter objects.
- Runtime-surface audit: 178 mobile Java files / 252 mobile XML files passed.
- Local mobile XML parse and system-only job-service bind-permission checks passed.
- Release-verification Python suite: 9 passed.
- APK signing/configured key/baseline certificate pin and content inventory passed.
- [Live Shazam smoke](https://github.com/ZahidIUBAT/zTube/actions/runs/49196983030): success, Java/NumPy peaks 1,349/1,349; Java and independent Rust recognized I Will Survive — Gloria Gaynor, Shazam track 482734446.
- Public release confirmed non-draft with APK/checksum assets uploaded.

APK SHA-256: `fc9273174d031635602b478d8398b78db97e62f091cea25819c87d52bc4f6e4e`

Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`

Source ZIP: `zTube-v1.17.47-Source.zip`, 1,399 entries, 5,738,402 bytes, SHA-256 `e6c71b2443dfc34783fc0fccb91df6be9dff38a29852e7526862a682c65f68ef`.

## What to test on your phone
1. Recognize two songs, open Recognition history, filter by artist, tap to search, long-press one to delete, and check history survives an app restart.
2. Enable Settings → Downloads → Unmetered downloads only. Queue a file on mobile data: it should wait. Connect to unmetered Wi-Fi: allow Android time to schedule it, or retry/open Downloads. Turn the switch off if mobile downloads are desired.
3. Download a multi-page finite playlist. Close/reopen Home during discovery; check the saved request resumes without duplicate active/completed files. The native job handles files already queued, not undiscovered playlist pages.
4. Queue a large file, interrupt connectivity, restore it and inspect waiting/retry state and eventual completion. Test background/reboot recovery without force-stopping the app. Android force-stop intentionally prevents scheduled jobs until the app is opened again.

No physical phone or authenticated YouTube account was available in the sandbox. OEM background limits, JobScheduler timing/reboot behavior, mobile-to-Wi-Fi handover, notification permission handling and actual authenticated collection enumeration still need device validation. Background execution is not guaranteed immediate or unlimited. Recognition was checked with a live public audio fixture, not a new phone microphone test.

## Scope and next work
This is the first implementation batch, not the whole Flow feature list. It was implemented independently inside zTube; no Flow implementation files were copied. Making zTube public does not change its MIT root license or waive Flow's GPL obligations.

Next recommended batches: persistent downloaded-playlist membership/following; selected-channel automatic downloads; lyrics and offline metadata; transcript/notes; then optional music UI/EQ/imports/widgets. Fully unattended playlist discovery, following future additions, audio-file recognition, history synchronization and those other features are **not** in this APK.
