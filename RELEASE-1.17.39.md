# zTube 1.17.39 (11739) — recognition transport, search history and navbar tuning

## Changes
- Replaced the ordinary, fully buffered recognition upload with an HTTP/2 duplex request. The configuration flushes first; a separate bounded microphone writer sends PCM frames while the response reader can receive results. Capture remains limited to 12 seconds/384,000 bytes, with cancellation and finite network deadlines. Only the existing Google endpoint receives audio; there is no alternate provider.
- The previous transport did not match the duplex form used by the researched YTAssist endpoint. This fixes that mismatch, but is **not proof of the cause of the user's device failure or a successful live match**. The endpoint remains undocumented and may reject the public client identifier or stop working.
- Distinct UI messages now distinguish a completed no-match response from microphone failure, connection/timeout failure and Google service rejection (including nonzero gRPC status). No raw responses, audio or account data are logged.
- Bottom Search field now requests history for an empty focused query and live suggestions while typing, using the same account-backed YouTube `MediaServiceSearchTagProvider` as the existing results screen. No fabricated local-only history or separate synchronization database. History availability depends on sign-in, account settings and YouTube's response; live cross-device sync was not verified here.
- Tap a suggestion/history row to search; use its arrow to refine the query. Typed requests debounce for 200 ms; stale responses are rejected and pending requests are cancelled on blur/leave/background. Refreshing the field requests current service data again.
- Keyboard insets move Search contents above the IME. Merely selecting Search still does not open the keyboard. The full-page theme background remains intact.
- Navbar swipe distance increased from half an item width (24dp minimum) to approximately 57% (28dp minimum): about 14% more travel on normal layouts. Continuous physical-direction, navbar-only scrubbing is retained.

## Verification
- Source commit: `e07ec3a39fbf36821e71f5de36f18e4e83f5fc7d`.
- ZIP: 1,372 entries; 5,487,685 bytes; SHA-256 `98af47bb5379d1e9585a3b7987ef3b2e823c913654efef08afd889fd00cc9a3c`.
- Local runtime-surface audit passed: 169 Java / 252 XML files.
- Added tests for asynchronous duplex config/audio ordering, writer-failure cancellation, the slightly longer navbar threshold, and the landing field/suggestion list structure.
- CI: https://github.com/ZahidIUBAT/zTube/actions/runs/48968379871 — APK build, release identity and runtime-surface audit passed; **regression execution blocked** on both attempts by Maven HTTP 429 while downloading Robolectric `nativeruntime-dist-compat:1.0.18`. No passing-test count is claimed for this release.
- Signed APK (second attempt): https://github.com/ZahidIUBAT/zTube/actions/runs/48968379871/artifacts/16614708125 ; extract `zTube-1.17.39-arm64-v8a.apk`.
- APK SHA-256: `abfff3de3bfcf1dec624f15839d527806b77112e2ede26c771ffdf878e024029`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin matched.
- Second-attempt build log artifact: `16614737110`; tests diagnostics artifact: `16614672343`.

## Device verification still needed
Test playing-song and humming matching, signed-in history from another device, live suggestions, keyboard layout on the user's device, and navbar feel. This environment has no microphone/device and cannot reach Google's recognition service. Successful compilation and offline tests do not establish recognition or sync success.
