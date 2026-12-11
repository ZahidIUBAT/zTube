# zTube 1.17.17 — source release report

Date: 2026-12-11

## Provenance

Based on `zTube-v1.17.16-Source.zip` fetched from ZahidIUBAT/zTube on GitHub.
Baseline SHA-256: `5fb415ee73d74b5a2c15986245df810321a857d51c1a693a24a299ab351b101a`, matching the supplied project status report.

## Changes

- Limit live-chat history to 500 messages on both initial load and incremental appends. The oldest messages are discarded; the current sheet still scrolls to the newest message. This bounds adapter history, not total app memory.
- Clear a recycled chat avatar's outstanding Glide request before displaying the no-photo placeholder, preventing a previous author's image from arriving later.
- Cancel seek-bar show/drag animators after ending touch during detach; settle visibility and drag state for reuse. This avoids continuing those animation updates after detach.
- Player control fades use the shared app motion tokens (150ms enter, 90ms exit, standard easing). Reversing a fade starts from its current alpha rather than flashing to zero.
- Keep the 16dp watch-page inset introduced in 1.17.16, existing accessibility support, playback/download features, and signing/build configuration.
- Remove obsolete 1.17.14 and 1.17.15 source archives from the current root; their history remains in Git. Keep developer tools, documentation and modules because they are not established as unused runtime overhead.
- Bump internal version to 1.17.17 / 11717; add the release changelog and two Robolectric chat-history regression tests.

## Validation performed

- Confirmed the baseline ZIP's SHA-256 matches the supplied report.
- Reviewed the changed Java source diff against 1.17.16.
- Parsed all 258 XML files under the mobile source set successfully.
- ZIP CRC/integrity check passed for all 1,402 files.
- Verified internal root `zTube/`, version metadata, workflow-required build files, and executable permission on `gradlew`.
- Verified that source packaging excludes submodule checkouts, build folders, source ZIPs and signing-key file types.
- Confirmed ChatItem is an interface in the workflow's pinned MediaServiceCore source, as required by the test fixture.

## Not verified

This environment has no Java installation or Android SDK configured. No Android build, Robolectric execution, APK signing comparison, runtime profiling or device test was completed locally. The existing workflow builds the release but does not run the added unit tests; run `./gradlew :smarttubetv:testStmobileDebugUnitTest` in a configured Android environment to execute them. Neither speed improvements nor smoothness on the target Redmi Note 13 Pro 5G have been measured. This is a scoped maintenance release, not completion of a whole-app optimization or security audit.

The unchanged GitHub Actions workflow selects the highest internal source version and requires the existing signing secrets. A successful source upload is not a successful APK release; check the action result and install-test its artifact.

## Artifact

- File: `zTube-v1.17.17-Source.zip`
- Size: 12,249,376 bytes
- Files: 1,402
- SHA-256: `295a4d24c95e4a1ae19bf92a405e05255904ca42233f387295550b6ca0b37dae`
