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

Added seven deterministic regression tests for weak-group collection, both copy paths, mixed Music/video item transitions, same-ID regular context, reparenting and unknown/cleared context. These do not establish all nested entry routes or phone lifecycle behaviour.

Entry-path follow-up source `e9b9216` / CI `51521272953` passed 1456 tests, zero failures/errors, one skipped, plus build/signing/inventory/runtime gates. All 27 local archive checks passed. Includes an actual mixed Playlist next/previous regression. Archive SHA-256: `97854ee7db240baa4d4c17497141cc82aa74f1ba6b36cc649da3facdac65b975`. See MUSIC-ENTRY-PATH-REVIEW.md for path-by-path findings, including still-unhandled same-ID external opens and nested playlist shortcuts. Publication remains held.

### Explicit-open and mini-player boundary follow-up (held)
Explicit PlaybackPresenter opens now resolve previously UNKNOWN origin to regular video; internal bare same-ID metadata/error retries retain their existing Music fallback. The direct-item action resolves before mini-player return interception. Mini-player return matching also compares the tapped context against the Activity's actual Music presentation, preventing same-ID ordinary cards from expanding an existing Music UI (and vice versa).

The Music playlist first-item shortcut now keeps the returned group's own explicit type instead of extracting a bare MediaItem. It does not assume that the outer Music card labels every returned item Music. Feed/navigation code and playback owners remain unchanged.

Seven additional native-policy/return-route regressions plus an archive wiring check were added. Source `a4440b2` / CI `51524473943`: 1463 tests, zero failures/errors, one skipped; build/signing/inventory/runtime gates pass. All 28 local archive checks pass. No device or end-to-end network validation claimed. RELEASE_HOLD remains.

Latest held source archive SHA-256: `3f1c815b5cb065af6612653dd6b0d45d8aad04d5584a363396e82a047210748f`. Built APK SHA-256: `81156fc39a5db440b24b63e698569eaad4b972de66f82b0339b17ba690938602` (CI artifact, not a published release).

### Restoration and direct-download provenance (held; validation pending)
V3 Video serialization appends explicit presentation origin while continuing to read legacy positional and V2 entries conservatively. Invalid origin tags do not opt into Music. Direct downloads capture explicit source origin, persist it in the registry JSON and apply it to rebuilt cards. The Downloads group is treated as a storage container rather than a new content origin; explicit Home/Search reparenting still overrides Music. Legacy, recovered, channel-automated and unclassified collection downloads remain regular video—audio-only does not imply Music.

Eight new native regressions cover V3/V2 compatibility, malformed tags, container/reparenting behaviour and direct-download JSON/card reconstruction. Running schedules and local file access grants are not newly serialized. Full Android CI and cumulative audit pending; 28 local archive checks and runtime-surface audit pass.

Cumulative audit correction: Music download lookup now includes completed audio and terminal failures, prefers an exact download card before active/done/failed fallback and reports Processing instead of Queued. Ordinary-video lookup remains unchanged. Three selection regressions and an archive wiring check added. Full results below when available.

Audit also found that a resolved internal bare retry held Music only in policy memory. The policy now stamps that already-resolved same-item Music origin onto the retry item, so subsequent save/download/copy retains it. Explicit ordinary opens still resolve before binding and cannot use this fallback. Added a save-after-retry regression.

Audit UI correction: the Music footer now uses compact native Sleep/countdown and Song/end labels instead of the long dialog status text. Added native narrow-width (320/360dp) line-width/ellipsis assertions and a stop-at-song-end capture. Dialog disclosure/status text is unchanged. No custom accessibility hooks restored.

### Final cumulative audit validation (still held)
Source `a103a158fe77a8c067bb39954b96be795a126e43` / run `51529457857`: 1476 tests, zero failures/errors, one skipped. Build/signature/inventory/runtime gates passed; 29 local archive checks and all 267 mobile resource XML parses passed. Foundation `51529457842` and independent recognition smoke `51529457840` passed. Render transport `51530519662` supplied ten fresh synthetic fixtures, all reviewed; fixture/device limits and remaining findings are in MUSIC-1.17.76-AUDIT.md.

Final source ZIP SHA-256 `db61f4334e18f1218f39af06f9f663721e5f50114894e3fa86ea72bdd7d0803f`; built CI APK SHA-256 `48781381a86807ae6673634dcba6d0e633572855b526fdb86c876a45decfae02`. RELEASE_HOLD remains: these are not published-release claims. In particular, V3 saved records cannot be read by older app versions; no downgrade migration, full offline-restoration/device QA or full Metrolist parity is claimed.
