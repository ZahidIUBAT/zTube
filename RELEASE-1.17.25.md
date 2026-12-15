# zTube 1.17.25 — YouTube and YouTube Music links

Status: signed ARM64 build succeeded; 265 Android regression tests and 9 release-verifier tests passed. Real-device link/default-handler checks pending. This is cumulative and includes all 1.17.24 player/UI/lifecycle/certificate work. Keep installed 1.17.22 for the deferred Shizuku baseline; no need to install 1.17.24 separately.

## Fixed and covered
- Web domains and custom `youtube://` schemes no longer share a single intent filter. Declare HTTP/HTTPS support for youtube.com, www.youtube.com, m.youtube.com, music.youtube.com, www.music.youtube.com, youtu.be, www.youtu.be, youtube-nocookie.com and www.youtube-nocookie.com, with unrestricted paths.
- Request domain verification on the web-only filter. This is a request, not a claim that Google authorizes this app.
- Route watch links, Shorts, live links, embeds, legacy `/v/` and `/e/` links, playlists, channel IDs/handles/legacy channel paths and supported search links.
- Recognize a supported URL inside share text/captions, including styled CharSequence text. Normalize mixed-case hosts and scheme-less common shares.
- Locally unwrap supported attribution/redirect wrappers with a bounded loop. Do not fetch redirects or promote unrelated hosts.
- A selected song/video with `v=` and `list=` plays the selected item with playlist ID retained; a playlist-only URL still opens the playlist.
- Support query timestamps (`t`, `start`, `time_continue`) and timestamp fragments; reject invalid units/partial timestamps/overflow.
- Strict route/video-ID and exact-host checks avoid mistaking an 11-character channel name for a video or a lookalike domain for YouTube.
- Comment URLs use the same normalization/host rules. Unsupported pages open Home with a generic message instead of a raw intent dump.
- Add link-parser and source-manifest regression tests to the existing Android lane.

## What “every link” can and cannot mean
Supported HTTP(S) domains are eligible to open zTube for all paths, once Android assigns those domains to the app. Watchable videos/songs, playlists and channels route through existing zTube features. This does not create a separate YouTube Music interface or bypass premium, region, account or content restrictions. Specialized pages such as purchases, Studio, sign-in approval, Music browse/artist hubs, posts and other unsupported web features may fall back to Home rather than reproduce the website.

Automatic verified App Links require the website owner to list this package and certificate in its domain association file. We do not control Google's YouTube domains, so “0 verified links” may remain. The release-certificate fingerprint pin validates our APK identity; it is not website App Link verification. User-selected domains can work without automatic verification.

Browsers/chat apps can keep links inside their own browser or explicitly target another app; zTube cannot override that from its manifest. Links on arbitrary third-party tracking/shortener domains also cannot be claimed as YouTube domains. Sharing the target YouTube link to zTube remains an alternative.

## After installation (when ready)
In Android Settings → Apps → zTube → Open by default, choose “In the app” and enable the supported domains, especially `music.youtube.com`. If official YouTube/YouTube Music still wins, review their supported-link settings too. OEM wording varies. Shizuku can inspect/adjust user domain selection later if necessary; no fabricated “verified” state is needed.

## Short phone check
Open a normal YouTube watch link, a YouTube Music song, a Music playlist, a Shorts/live link, a channel handle and a captioned share. Repeat opening the same link while zTube is already running. No extra performance test is required now; retain the existing baseline until profiling is resumed.

## Verified final build
- Actions: https://github.com/ZahidIUBAT/zTube/actions/runs/48915989764
- Build commit: `40ab0fe6a4571b6434cfefabad56d1ee680a13ce`.
- Android regression check `150445605009`: **265 tests, 0 failures, 0 errors, 0 skipped**.
- Release verifier: **9 tests passed**; identity check `150444934856` confirms configured-key and pinned-baseline matches.
- APK artifact: `zTube-1.17.25-arm64-v8a-apk` (48,175,908 compressed bytes), containing the APK and public verification JSON.
- APK SHA-256: `d2c693f7b9af53ca79ede1cdf8f82ff92a5f3b8ea7ff5275bf47b2e7d30dfe9d`.
- Signer certificate SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`, matching the pinned 1.17.24 baseline. No independent comparison with installed/historical pre-1.17.24 APK certificates.
- Source ZIP: `zTube-v1.17.25-Source.zip`, 12,294,466 bytes, 1,434 files; CRC check passed.
- Source SHA-256: `8b349230e834d31677793490ef2a6abbdac6fedf6937d6020da09b14b9d7dc86`.
- Version metadata: 1.17.25 / 11725. Root and archived workflows, verifier scripts and fingerprint pin match; wrapper executable permission preserved.
- Local validation: 285 Java files syntax-parsed plus changed XML and workflow YAML. CI compiled the signed release and ran the expanded regression lane.

Tests exercise parser behavior, malformed/spoofed links, captioned shares, Music track-vs-playlist distinction, channel paths, timestamp variants and source-manifest domain/filter separation. They do not simulate every external browser/chat app, Android/OEM domain-selection behavior, live Google asset-link association responses or content availability.
