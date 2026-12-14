# zTube 1.17.48 — downloaded collection tracking

## Download

- [Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.48/zTube-1.17.48-arm64-v8a.apk)
- [SHA-256 file](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.48/zTube-1.17.48-arm64-v8a.apk.sha256)
- [Public release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.48)

Version 1.17.48 / 11748. Source commit: `b6cbc5ae22714310a257952ad4ee89ea62104829`.

## What's new

- Persistent collection records, separate for audio and video: source identity, member IDs/titles, inclusion/exclusion, latest observed outcome, check status and last successful check.
- **Settings → Downloads → Downloaded collections**, also accessible from the collection-download dialog. Check an individual collection, search its members, exclude/allow future downloads, toggle following, or forget its record while keeping files.
- Explicit checks enumerate the collection and queue missing available items, skipping completed and active downloads. Per-item unavailable/format errors do not prevent other items from being processed.
- **Follow additions** is off by default and offered only after a successful finite playlist scan. It requests a persisted six-hour network-constrained Android job and checks on Home when due. It uses the existing download network policy and transfer queue. This is not selected-channel auto-download.
- Removing a download or cancelling a transfer excludes that video/kind from all currently tracked matching collections. Future collection checks respect exclusions. Allowing a member again takes effect at the next check.
- Items removed upstream are marked absent only after a complete enumeration. No upstream change automatically deletes a local file. Partial checks do not mark old members absent. Forgetting a collection never deletes saved files or cancels already queued transfers.
- Repeated or missing finite-playlist continuations produce a partial/error state rather than falsely claiming completion. Empty intermediate pages can continue. Generated Mix snapshots remain capped at 100 and cannot be followed.

Independent Java/XML implementation; no Flow implementation files copied. No changes to Shazam engine, player, navigation gestures, themes or icon were intended.

## How to test

1. Update over the existing signed app; download a small finite playlist as audio or video.
2. Open Downloaded collections, refresh the list after discovery finishes, and verify members and completion status. Audio and video appear separately.
3. Enable Follow additions. Add a song upstream, then use **Check and download missing items now** to test without waiting for Android's background window. Existing completed/active items should not duplicate.
4. Delete or cancel one tracked item and check again: it should stay excluded. Allow it in the searchable member list, then check again: it should be eligible for download.
5. Remove an item upstream, check, and confirm its saved file remains. Forget the collection and confirm saved files remain.
6. Enable unmetered-only downloads and test metered/unmetered changes; interrupt discovery and reopen Home; test battery restrictions, reboot and force-stop/reopen.
7. Test private/account playlists and a long multi-page playlist on the phone. Recheck the working Shazam microphone flow, player, themes and navbar gestures.

## Limits / expectations

- Existing files remain available, but older versions did not save collection membership. Download/check a collection again to establish its record; existing completed files should be skipped.
- Six hours is a requested minimum/coarse cadence, not an exact alarm. Android/OEM battery policy can delay or stop background checks. Force-stop requires reopening the app.
- Collection discovery can resume by restarting enumeration, not by a durable page cursor. Previously saved/queued items are deduplicated. A changing remote playlist is not an atomic snapshot.
- Background following retries missing available members as well as newly discovered ones; per-item failures can be retried by later checks. Exclusions prevent intentional deletions from returning.
- Stopping following or forgetting prevents future automatic enqueue work when observed; it does not cancel transfers already queued. Excluding a member also does not cancel an existing transfer.
- Member titles/IDs and policies are local app data, not synced to an account. Checking still contacts YouTube. No stream URLs, cookies or credentials are added to the collection library.
- New manager labels are currently English fallback. Device appearance, accessibility, account access and OEM scheduling have not been physically verified in this sandbox.
- Channel auto-downloads, storage caps, lyrics and other roadmap batches remain separate work.

## Validation evidence

- [Build 49208163548](https://github.com/ZahidIUBAT/zTube/actions/runs/49208163548): successful signed build, runtime-surface audit, APK content/identity audits, regression tests and Release publication.
- Tests: **1,270 total; 1,269 passed; 1 skipped; 0 failures; 0 errors**. Twelve new tests cover persistent membership, default opt-out, finite-playlist eligibility, exclusions, kind separation, incomplete checks, recovery, clock/due policy, persisted scheduling and continuation edge cases.
- Local runtime-surface audit: 182 mobile Java files / 253 mobile XML files. Release-verification script tests: 9 passed.
- [Live Shazam smoke 49208163617](https://github.com/ZahidIUBAT/zTube/actions/runs/49208163617): Java/NumPy agreement 1349/1349; Java/Rust both identified *I Will Survive — Gloria Gaynor*, track 482734446, from the public test fixture. This is not a microphone/device test.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin both match.
- APK: 48,397,757 bytes; SHA-256 `78e4b55a943aec60f1ff48a93980cd016326888b712aa2242e7cf9ecd73ab6d9`. GitHub asset API digest matches the build audit.
- Source archive: 5,749,439 bytes; SHA-256 `e1d65ec80d0a13b88f4cf985b57cf42054e457d4d4f04451e407bb2e31b95181`. ZIP CRC integrity and version metadata verified; bundled build workflow matches the root workflow.

Successful CI does not establish real-device background timing, account enumeration or visual behavior. These remain the explicit testing targets above.
