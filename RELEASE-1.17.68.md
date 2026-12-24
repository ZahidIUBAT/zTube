# zTube 1.17.68 — dedicated music view (first implementation)

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.68/zTube-1.17.68-arm64-v8a.apk)

## Entry and approved design

Player gear → **Music**. Use **Video view** to return. Back exits Music presentation before the existing video/back/minimize behavior. This is an explicit presentation choice, not automatic music classification or a new global navigation tab.

This implements the approved artwork-first direction from the source review/browser concept. The app has no demo titles, original mock artwork, fake status bar, device border or reserved-navbar annotation. It uses the actual current video's title/author, thumbnail and real playback state. Existing navbar/navigation structure is not replaced or duplicated.

### Artwork and controls

- Large rounded-squircle artwork region, square-capped by available width/height. Current YouTube card thumbnail is contained (`FIT_CENTER`), not stretched or blindly cropped. An audio icon provides the missing/loading/error-image fallback; no album-art provider or invented artist/album metadata is added.
- Title up to two lines, existing author/channel text, loading/error/ended status, position and remaining time. Image identity includes the metadata URL so an ID-only saved-queue item can acquire artwork when later metadata arrives.
- Like, Previous, large Play/Pause/Replay, Next and Repeat icons reuse existing actions. Like keeps sign-in/rating/download-on-like semantics. Repeat opens the existing full playback-mode picker; it does not substitute incompatible three-state semantics. Tooltips use AppCompat on Android 24/25.
- Seek bar supports direct touch scrubbing through the existing exact seek path. A captured video-ID guard rejects a seek after a track switch. Unknown duration, unready engine and live content disable this music scrubber; live/unknown states are labeled instead of inventing a duration. Video view retains full live-edge/DVR controls.
- Queue opens the existing manage-local-queue/saved-queue tools. Sleep timer shows the actual mode/countdown label and opens existing choices. More opens the existing gear menu, retaining track tools/captions/settings.
- Portrait has artwork/lyrics above scrollable controls. Controls are height-capped on short portrait windows so the content region is not completely displaced; enlarged text/short windows can scroll controls rather than shrink essential touch targets. Landscape uses content left, scrollable metadata/transport/actions right.

This is the first native implementation, not a pixel-identical recreation of the HTML concept: actual app icons, platform seek control, theme colors and the existing full-feature lyric header are used. Physical visual approval is still needed on a phone.

### Integrated lyrics

Artwork / Lyrics tabs switch the central content region, retaining transport/actions outside it. Lyrics embeds the **same LyricsSheet controller/content** in a non-sheet presentation rather than adding another provider/cache/request implementation. Standalone CC/gear Lyrics still works in Video view. While Music is open, the Lyrics action switches its embedded tab rather than opening a duplicate lyrics sheet.

Existing automatic lookup policy, metadata disclosure/off switch, saved/imported preference, manual lookup/import/export, timing adjustment, deletion confirmation, line seeking and explicit Follow playback remain. Untimed lyrics remain untimed. No translation, word-level karaoke, invented alignment or new provider is introduced. Track-ID changes cancel stale requests/dialogs and reload current-track state as before.

The embedded header uses the existing responsive tool helper: actions/disclosures can scroll within a capped header, leaving list space. It is denser than the mockup's minimal lyric text panel. Rotation/PiP restoration rebuilds the embedded panel, cancels old requests and may make a fresh automatic lookup attempt when no saved lyrics exist. No claim of a global single lookup across all panel recreations.

### Player/lifecycle boundary

`MusicPlayerView` is an opaque content sibling over the existing watch container. It never creates a player, service, media session, queue or media source, nor calls prepare/release or changes audio routing. Switching Music/Video only adds/removes this UI layer. The original texture/surface/player remain owned by existing code.

**This is not an audio-only/offload/network optimization.** Covering video does not itself stop downloading or decoding it. Existing metered/network/background policies are unchanged. Artwork may use existing Glide loading/cache behavior; no special album art fetch or guaranteed zero-byte image entry is claimed.

The presentation adds no artwork/page swipe recognizer. Back predictive minimization is not started over Music; Back first removes the presentation. Existing player swipes remain on the underlying video container, not the new music layer. Existing browse navbar-only gestures remain unchanged.

On PiP entry the music layer hides so PiP retains video-only presentation; on exit it restores/rebuilds. Configuration changes rebuild the two-column/stacked presentation while retaining selected Lyrics state. Activity saved state restores Music and Lyrics selection, but engine/process behavior remains governed by existing lifecycle code; restoring a view is not proof that an interrupted engine resumes. A normal new player session still defaults to Video. No persistent global Music default is added.

View tick callbacks stop on detach/hidden-window and resume when shown. Embedded lyrics cancels its loads/dialogs on detach; old-generation async results cannot target detached content. Existing sleep timers and queue state are not reset by the Music/Video switching methods themselves; an actual engine restart retains existing timer teardown rules. PiP/background, surface ownership and engine recreation remain high-priority phone checks.

## Licensing and preservation

Independently written Java/view integration based on the approved original proposal; no GPL Kotlin/Compose/Flutter client implementation, branding or artwork was copied. No library/provider/license change. No new broad storage permission, account path, Shazam engine change, note/queue schema mutation or EQ feature.

## Validation

- [Final build 49358938116](https://github.com/ZahidIUBAT/zTube/actions/runs/49358938116): signed ARM64 compilation, signing pin, APK inventory, runtime audit, comprehensive mobile/shared regression suite and public Release upload passed.
- **1,670 tests total: 1,669 passed, 1 skipped, zero failures/errors.** All 14 new structural/component tests passed, including Android 24 construction. These do not certify native screenshots, actual surface/PiP transitions, end-to-end playback or live lyric alignment.
- Earlier source builds were superseded/cancelled as late artwork, state restoration, minimum-SDK tooltip and teardown corrections were added. The final source completed its full pipeline; no test/runtime requirements were relaxed.
- [Live Shazam fixture 49358937948](https://github.com/ZahidIUBAT/zTube/actions/runs/49358937948): passed; Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Not a phone microphone or music-view/provider test.
- APK **48,617,757 bytes**, SHA-256 `0c760f88af5ec1dde4a07f8d1b46a539c25a694180c802791676ba5d51dd0d82`; public asset digest matches final build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.

Local runtime-surface audit: **217 mobile Java / 271 XML**. Release-verification tooling: **nine tests passed**. **14 new structural/component tests** cover presentation creation without playback commands, exact host action routing, content switching/rebuild, unknown/live/unready seek disabling, timeline display without seeking, clock formatting, short-portrait measurement, standalone embedded-lyrics root, late artwork metadata identity and Android 24 construction.

Source commit: `767e1a30e46e0944429b6ef49b88310c186b79fd`. Archive **5,888,574 bytes**, SHA-256 `6c562f1881f6c21777146127a32d53bc69cc604137d214881610823726534e74`; 1,485 entries. Archive CRC/version/workflow equality and mobile XML parsing passed.

## Phone checklist / honest limits

No native phone/emulator screenshot, end-to-end playback/surface/PiP, live LRCLIB, touch exploration/TalkBack or OEM lifecycle test was performed here. The approved browser mockup is not evidence of native pixel/layout correctness. Component tests do not certify full Android inset/font-scale behavior or audible uninterrupted switching.

1. Start a regular video, open gear → Music, switch Artwork/Lyrics and Video repeatedly. Confirm same item, position, audio, queue and notification session, without replay/rebuffer caused by switching UI. Video still renders normally on return.
2. Verify rectangular thumbnails are contained, missing/late metadata gets a fallback then updates, long titles fit and theme contrast is readable in light/dark/Pure Black. Check low-resolution/local media fallbacks honestly rather than expecting true album artwork.
3. Test Like signed in/out, actual download-on-like setting, Previous/Next, Replay and full Repeat mode picker. Confirm mode/queue/timer changes made through other tools are reflected; timer label may lag up to the UI tick interval.
4. Seek by tapping/dragging at the start/middle/end; change tracks while dragging and verify stale seek refusal. Test unknown/live duration, buffering/errors and return to Video for DVR/error details. No fabricated progress/lyric sync.
5. Test saved/imported lyrics, metadata auto lookup/off, manual lookup selection, no-match/error, timed following, manual touch pause/Follow and line seeking. Open picker/import/export and return; verify the current track and stale-result guards. Live LRCLIB/audio alignment still requires listening.
6. Rotate in Artwork and Lyrics; test short landscape/portrait, large fonts, display cutouts, status/navigation bars, controls scrolling and keyboard in lyric dialogs. Make sure underlying video gestures do not intercept music content.
7. Enter/exit PiP, background/foreground, open queue/saved queues/settings/notification actions, and recreate the engine/Activity. PiP must show video, not the opaque music overlay; restored Music must reference the existing current engine/item. Existing background/inactivity policies still apply.
8. Back should first exit Music, then preserve existing fullscreen/minimize behavior. Recheck native/imported captions, all-notes backup, saved queue editing/backup, both sleep modes, signed update installation and Shazam.
