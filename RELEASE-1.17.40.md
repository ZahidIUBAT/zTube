# zTube 1.17.40 (11740) — premature recognition completion

## User-observed failure
The user reports that recognition stops after 2–3 seconds and displays “No song matched.” The client previously classified any empty successful HTTP stream as a no-match, even if capture had not completed and no successful gRPC completion status was present. This is an established client-side classification defect, **not proof of the server's reason for closing the stream**.

## Changes
- A no-match now requires completed capture, exhausted response processing and explicit gRPC status 0. Early closure, missing status, nonzero status and bounded/truncated processing are service failures, not claims about the user's melody.
- Added four completion-policy regression tests.
- Added an explicit “Open Google song search” option after recognition failure. A disclosure explains that this opens the installed Google app's music-search activity and that results remain there. No audio/query/account data is passed in the intent. No automatic fallback, browser or non-Google recognition provider is involved.
- Devices without the Google music-search activity get an honest unavailable message, not a crash or an unrelated speech-recognition fallback.
- Search suggestions, synced-history service integration, theme background and navbar sensitivity from 1.17.39 are unchanged.

## Limitations
**This release does not establish that the in-app YTAssist recognition endpoint works.** It corrects misleading completion handling and provides an explicit official-app handoff where supported. The server's early termination still requires live endpoint/device investigation. A successful build cannot establish live song/humming matching. Google-app handoff compatibility also needs device verification; no automatic in-app result is promised.

## Verification
- Source commit: `a0a058ad58ff0d500f7f4dcc11510b51269ba2f3`.
- ZIP: 1,374 entries; 5,489,218 bytes; SHA-256 `413a8660d6d4ae198c3a25b7648f2e2b79135378d75be79380729dde45f19f29`.
- Runtime-surface audit passed: 170 Java / 252 XML files.
- CI: https://github.com/ZahidIUBAT/zTube/actions/runs/48970359352 — **passed**, including build, signing, runtime-surface audit and regression execution.
- Tests: **1,232 passed**, 1,233 total, zero failures/errors; one existing optional benchmark skip. This includes the 1.17.39 regression additions that were previously dependency-blocked.
- APK: https://github.com/ZahidIUBAT/zTube/actions/runs/48970359352/artifacts/16614444687 ; extract `zTube-1.17.40-arm64-v8a.apk`.
- APK SHA-256: `1746dd92955e3092d87f0d9829c8ce097d6d288c06cd113ccda80ec598a83eec`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin matched.
- Regression artifact: `16615985767`; build log: `16616005598`.
