# 1.17.94 — transition fixes and audit

## Result and scope

The held candidate implements fixes for the mid-motion trails, Music artwork dropouts, background flashes and endpoint overlap seen in the three privately supplied recordings. Code and automated regression validation are complete for this candidate. **Elimination of those visual failures on the reporting phone remains unverified.** Neither a passing software render nor a window-format assertion reproduces that phone's compositor.

- Tested app source: `f78942b2eaf7eb41663f0f40ff60de86193c48a0`.
- Successful build: https://github.com/ZahidIUBAT/zTube/actions/runs/53176913368
- Signed ARM64 APK artifact: https://github.com/ZahidIUBAT/zTube/actions/runs/53176913368/artifacts/18416841553
- Version/build: **1.17.94 / 11794**. The artifact is a ZIP containing the APK; GitHub may require sign-in to download workflow artifacts.
- Publication: `RELEASE_HOLD` remains. The latest public release is still 1.17.93; its source archive has not changed. PR1 remains open/unmerged.

## Findings and implemented corrections

| Failure path | Correction | Verification and limit |
|---|---|---|
| An opaque replacement decor background could contradict a translucent player theme, allowing vacated positions to be retained or hiding the host during motion. | Explicitly pin the player window format to TRANSLUCENT. Install backgrounds through one helper, with always-translucent colour drawables for Music and both video themes/orientations, including cold landscape launch. Keep the existing banded light-portrait drawable. Invalidate the whole player window when changing morph backdrop alpha, including vacated card positions. | Window/drawable contract tests on APIs 28, 30 and 35; native pixel composition coverage. Physical GPU/window-buffer behaviour still needs device verification. |
| Palette/background replacement during pending opening, motion or outgoing retirement could repaint a solid page over the host. | Derive replacement background and Music system-bar alpha from current transition, pending and retirement state, rather than installing full opacity first. Preserve the intentional opaque backdrop for cold/no-host minimization. | Mid-morph palette, pending, retired and no-host assertions. |
| Full Music panel could return after cancellation while its system bars remained transparent. | Reset the geometric fraction before clearing the transition/restoring its palette. Keep retirement independent so stopped outgoing windows stay transparent. | An existing regression test caught this during the first full audit run; it now passes unchanged. |
| Artwork request completion replaced the source drawable and caused the shared overlay to be removed after the original panel had already faded away. | Replace the borrowed drawable in the same moving overlay, retaining geometry and alpha ownership. Update the endpoint's borrowed art too. Continue refusing detached/invalid sources and guarding draw against stale Glide resources. No bitmap allocation or extra network request was added. | Native pixel test replaces artwork mid-path and checks the new image at the same position; existing invalid-source/alpha-restoration tests retained. |
| Theme, orientation, resize or lyrics rebuild could clear artwork resources and replace views still borrowed by an active transition. | Reset before Activity theme/configuration rebuilds. Add a panel pre-rebuild callback before Glide clear/view removal, including panel-only resize/lyrics rebuilds. | Actual panel-rebuild integration test, property restoration and layer cleanup tests. An interrupted resize settles to a restored panel rather than continuing against obsolete geometry. |
| Interrupted expansion could leave a frozen host mini under the reversing player. | Fold the pending host card before minimize/reversal. | Interrupted expansion, Back reversal and queued-open cancellation coverage. |
| Outgoing player and host endpoint could both be visible during task reorder. | Retire the outgoing container, await an outgoing frame gate, then reorder with transition-generation/resumed/active-owner checks. Preserve retirement through stop-time geometry reset. | Current/stale/paused handoff tests and stop/rebuild retirement coverage. Frame gating has a bounded fallback, not a guarantee of compositor presentation. |
| Estimated video endpoint could differ from the actual host's card position. | Resolve actual host/nav/safe-padding anchor, saved video dimensions and RTL placement. Too-small hosts fall back rather than resizing only one endpoint. | Host geometry, Music-to-video saved-size, RTL, safe-padding and narrow-host tests. |

## Thorough audit performed

### Rendering and hot path

- Reviewed Music, light/dark portrait video, landscape video, pending opening, cancellation, retired-window and palette-update paths.
- No raw decor `setBackgroundColor`/`setBackground` calls remain in the playback Activity; background installation is centralized.
- Explicit format updates occur at creation/background installation, **not on every animation tick**, avoiding repeated window-attribute dispatch in the hot path.
- Full-window invalidation is triggered by state/morph updates; no permanent frame loop, forced GC, software-rendering switch or bitmap copy was introduced.
- Shared artwork remains above the elevated mini preview and retains its existing uniform centre-crop path.

### Ownership and lifecycle

- Reviewed Back/predictive-Back reversal, posted opening work, host frame gates, pause/resume, stop cleanup, rebuild and presentation switching.
- Existing generation and resumed/active-owner fences remain in place.
- Repeated palette/reversal stress exercises 25 cycles, checking bounded layer count and complete reset cleanup.
- One persistent playback session/surface remains; no new engine, decoder or media-session owner was introduced. This is a source/contract check, not a runtime memory-leak proof.

### Regression and packaging

- **1,735 Android/shared tests: zero failures, zero errors, one skipped.** This is a mixture of model, lifecycle, Robolectric and native-render tests—not 1,735 physical-device tests.
- **70 Python support checks passed.** Three new guards cover centralized rendering, rebuild ordering and artwork replacement.
- Successful signed ARM64 build; signing identity and APK content inventory passed.
- Runtime-surface audit passed: 236 mobile Java files and 268 mobile XML files.
- Canonical music-core/source-archive copy verification passed.
- Source ZIP CRC, unique paths, retained baseline entries, edited-source/archive parity and XML parsing passed.
- Published 1.17.93 source SHA-256 remains `62ecf4236d5e28f8c54bf1c0e94a194b919fd10995e36d52bf80274dc79c31a7`.
- Private recordings and extracted review frames are not in Git or the app/source archive. Existing public debug codec fixtures were retained unchanged.
- Feed/navigation source, manifest, provider routing, media quality, decoder/session architecture, global cache policy and buffering policy were not changed by this rendering follow-up.

The first full run found the real system-bar reset ordering bug and a test that incorrectly expected a retained-host fade in the no-host case. A later run exposed ColorDrawable's one-unit integer alpha quantization; the new palette test now allows that documented one-unit difference, while still checking the intended opacity. No failed assertion was bypassed and no existing regression test was removed. The final complete run passed.

## Artifact identity

- Candidate source ZIP SHA-256: `4415569583c4af8cfbb3ccc0df2e3c198db89e2fe496165185fc24678e56142d`.
- Signed APK SHA-256: `f853b02ee2d2bd37fd046da24dbed27f0e737e8bd9e56256c41fac2041fe1073`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` (configured key and baseline pin match).

## Remaining acceptance checks

Install the artifact from the successful run above and verify **1.17.94 / 11794**. Earlier held 1.17.94 artifacts share the version number, so version alone does not identify this final candidate; use this run/artifact or the APK hash.

1. Reproduce the recorded slow drags and rapid reversals for video and Music separately; inspect the entire path, not only the final mini-player.
2. Check paused video, actively playing video and Music while artwork completes loading.
3. Check light/dark themes, portrait/landscape and a theme/orientation change during motion.
4. Check background/return and Home/Search/channel destinations; verify uninterrupted audio and a single visible endpoint.
5. Watch specifically for old-position trails, a missing artwork interval, a black host background and incorrect status/navigation-bar colours.

A bounded handoff fallback remains for OEMs that suppress paused-window draws. It can still produce a brief blank interval; it is not proof the host buffer reached the compositor. No claim is made of universal flicker elimination, lower RAM/CPU, full Metrolist parity, real-network coverage or accessibility acceptance. Fresh device footage is the remaining visual acceptance evidence.
