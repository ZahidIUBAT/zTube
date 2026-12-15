# v1.17.74 — screenshot-driven Music player work (held)

First stage: artwork-derived tonal roles instead of a fixed accent; bounded dominant-hue sampling with transparent/border rejection and monochrome fallback. Late image callbacks are checked against both track and artwork identity, and ignored after release. Colors are local to the player; no app-wide theme changes.

Screenshot layout: larger cover, Share/Like beside track details, labelled wider Play/Pause, rounded Previous/Next, queue/sleep/lyrics/repeat/download bottom group. Share uses the existing share action. No shuffle or overflow added. Existing feed/navigation and v71 cleanup remain pinned.

Lyrics now toggle inside the artwork region and reuse the existing cache, sync, line-seek and cancellation logic; Lyrics options opens the existing management sheet. Music sleep selection uses hour/minute wheels (1–120 minutes), end-of-song, cancel and timer cancellation through the existing backend. Unsupported fade-out, finish-after-expiry and saved-default options are not shown. Fullscreen lyrics/miniature-artwork metadata parity remains outstanding. Do not claim these as done or exact Metrolist parity. Release held pending compilation, full suite and synthetic visual review. Device validation is not performed.

## Implementation details and review
- Heart control retains existing account Like/rating action, rather than introducing a separate favourites store. Share calls the existing track share action.
- Seek shows actual buffered position and uses a tall narrow handle; the track keeps its own inset thickness within the 48dp touch region.
- Local artwork colors extend to Music's system-bar inset backgrounds and icon contrast; normal video chrome still uses its original branch.
- Adaptive bitmap loads explicitly disallow hardware bitmaps before sampling. Color callback checks both track ID and image URL; release rejects late color changes. Flat/transparent art gets a deterministic neutral fallback.
- Added color contrast/sampling, stale callback, embedded lyrics toggle and Share-dispatch regressions. Initial color-test native TLS setup failure was corrected with the same Robolectric Conscrypt isolation used by existing player tests; no runtime TLS code changed.
- Early synthetic review caught an oversized seek-track fill; layer insets now separate visual thickness from touch height. Early renders are not the final evidence.
- Final validation in progress: source `6f02ffb5a85dc1ffb699def58b64a4ca03ef3f74`, CI run `49613625973`. Release remains held until reviewed results are available.

## Latest validation — release still held
- Source `d3cc04b345dfe1972e2e6df39bee78dcb4e68f32`; ZIP SHA-256 `32dc1a210cad5f3a03fcfddcdd0dbc5a1418d73f7b6371a85f048e4a89e57141`.
- [CI 49615533212](https://github.com/ZahidIUBAT/zTube/actions/runs/49615533212), including retries: latest Android source compiles/signs, baseline signer matches, APK inventory and runtime-removal audit pass. Music foundation and live Shazam workflows pass. Full regression is blocked before execution downloading Robolectric `nativeruntime-dist-compat:1.0.18` (earlier attempt blocked by JUnit). No passing full-suite claim for v74.
- Earlier source `6f02ffb` ran 1077 mobile tests, 1 failure and 1 skip: adaptive secondary-text contrast below 4.5 in one palette. Corrected in `d3cc04b`; native rerun of that fix remains blocked by dependency transport. Other new panel/sampling tests in that executed run did not fail.
- Synthetic renders from `6f02ffb` were retrieved/reviewed, including red-seed adaptive layout. Thin track, buffered progress, heart/share row and labelled transport are visible. Final post-contrast-fix native renders are still required. These are synthetic placeholder-art layouts, not phone/provider screenshots.
- Local checks: 25 Python guards pass; mobile AST parse 216 files/0 errors and runtime audit 216 Java/267 XML pass. Feed/navigation identities remain pinned. No v74 release created; v73 remains the published prerelease.
- Still outstanding: successful full Android/shared run on corrected colors, final render review, and actual phone testing. Advanced timer behaviours and exact/fullscreen lyrics parity are deliberately not claimed.
