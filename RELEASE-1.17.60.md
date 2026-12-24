# zTube 1.17.60 — direct lyrics and automatic timed matching

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.60/zTube-1.17.60-arm64-v8a.apk) · [Release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.60)

## Your requested music-player behavior

- **Tap the player's CC/caption button → Lyrics directly.** Tap no longer toggles native captions. Hold CC or use gear → Subtitles for the existing native subtitle picker. Native caption selection remains separate from lyrics and imported on-video captions.
- **Find timed lyrics automatically** is enabled by default for this requested workflow, with an inline metadata disclosure and a persistent off switch in Lyrics.
- Opening Lyrics without saved data waits for a ready player with known duration, then makes one automatic metadata lookup for that track. It does not continuously scan the catalogue, transcribe audio or fetch lyrics in the background while the lyrics sheet is closed.
- When a confident timed match is found, cache it and automatically highlight/scroll with playback. Timed saved/imported lyrics follow playback immediately without a network lookup.
- **Follow playback** resumes automatic scrolling after manual browsing. Timing adjustment and tap-line-to-seek remain available. Plain lyrics are readable but are not given invented timings.
- When playback advances to a different video while Lyrics is open, the sheet changes track, cancels the old automatic request/dialogs, loads that video's saved lyrics and tries automatic matching if needed. Old completions are rejected by a generation guard. Track change resets manual-browse mode.
- Export/import actions refer to the lyric view's current track, not the track originally used to open the sheet. Seek remains guarded against the active video ID.

The lyrics reader is taller, with a compact track heading and controls. This is a lyrics-focused player interaction batch plus the queue tools shipped in 1.17.58–59, **not a new dedicated full-screen music player, equalizer or second playback service**.

## Matching and fallback

Automatic matching uses the existing LRCLIB search client. Basic metadata cleanup handles an `Artist - Track` title, trailing official audio/video/lyric labels, and artist-channel `- Topic`/`VEVO` suffixes. Live/remix/version labels are not deliberately stripped.

An automatic choice requires exactly one candidate among the bounded returned results that has:

- Timed LRC lyrics.
- The same normalized track title and artist (case/punctuation normalized; no fuzzy guessing).
- A known duration within **three seconds** of the ready player's duration.

Ambiguous, wrong-artist/title, plain-only and duration-mismatched results are not automatically attached. Metadata can still be wrong or a catalogue entry mistimed: this is a conservative heuristic, not a guarantee of recording identity or perfect synchronization. Music videos with intros, covers, live versions or uploader/channel names that differ from the artist may need manual Lookup corrections or LRC import.

Missing/uncertain matches display a fallback. Network errors display the existing lookup error. Use **Lookup** to edit the query and choose manually, or import an LRC. Turning automatic lookup off then on can explicitly retry; otherwise there is only one automatic attempt per opened track. Reopening the sheet can retry a miss. Live/unknown-duration playback does not start automatic matching until a positive ready-player duration exists.

Existing saved/imported lyrics, including plain lyrics, are never automatically replaced. Atomic put-if-absent also protects against lyrics saved while the network request was pending. A cache revision change aborts automatic saving rather than racing an import/delete/manual selection. Manual Lookup and import retain their existing explicit replacement behavior.

## Network, storage and limits

Automatic lookup sends the derived **track title and artist to LRCLIB**. It does not send audio, microphone samples, account tokens, notes or playback history. Turn the switch off for saved/imported-only operation; manual Lookup remains available. A query already transmitted before cancellation cannot be recalled.

Provider HTTP work is asynchronous and uses the existing bounded response reader/timeouts. Cache parsing/writing and existing lyric adjustments still use bounded main-thread cache operations; their physical storage latency has not been measured. Existing lyric cache limits/eviction remain, so export important lyrics. Cached lyrics can follow offline; metadata lookup needs the provider/network.

LRCLIB catalogue/runtime availability was **not live-verified in this sandbox**: outbound access is restricted. Automated tests cover matching and cache protection, not successful live LRCLIB retrieval or the provider's accuracy/availability. The separate live Shazam fixture is unrelated to lyrics availability. No licensing/completeness claim is made about provider content.

Manual reading stops auto-scroll until Follow playback or a track change. No word-by-word karaoke, audio-derived forced alignment, translation, automatic correction of erroneous LRC timestamps or full-screen album-art/music mode is included. Source LRC timing quality still determines sync accuracy. New strings use English fallback. Independent implementation; no Flow source files copied.

## Phone checklist

1. Tap CC: Lyrics should open directly, without toggling native captions. Hold CC and use gear → Subtitles to verify native caption selection remains reachable.
2. Play a known studio track with accurate title/artist/duration and no cached lyrics. Open Lyrics with automatic lookup on; verify the metadata disclosure and actual LRCLIB result. This live provider step is essential and was not tested here.
3. Compare timed highlighting/scrolling with the audio; pause, seek and change speed. Browse manually, then tap Follow playback. Adjust timing if needed; plain lyrics must not pretend to be synchronized.
4. Advance the queue with Lyrics open. Title/text should switch to the current track, old lookup dialogs/results must not attach to the new track, and tap/export/import must reference the correct track.
5. Import custom or plain lyrics, reopen the sheet and confirm no automatic replacement. Turn automatic off and reopen an uncached track: no automatic lyrics request should occur. Existing imported/cached lyrics should still follow offline.
6. Test no results, ambiguous results, unknown duration, provider/network failure and mismatched music-video duration. Verify manual Lookup/import remains usable; no false success claim or repeated popup loop.
7. Close the sheet mid-request, delete/import lyrics during lookup, rotate/recreate and reopen. Confirm stale results cannot overwrite newer data and requests stop on closing.
8. Recheck portrait/landscape, large fonts, keyboard/layout, PiP, background playback, Shazam, native/imported captions, queue search/bulk Undo and sleep countdown.

## Validation

- [Final build 49275592375](https://github.com/ZahidIUBAT/zTube/actions/runs/49275592375): signed ARM64 compilation, certificate pin, APK inventory, runtime audit, full mobile/shared regression suite and public Release upload passed.
- **1,518 tests total: 1,517 passed, 1 skipped, zero failures/errors.** Eighteen new component tests cover metadata extraction, retained version labels, exact/normalized timed match, missing metadata/duration, three-second tolerance, ambiguous/plain/wrong-track/artist rejection, punctuation-only rejection and saved/imported cache preservation.
- [Live Shazam fixture 49275592429](https://github.com/ZahidIUBAT/zTube/actions/runs/49275592429): passed, Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. This tests Shazam, not LRCLIB, and is not a device microphone test.
- APK **48,549,317 bytes**, SHA-256 `8373bcfc0c5918b568ab7abffb99aaadcd1c2586d0dd02634bcd806d2aa11ae4`; public asset digest matches successful build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.
- Archive CRC/version/root-bundled workflow equality and mobile XML verified (1,462 entries). Release-verification tooling: nine tests passed. Final runtime-surface audit passed without weakening its restrictions.

Source commit: `f2d353173e2bc7fead0358fe7bcd4e36c9b7d04e`. Archive **5,843,308 bytes**, SHA-256 `4c52d52d7004d1f4c4e97f91dfba73494f1cb999c56e1709efbf91c16ef6b753`. Runtime-surface audit: **208 mobile Java / 264 mobile XML**.

No physical-device test was performed. Component/regression tests do not establish live LRCLIB success, actual audio/lyric synchronization, queue/video switching, lifecycle/PiP, keyboard/accessibility or phone layout.
