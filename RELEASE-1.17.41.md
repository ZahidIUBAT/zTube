# zTube 1.17.41 (11741) — quieter recognition controls and motion

## Changes
- Removed the repeated in-app recognition consent dialog. Deliberately tapping the microphone now starts the existing bounded recognition flow once Android microphone permission is already granted. The on-page Google/audio disclosure remains visible. Merely selecting Search still does not record or open the keyboard.
- Removed the repeated Google-app handoff confirmation dialog. “Open Google song search” now launches that explicit Google-only intent directly. An inline note beside the action explains that results stay in Google and zTube passes no recording during handoff. The unavailable-app message is retained.
- Added a gentle rounded microphone pulse during listening and a separate themed indeterminate progress indicator during matching. The pulse is an activity cue, **not** a measured audio waveform/level meter. It respects disabled system animators on Android 8+.
- Animation/progress reset on completion, failure, cancel, leaving Search and backgrounding. Cancel remains visible during recognition. Navbar, theme and history/suggestions behavior are unchanged.
- Android-controlled permission prompts remain when required. Approval still does not auto-record; a subsequent deliberate tap is needed.

## Verification
- Source commit: `ee36489ebb0838605169af70c6900620600132b1`.
- ZIP: 1,376 entries; 5,490,820 bytes; SHA-256 `9c86730419f0e0f8e4efefef04d8dcac62f6a9c5bf191c437515cdec4a5a7429`.
- Local runtime-surface audit passed: 171 Java / 252 XML files.
- Added motion-state transition/reset regression coverage.
- CI: https://github.com/ZahidIUBAT/zTube/actions/runs/48972549644 — **passed on unchanged retry**. First attempt was blocked before test execution by Maven HTTP 429 for Robolectric `nativeruntime-dist-compat:1.0.18`.
- Tests: **1,233 passed**, 1,234 total, zero failures/errors; one existing optional benchmark skip.
- Build, release identity, runtime-surface audit and regression execution passed.
- APK: https://github.com/ZahidIUBAT/zTube/actions/runs/48972549644/artifacts/16616448353 ; extract `zTube-1.17.41-arm64-v8a.apk`.
- APK SHA-256: `8f74669ff729433608fba54a70b59ae5cb12100712d17e97a16845d88ccaaa64`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin matched.
- Regression artifact: `16617160275`; build log: `16616353837`.

## Remaining limits
This is a UX change, **not a fix for the unresolved in-app Google recognition endpoint failure**. Song/humming matches and Google-app handoff still require live device verification. No physical-device animation/appearance test was performed here.
