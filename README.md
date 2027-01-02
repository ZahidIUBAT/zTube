# zTube

Android ARM64 app. Current stable release: **v1.17.97**.

- [Download APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.97/zTube-1.17.97-arm64-v8a.apk)
- [Release details and verified identity](RELEASE-1.17.97.md)
- [Current status and remaining work](MUSIC-WORK-STATUS.md)
- [Latest phone-report investigation](INVESTIGATION-1.17.93.md)

## Repository layout

| Path | Purpose |
| --- | --- |
| `zTube-v1.17.97-Source.zip` | Current application source, including Gradle wrapper, licensing/notices and Android tests |
| `.github/workflows/` | Android build/signing/release, visual review and contract workflows |
| `.github/scripts/` | APK verification, runtime audit and regression checks |
| `.github/fixtures/` | Minimal historical regression baselines and integrity manifest |
| `music-foundation/` | Canonical Java contracts and tests, verified against the Android archive |

The Android build workflow selects the highest version recorded in `BUILD_VERSION.txt` inside root-level `zTube*.zip` files. Retain the current archive; the minimal fixture ZIPs are not build candidates.

## Local checks

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s .github/scripts -p 'test_*.py'
PYTHONDONTWRITEBYTECODE=1 python3 music-foundation/verify-android-copy.py
./music-foundation/test.sh
```

The foundation test requires JDK 11 or newer. The Android build additionally needs the SDK/NDK and pinned source modules provisioned by `.github/workflows/build-ztube.yml`. Extract the application archive into an ignored `.work/` directory for local inspection; it is disposable, not the canonical source. The archive's own README and Gradle files contain app-specific build information.

## History and cleanup

The current source archive and recent audited/public baselines are retained in the checkout. Earlier archives, release notes and retired design/render artifacts remain in Git history. Regression tests that need historical source comparisons use small, byte-identical fixtures instead of entire old application archives; see [.github/fixtures/README.md](.github/fixtures/README.md).

Git history and recovery stashes are intentionally preserved. Cleanup does not rewrite history, remove GitHub releases, alter the published APK, or claim completion of the device-validation backlog.
