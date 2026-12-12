# zTube 1.17.25 — YouTube and YouTube Music links

Status: candidate; CI pending. This is cumulative and includes all 1.17.24 player/UI/lifecycle/certificate work. Keep installed 1.17.22 for the deferred Shizuku baseline; no need to install 1.17.24 separately.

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
