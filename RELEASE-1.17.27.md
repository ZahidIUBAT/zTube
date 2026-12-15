# zTube 1.17.27 — accessibility customization and diagnostics removal

## Status

**Build and audit passed.** Android release compilation, signing/identity verification, runtime-surface checks, and the expanded regression suite succeeded.

Source: `zTube-v1.17.27-Source.zip` (repository root), version code `11727`.

## Removed from the mobile app

- Custom accessibility delegates, grouped card descriptions, custom seek-bar accessibility actions/events, pane announcements, dynamically supplied content descriptions, and mobile XML accessibility metadata (102 attributes).
- In-app diagnostic-log collection, the logcat reader/ring buffer, redaction/export code, and the About-screen log-sharing action/search entry/translations.
- Stats-for-nerds menu row, overlay container/icon, and Media3 debug manager.
- Per-load, rung-change, open-phase, feed/thumbnail and launch diagnostic listeners/timing hooks; direct logging statements in mobile and shared application Java source.
- Network diagnostic callback; the independent callbacks responsible for reconnect, network-sensitive routing and metered buffering remain.
- Shell-controlled debug experiments, transport shaping, synthetic bot walls/decoder faults, benchmark build variant/profileable manifest, fixture activities/media, and standalone network/benchmark tooling.
- Obsolete tests specific to deleted diagnostic features. Playback and UI regression tests remain; additional playback/network tests were added to the CI selection.

## Functional dependency audit

Some earlier diagnostic entry points performed non-diagnostic work. Their functional responsibilities were extracted, rather than discarded:

| Coupling | Retained behavior |
|---|---|
| `NetPath` started/settled opens and supplied recovery identity | `PlaybackSession`: opaque generation key, network scope, tap/open matching, and `OpenSettle` warmup gating. It does not retain titles or emit logs. |
| `LaunchMilestones` ran token initialization after the first frame | `FirstFrameTasks`: one-shot deferred tasks, bounded service-only fallback, activity-specific draw-listener removal, cancellation/reset. Feed/thumbnail measurement is gone. |
| Media3 analytics API also carries playback events | First-frame ownership, loudness normalization, resume/forbidden-request recovery listeners retained. Diagnostic-only listeners removed. |
| OkHttp events affect IPv4/IPv6 fallback | Routing observer retained; diagnostic timing listener and allocations removed. |
| Bandwidth/network observations affect playback | Startup bandwidth estimates, failover deadlines and network verdicts retained; these are playback inputs, not telemetry exports. |

Captions/subtitles and their style controls, translations outside removed feature labels, keyboard/touch seeking, accounts, downloads, background playback/PiP, and user-facing playback errors remain.

## Audit evidence

- Source ZIP CRC and internal version metadata validated; Gradle wrapper executable mode preserved.
- Root/archive workflow, release verifier/tests and signer pin parity checked.
- All **599 Java files and 381 XML files** in the candidate archive parsed successfully locally (not a substitute for Android compilation).
- New mandatory `audit_runtime_surface.py` checks **162 mobile Java files and 251 mobile XML files** for retired runtime hooks, logging calls, accessibility customization, and benchmark source-set reintroduction; checks essential scheduler/session gates still exist.
- Removed resource-name references checked against the previous source archive: no remaining Java/XML references to removed named resources found.
- Local release-verifier unit tests: **9 passed**.
- Archive delta from 1.17.26: **81 removed / 5 added / 303 modified files** (renamed scheduler/test and extracted session class appear as removal/addition). The archive shrinks from 12,292,247 to 5,455,938 bytes, largely because obsolete fixture/tooling files were removed. **This is not an APK-size or runtime-performance measurement.**
- Source ZIP SHA-256: `6584806aef24e7203ec84c0fd06cbfe9c2c4734b28ea372c79d5cbf4915db6c0`.

## Scope and limitations

This removes the custom mobile accessibility implementation and custom runtime diagnostic/profiling features. It does **not** make Android or third-party standard widgets inaccessible, remove framework/library-generated logs, or remove every accessibility/statistics implementation in bundled upstream TV/library source. CI build logs, regression-test reports, release-signing checks and embedded optimization profiles are deliberately retained: they validate/optimize the release and are not an in-app diagnostic service.

No physical-device test or measured speed/memory/battery improvement is claimed. Removing custom descriptions/actions can make this app harder to use with TalkBack. This is an intentional functional trade-off requested for this release, not an accessibility improvement.

## Build verification

Verified workflow: https://github.com/ZahidIUBAT/zTube/actions/runs/48929313327 (successful retry, attempt 2).

- Source/build commit: `c24c0235ce63bf127a1421f0fc023acfb68ee8a6`.
- Android/UI/playback/network regressions: **328 tests, 0 failures, 0 errors, 0 skipped** (check `150492546452`).
- Runtime-surface audit: passed in CI.
- Release verifier: 9 tests passed; package/version, ARM64-only ABI and non-debuggable build checks passed.
- Signer matches both configured key and pinned certificate (check `150491718892`).
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`.
- Latest successful APK SHA-256: `ae5a8e4d3cdb2c0c261d7cf0fa1cf516787a4769f9157b3287c6ef0145651336`.
- Download artifact: [`zTube-1.17.27-arm64-v8a-apk`](https://github.com/ZahidIUBAT/zTube/actions/runs/48929313327/artifacts/16597273115), artifact ID `16597273115`. Extract `zTube-1.17.27-arm64-v8a.apk` from it. The run also lists an older attempt's same-named artifact; the link here identifies the successful retry.

Earlier compile checks caught missing caption/scheduler imports and an orphan field annotation; these were corrected. CaptioningManager remains because Android places caption styling APIs in its accessibility package. Removed 26 obsolete baseline-profile entries for deleted classes.

The first regression attempt could not download Robolectric’s Android runtime. Runtime resolution was moved to Maven Central’s canonical HTTPS endpoint; a subsequent run encountered HTTP 429 rate limiting. The successful retry above completed all 328 selected tests. These infrastructure failures were not treated as passing tests or bypassed.

The signing result establishes configured-key/pinned-baseline agreement, not an independent comparison with an APK currently installed on a physical phone.
