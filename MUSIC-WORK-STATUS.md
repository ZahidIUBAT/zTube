# Music player — current work status

This is the current summary. Older release/review documents retain chronological validation history; their old held/pending statements are not the latest release status.

## Published baseline
v1.17.75 stable: normal-video CC routes to YouTube captions, Lyrics is Music-only, original Music feed/navigation and v71 cleanup are preserved. Last published release suite: 1434 tests, zero failures/errors, one skipped. PR remains open; this document does not authorize or report a merge.

## v1.17.76 work (release held)
- Advanced Music timer: finish-current-song after deadline, final-minute engine-gain fade, live dialog countdown and saved duration/options defaults.
- Safe gain restoration on cancellation, replacement, expiry and engine detachment. Manual engine-volume changes relinquish timer ownership rather than overwriting the new volume. System volume is never modified.
- Both advanced options fade to silence at deadline and pause at the song end; the UI discloses that combination. Explicit navigation after deadline cancels the item-bound pending end.
- Active countdown/end-of-song status in the Music footer.
- Download footer shows queued/progress/retry text and a completed icon from existing DownloadItem state. Download management itself remains the existing zTube interface.
- Expanded lyrics view, restore control and Back-to-playback-layout behaviour without playback commands. This is not word-level karaoke or a separate lyric provider.
- Explicit per-item Music/regular-video provenance survives weak browse-group collection and both Video copy paths. Mixed Playlist next/previous is regression-covered; no title-based classification or new playback owner.
- Timer content scrolls on constrained screens. No alarm, wake lock or persistent running schedule is added; process/engine lifetime limitations remain.

## Validation
First feature source `cc7b63b`, run `51514614373`: 1446 mobile/shared tests, zero failures/errors, one skipped; build/signature/inventory/runtime gates passed. New advanced timer tests cover gain restoration, manual volume override, deadline/end semantics, invalid advanced engine support and replacement. Source `b206c6d` / run `51515592934` also passed 1447 tests, zero failures/errors, one skipped, with expanded-lyrics and active-timer captures reviewed. Latest feature source `5faa353`, run `51516901383`: 1449 tests, zero failures/errors, one skipped; build, signing, inventory and runtime audit gates passed. Render transport run `51518043435` succeeded and its download-progress native capture was visually reviewed: readable 45% indicator, unwrapped Play label and intact footer. These are synthetic captures, not phone QA. Publication remains held.

Entry-path follow-up source `e9b9216`, run `51521272953`: 1456 tests, zero failures/errors, one skipped; build, signing, inventory and runtime gates passed. All 27 local archive checks passed. Seven new tests include the real mixed Playlist next/previous path. No layout changes were made in this follow-up; prior synthetic renders are not new phone validation. See MUSIC-ENTRY-PATH-REVIEW.md for source-reviewed paths and explicit remaining gaps.

## Still pending after this stage
1. Device QA: video CC/language selection, Music/video transitions, audio focus/background/headset behaviour, actual timer expiry/fade, captions and signed-in actions. Automated tests cannot establish these results.
2. Provenance through remaining nested navigation, first-playlist-item shortcuts, process restoration/downloads and explicit same-ID external opens. Weak-group/copy and mixed-queue handling is now covered, not all entry routes. Do not guess Music identity from titles.
3. Music-specific queue/repeat/download management layouts; real-device download-state feedback validation. Existing zTube action owners remain in use.
4. Better real-artwork/metadata selection, without new provider promises or assumptions that video thumbnails are album artwork.
5. New Metrolist-equivalent mini-player design, exact typography/motion/palette parity, accessibility and large-font/device matrix. Retired custom accessibility hooks must not be restored casually.
6. Lyrics: word-level data/animation, translation/romanization, richer editing/sharing and broader provider coverage. Existing conservative LRCLIB title/artist/duration matching and local LRC/plain-text cache are not universal coverage.
7. Longer timer range, if desired; current range remains 1–120 minutes.
8. PR review/merge as a separate explicit operation.

## Intentionally excluded
Shuffle, overflow/More menu, artwork swipe-to-change-track, rotating artwork, visualizer, EQ and system PiP. Do not add them as incidental parity work without revising the standing scope.

No full Metrolist feature/pixel-parity, exhaustive upstream review, real-device validation or universal lyrics-availability claim is made.
