# zTube 1.17.42 (11742) — Shazam-only playing-song recognition

## User-visible changes
- Removed the experimental Google song-recognition RPC, public app key, Google-app handoff, handoff text, and obsolete protocol/transport classes and tests. Recognition now uses **Shazam only**. Normal YouTube search/content features remain separate.
- Microphone action now says “Identify a playing song.” Humming/singing support is explicitly not claimed.
- Captures 192,000 mono PCM16 samples at 16 kHz (12 seconds) in memory, then releases the microphone before fingerprinting/network matching. Incomplete reads, microphone failure, silence/no spectral peaks, network failure, service failure, rate limiting and an explicit no-match response are handled separately.
- Generates the spectral fingerprint locally in Java; only the signature, its duration, timestamp, temporary random request IDs and generic client headers go to `amp.shazam.com` over HTTPS. No raw recording file, account cookie, Google token, advertising identifier or geographic coordinates is sent. No audio files are saved, no recognition requests are logged, and there is no automatic provider fallback or background listening.
- Shows recognized title/artist in zTube. The user can choose “Search this song on YouTube”; remote service links are not launched or guessed.
- Preserves popup-free deliberate activation, system microphone permission, visible listening/matching states and Cancel. Leaving Search/backgrounding cancels capture and pending work. Cancellation cannot retract data already delivered to Shazam.
- Fixes the cropped pulse with a dedicated 112×112dp stage around the centered 88×88dp microphone. The full 1.12× pulse (98.56dp) fits inside the reserved stage; its clipping flags allow the envelope. Matching animation and reset behavior are retained.
- Full-page theme background, bottom input, account-backed history/suggestions, continuous navbar swiping and existing playback behavior are unchanged.

## Licensing and privacy
- Fingerprinting algorithm/signature-format adaptation: **shazamio-core**, MIT, © 2024 dotX12, source revision `083d6388c78e388c6fb5dc68c39effe523298daf`. FFT implementation is local Java. No additional native engine or recognition SDK is bundled.
- Full MIT notice is packaged in the APK at `assets/licenses/shazamio-core-MIT.txt`; source notices and privacy policy are updated.
- Audio fingerprints are audio-derived data, not guaranteed anonymous. Shazam receives the connection IP and controls its own processing/retention. zTube makes no claim to control Shazam/Apple's retention.
- This uses Shazam's undocumented discovery endpoint, not an official licensed Shazam SDK. Service availability/protocol can change.

## Verification
- Final source commit: `fa675ea3fc689248d78ccf7d4ed2e04debd39f7c`.
- Source ZIP: 1,381 entries; 5,510,714 bytes; SHA-256 `c08d7e4cede737b9acc11b1fc048ebf9189481ce42f47a9fb9b151e004b3dd8d`.
- Local runtime-surface audit: passed, 170 Java / 252 XML files.
- Retired Google recognition endpoint/key/intent strings: zero matches in mobile Java/XML.
- **Live verification passed**: https://github.com/ZahidIUBAT/zTube/actions/runs/48978050316 . Uses the exact Java fingerprint source extracted from this release ZIP, compiled on an ephemeral runner.
- Independent NumPy FFT direct-PCM golden: **1,349 / 1,349 peaks agree** within explicit magnitude/bin tolerance; frame/band and total peak counts agree. The deterministic generator is included; no microphone/music recording is bundled in the golden vector.
- **Actual Shazam result:** “I Will Survive” — Gloria Gaynor, track key `482734446`, from an approximately 12-second segment of the upstream public `Gloria.ogg` example (pinned Git blob `70815e869b3c0b5a37ffc6c82f7988c01556f06d`). The independent Rust shazamio-core 2.0.0 fingerprint of the same PCM independently returned the same track key. This expected identity is pinned in the test. Public test audio is fetched only on the ephemeral runner, not bundled or uploaded as an artifact.
- Live check ID: `150644210879`.
- Final APK/regression run: https://github.com/ZahidIUBAT/zTube/actions/runs/48978050296 — **passed** (build, signing, runtime-surface audit and full mobile/shared regression execution).
- Tests: **1,231 passed**, 1,232 total, zero failures/errors; one existing optional offline benchmark skip. Retired Google protocol tests were removed and replaced with Shazam fingerprint/parser and pulse-envelope coverage.
- Signed APK: https://github.com/ZahidIUBAT/zTube/actions/runs/48978050296/artifacts/16618775991 ; extract `zTube-1.17.42-arm64-v8a.apk`.
- APK SHA-256: `9ac467dac384b275e74656598cdfc4c4efd3ed5d4ce082f3dd597b0ffb440412`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin matched.
- Regression check: `150647094810`; regression artifact: `16618214433`; build log: `16619280601`.

## Validation notes and remaining device checks
Earlier superseded runs exposed test-harness issues (missing decoder, sample-rate-conversion boundary rounding, and mistakenly treating a fixture filename as its song title). The first synthetic golden also compared direct microphone PCM against a reference that secretly resampled even a 16 kHz WAV. That was an invalid identical-input comparison; it was replaced with an independent NumPy direct-PCM reference, retaining the same strict match threshold. The separate live test still cross-checks against Rust. A Maven HTTP 429 also blocked an earlier regression attempt; none of these runs is claimed as a pass.

The live match is stronger evidence than compilation, but **does not test this phone's microphone, routing, physical speaker/noise conditions, or animation appearance**. Those require device verification. No promise is made that every recording will match. Google recognition and humming are intentionally absent.
