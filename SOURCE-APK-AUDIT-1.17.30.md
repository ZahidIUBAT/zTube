# Source and APK content review — 1.17.30

## Bottom line

There is optional **source/repository bulk**, but this is not the same as unnecessary content installed on the phone. The APK has large functional dependencies. This review did not establish that those dependencies can safely be deleted. No functionality, translation, native library, signing metadata or optimization profile was removed based only on size or filename guesses.

This is a packaging/source review, **not** a complete class/resource reachability analysis, malware scan, secret scan or certification that every shipped byte is essential.

## Evidence

Actual signed 1.17.30 APK inspected inside CI, not a debug surrogate. Check `150531333497` on [run 48942193984](https://github.com/ZahidIUBAT/zTube/actions/runs/48942193984). The artifact includes the full inventory JSON. Artifact downloads to this workspace were blocked, so CI's read-only ZIP inventory is the source of APK counts/sizes.

APK: **48,114,209 bytes** (48.11 decimal MB / approximately 45.89 MiB), 1,636 file entries.

| Group | Stored entry payload | Expanded payload | Entries |
|---|---:|---:|---:|
| Native ARM64 libraries | 30,296,144 B | 30,296,144 B | 4 |
| DEX bytecode | 12,394,152 B | 32,691,112 B | 4 |
| Resources, including resources.arsc | 4,990,518 B | 5,581,717 B | 1,504 |
| Assets | 140,069 B | 377,169 B | 17 |
| Metadata / other | 64,844 B | 203,700 B | 107 |

ZIP entry payload totals omit archive headers, alignment padding and the APK signing block; do not expect them to sum to the APK file size. Expanded payload is neither installed-data size nor runtime RAM usage.

### Largest native dependencies

| Library | Bytes | Assessment |
|---|---:|---|
| libj2v8.so | 20,511,728 | Biggest item. The pinned MediaServiceCore explicitly includes J2V8 for main-source signature/nsig/PO-token processing. Removing it is not safe without an independently tested replacement. |
| libcronet.143.0.7445.0.so | 6,500,848 | Used by the media transport and failover paths. Removal changes playback/network behavior. |
| libconscrypt_jni.so | 2,871,488 | Network/security-provider feature remains exposed in mobile settings. Not established as unused. |
| libglide-webp.so | 412,080 | WebP image-decoding dependency. Not proven disposable. |

All native entries are ARM64; no x86, x86_64 or armeabi-v7a payload was present. Native libraries are stored uncompressed; that is not evidence of waste by itself, since Android can map native libraries from the APK.

### Assets and other content

- Baseline profiles remain intentionally: `assets/art-profile/baseline.prof` and `assets/dexopt/baseline.prof` serve different install/runtime consumers; they are not presumed redundant just because they share a filename.
- JavaScript solver assets and the public-suffix database have functional consumers. They are not debug dumps.
- The filename heuristic found **no** nested APK/ZIP, Java/Kotlin source files, signing-key filenames, log files, `.git`, website, or test-directory entries matching its patterns in the APK. This does not prove the DEX contains zero unused classes or that no unwanted content can exist under another filename.
- Licenses and metadata are not considered disposable. Normal library/framework logging or accessibility is outside the removed custom app runtime surface.

## Source/repository findings

Measured within `zTube-v1.17.30-Source.zip`:

| Source area | Expanded bytes | Compressed entry payload |
|---|---:|---:|
| website/ | 1,230,261 | 1,119,593 |
| docs/ | 1,617,976 | 643,661 |

Together those directories account for roughly **1.76 MB of compressed payload**, about 32% of the current source ZIP. They are useful project material but not required as installed app content. Moving them out of future build-input archives is an optional distribution cleanup, not a phone-performance optimization. They were retained rather than silently deleting documentation.

At inspection time the repository root held 12 versioned source archives totaling **120,085,186 bytes**, including the current archive. Historical archives are not recursively embedded in the current source archive and are not shipped in the APK. Cleaning historical copies would reduce checkout size but not APK size; removing them in a new commit would not erase Git history.

No `.apk`, `.jks`, `.keystore`, `.class`, `.log` or `.DS_Store` file was found by the source-tree filename check. Tests, CI scripts and benchmark-module sources are build/development inputs, not a reason on their own to expect a larger release APK. They have not been deleted to make test totals look cleaner.

## Worthwhile next steps, separately scoped

1. **Optional lean source distribution:** retain docs/website in the repository or a separate documentation archive but omit them from build-input ZIPs after checking documentation/build references. Expected saving concerns source downloads, not installed app size.
2. **Investigate unused app/shared code and resources:** app-local release `shrinkResources` / `minifyEnabled` lines are commented out. A controlled shrinking experiment, reflection/JNI/serializer keep-rule review, and full regression plus device pass could identify real DEX/resource savings. Do not promise a size reduction from an unrun shrink build.
3. **Native-engine changes require feature work:** the largest potential size target is the JS engine, not leftover images or test files. Replacing/removing it without playback/token verification risks breaking videos. Likewise, do not remove alternative networking/security/image engines without tracing their consumers.
4. **Preserve translations and profiles:** language/resource pruning changes supported behavior, and profile removal may harm startup. Neither is an automatic cleanup.

No unmeasured speed/battery benefit is claimed from this inventory.

## Dependency evidence

Pinned MediaServiceCore commit `52fecea0b697987739813cc747148671bed3f49e`:
- `youtubeapi/build.gradle` explicitly declares `implementation dependencies.project(':j2v8')` and documents signature/nsig/PO-token use.
- `youtubeapi/src/main/java/com/liskovsoft/googlecommon/common/js/V8Runtime.java` imports and uses `com.eclipsesource.v8.V8`.
- Main-source nsigsolver and PO-token packages and assets are present at that pin.

These are functional dependency indications, not proof that every method in every dependency is reachable.
