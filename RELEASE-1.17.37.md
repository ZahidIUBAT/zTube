# zTube 1.17.37 (11737) — Search landing and Google song recognition

## Changes
- Search is now a checked page in the existing persistent bottom navigation, including continuous navbar-only scrubbing. Merely selecting Search does not open the keyboard.
- Bottom text entry accepts a query; submit opens the existing Search results screen. Results retain their existing back navigation to the Browse/Search landing.
- Central microphone action offers Google-only song, singing and humming matching using the undocumented YouTube Music YTAssist RPC on `embeddedassistant.googleapis.com`.
- Explicit per-use disclosure precedes microphone access. Android permission approval does **not** start recording: tap again and confirm to listen.
- Capture is foreground-only, mono PCM, at most 12 seconds/384,000 bytes. Listening, matching, cancel, no-match/unavailable and match states are displayed. A match opens a search for its validated YouTube video URL.
- Leaving the Search page or backgrounding the activity cancels capture/network work. No audio file, account cookie, alternate recognition provider, redirect or third-party fallback is used. Request/response bodies are not logged. Google may process/retain submitted audio under its policies; zTube makes no claim about Google's retention.
- HTTP deadlines, response/frame/recursion limits and strict 11-character video IDs bound processing. The app key is a public YouTube Music client identifier, not an account credential.
- Search selection is retained during menu refresh and configuration restoration. Existing status/nav styling, physical-direction continuous swipes and playback integration are retained.

## Implementation limits
This is an experimental undocumented Google endpoint, not an official supported integration. Access, protocol or the public client key can change without notice. No live microphone/device or end-to-end Google match has been verified in this environment. Playing-song and humming recognition are intended modes of this endpoint, **not a promise of successful matches**. zTube records a bounded clip first, then uploads it; cancel cannot retract bytes Google already received. Song metadata is not guessed: the match button searches the returned video URL. Existing speech dictation remains a separate results-screen feature.

## Verification
- Source commit: `c2114a8ea152d2b94fbf8f3bc8c2eaf1c49ac335`.
- Source ZIP SHA-256: `89adea8e150cfed5ea7048302531b3a5105bf58f46c72a8e9d2a429a466c6676` (1,370 entries; 5,484,101 bytes).
- Local Java/XML syntax parsing passed. Runtime-surface audit passed: 168 Java files, 252 XML files.
- Eight new wire tests cover video IDs, unrelated messages, framing round trips, oversized/compressed/truncated messages, invalid protobuf and locale fallback.
- Final CI: https://github.com/ZahidIUBAT/zTube/actions/runs/48960460767 — **passed**.
- Regression suite: **1,223 passed**, 1,224 total, zero failures/errors, one existing optional offline benchmark skip.
- Signed APK: https://github.com/ZahidIUBAT/zTube/actions/runs/48960460767/artifacts/16610759602 (extract `zTube-1.17.37-arm64-v8a.apk`).
- APK SHA-256: `f8f8bc096eec2c13d62f1578a3e433dce6c3bf2332dcd280b45212e0d02cc28f`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured signing key and baseline pin matched.
- Regression results artifact: `16611167741`; build log artifact: `16611272991`.
- Earlier superseded runs were cancelled; the first implementation compiled and produced a signed APK but failed the runtime-surface guard for two extra hooks. Those hooks were removed; the guard was rerun locally and passed. Do not use superseded artifacts.
