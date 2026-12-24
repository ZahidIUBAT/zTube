# zTube 1.17.62 — device audio-effects integration

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.62/zTube-1.17.62-arm64-v8a.apk) · [Release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.62)

## New player control

Gear → **Device audio effects** → **Open device effects**.

The entry checks for a compatible installed Android audio-effects control panel and a positive current ExoPlayer audio-session ID. It passes that exact session, the app package name and the music content-type hint through Android's standard `DISPLAY_AUDIO_EFFECT_CONTROL_PANEL` action.

- If supported, Android opens the installed device/provider panel. The provider determines which equalizer, bass, spatial or other controls exist, how they look and whether presets persist.
- If no panel is available, show an explanatory status and disable Open. If audio is not ready, ask the user to start playback and reopen the screen.
- If the provider disappears, is restricted or throws during launch, show a failure state rather than crashing or reporting successful EQ activation.
- zTube does **not** instantiate an Equalizer/DSP effect, generate a new audio session, change gain automatically, or create a second player/service/media session. Session zero/global-output effects are not requested.
- Existing reader/queue/lyrics features and navbar layout/gesture behavior remain unchanged.

This is **device-panel integration**, not a built-in zTube equalizer or a guarantee that every device has EQ support. No in-app band editor, preset store, bass/virtualizer algorithm, loudness normalization or waveform visualization was added. This is the first device-effects access step in the audio-controls roadmap.

## Session lifecycle and limitations

Before the user opens the panel, no effects-session broadcast is sent. On explicit opening, zTube announces the current positive session using Android's standard OPEN audio-effect-session action. Reopening that same session avoids duplicate OPEN announcements.

If the player reports a new session after opt-in, announce CLOSE for the old session before OPEN for the new positive session; no panel popup is automatically launched. Engine teardown closes the announced session and clears the opt-in. A new engine needs a fresh explicit panel opening. A failed first panel launch rolls back its announcement; a failed reopen does not deliberately disconnect an earlier successful registration. Broadcast errors are caught; providers that support direct panel/session control may still open.

These broadcasts are notifications to installed providers, not proof that a provider applied processing or released every effect. Provider settings may be device-wide, and passthrough, offload, Bluetooth routing, proprietary players/audio stacks or OEM restrictions may bypass or alter effects. The provider's own reset/disable controls govern its processing; zTube does not claim to reset system EQ on exit.

Opening the external panel invokes the existing Activity/background/PiP lifecycle policies. This feature does not override them or force playback to remain active. If the engine/session changes while an external panel is open, the displayed panel may still refer to its old session even though session notifications were updated; return to the player and reopen it for the current session. No physical provider/OEM handoff was tested here.

Android 11+ package visibility declares only this standard panel action, not broad package enumeration. The handoff includes package/session/content-type metadata; no song titles, audio bytes, account credentials, lyrics or notes are deliberately sent. The installed provider is a separate app/component with its own UI, behavior and privacy policy. No new online request or runtime permission was added by zTube. New labels use English fallback; independent implementation, no Flow source copied.

## Phone checklist

1. Start music/audio playback. Gear → Device audio effects. On a device with a compatible panel, verify Open is enabled and launches the actual provider. Check the provider's supported bands/presets at a safe listening level.
2. Change a setting and listen for a real effect; verify the current audio session is the one affected. Do not treat panel launch or automated tests as proof of audible processing.
3. Return to zTube, advance tracks and reopen. Test player/engine recreation and route changes (speaker, wired and Bluetooth). Confirm old registrations are closed/new positive sessions announced where supported.
4. Try a device/profile without a compatible panel: show unavailable/disabled Open, not a fake equalizer. Before audio initialization, show the ready-session guidance; reopen after playback starts.
5. Disable/remove/restrict a panel between opening the sheet and pressing Open. Verify a readable failure rather than a crash.
6. Check background/PiP and external-panel back navigation under the app's existing background policies. If the session changed while the provider was open, return/reopen and check the new target.
7. Check light/dark/Pure Black, portrait/landscape, enlarged text and sheet scrolling. External provider UI styling is outside zTube's control.
8. Recheck volume, native/imported captions, direct lyrics/auto lookup, queue bulk Undo, sleep timer, Shazam and signed update installation. No physical-phone test was performed here.

## Validation

- [Build 49311054105](https://github.com/ZahidIUBAT/zTube/actions/runs/49311054105): signed ARM64 compilation, signing pin, APK inventory, runtime audit, full mobile/shared regression suite and public Release upload passed.
- **1,542 tests total: 1,541 passed, 1 skipped, zero failures/errors.** Fifteen new intent/state tests cover exact metadata handoff, invalid/session-zero rejection, missing providers, opt-in-only notification, duplicate suppression, session transitions, release/idempotence, launch rollback, notification failure and preserving an earlier registration after failed reopen.
- [Live Shazam fixture 49311054062](https://github.com/ZahidIUBAT/zTube/actions/runs/49311054062): passed; Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Not an audio-effects/device microphone test.
- APK **48,570,489 bytes**, SHA-256 `75c5db5066705ed2be9308733b79564e89346d6838aed085e260895c7f20fd22`; public asset digest matches build identity.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.

Source commit: `95e9460b51805081108ac4e1d4b6d20e0ef28164`. Archive **5,852,585 bytes**, SHA-256 `88ab1b3e058931f612bb8f0cebf312c1595a3060a51649abffff0d57de875868`; 1,468 entries. CRC/version/workflow equality, mobile XML and manifest parsing passed. Runtime-surface audit: **210 mobile Java / 266 mobile XML**. Local release-verification tooling: nine tests passed.

Automated intent/state-machine tests cannot prove an OEM/provider exists, applies audible processing, persists settings, honors session lifecycle or behaves correctly under PiP/offload/Bluetooth. Device listening and external-panel testing remain required.
