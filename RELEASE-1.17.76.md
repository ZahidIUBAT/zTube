# v1.17.76 — remaining Music player work (held)

First stage: supported advanced sleep behaviour and visible timer feedback.
- Music sleep dialog updates the remaining time each second while shown; callback removed on dismissal.
- Optional finish-current-song after countdown expiry, final-minute engine-gain fade, and saved duration/options defaults. Defaults do not persist or rearm a running timer.
- Fade restores original gain on pause/cancel/detach unless manual volume changed; it never adjusts system volume. Both options together fade to silence at expiry, then pause at song end. This is disclosed in the UI.
- Pending end after expiry is bound to the track active at expiry; explicit navigation to a different track cancels that pending end, matching existing end-of-song semantics.
- Music footer shows active countdown/end-of-song state rather than an unchanging moon icon.
- Music timer content scrolls for constrained screens. Original video CC/lyrics boundary, feed/navigation, and excluded features remain unchanged.

Added 11 advanced timer regressions alongside the existing timer tests. Validation pending full Android/common CI; release held. This is not completion of the entire Metrolist parity backlog, live device validation or PR merge.

Second stage in this source: expanded Music lyrics with restore control and Back-to-layout before minimizing; active Music download status (queued, percentage, retry, completion glyph) wired to existing DownloadItem state and unchanged download actions. Added panel state regressions and native captures for expanded lyrics, timer status and download progress.

Source `b206c6d` / CI `51515592934` passed 1447 tests, 0 failures/errors, 1 skipped; compiled/signed/inventory/runtime gates passed. Expanded-lyrics and active-timer synthetic captures were reviewed. Later source includes download-state improvements and needs its own full results. No phone fade/expiry/gesture behaviour is claimed as verified.

Latest feature source `5faa353` / CI `51516901383`: 1449 tests, zero failures/errors, one skipped. Build/signing/inventory/runtime gates passed. Native download-progress capture from render workflow `51518043435` reviewed. RELEASE_HOLD remains; v1.17.75 is still the published baseline. See MUSIC-WORK-STATUS.md for remaining scope and unperformed device QA.

### Entry-path isolation follow-up (held)
Video now snapshots explicit Music/regular-video provenance without retaining its weak browse group. `Video.from(Video)` and lightweight `copy()` preserve it; live explicit context/reparenting overrides the snapshot. MusicPlayerPolicy only falls back to same-track session state for truly unclassified retries. A queued regular video with a collected browse group cannot inherit Music presentation solely because it has the active song's ID. No title/artist/queue-flag classification, global ID registry or persistent origin storage is introduced. Feed/navigation code is untouched; the Video data hash gate was deliberately updated for this reviewed provenance-only change.

Added six deterministic regression tests for weak-group collection, both copy paths, mixed Music/video item transitions, same-ID regular context, reparenting and unknown/cleared context. These do not establish all nested entry routes or phone lifecycle behaviour.
