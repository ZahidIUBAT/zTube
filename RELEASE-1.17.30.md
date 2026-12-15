# zTube 1.17.30 — continuous navbar scrubbing

## Behavior

Only gestures that start **on the bottom navbar** are handled. Drag left to move through tabs visually to the left; drag right to move through tabs visually to the right. Tabs switch **during movement**, not only when you lift your finger. Keep dragging to cross multiple tabs, or reverse without lifting. RTL follows the actual visual tab order.

A step is approximately one tab width, with a minimum 48dp travel. Tabs stop at the ends; they do not wrap. Hidden/disabled tabs are skipped. Excess drag at a boundary does not trap reversal. Fast movement can reach a farther tab with at most one navigation callback per motion event, instead of opening every intermediate section in a loop.

Ordinary taps and long-press menus retain their existing dispatch path until a horizontal drag is claimed. Vertical intent locks out tab scrubbing, and multi-touch stops further changes for that gesture. Cancellation does not undo sections already selected during a live drag. Lifting does not reselect/refresh the last tab. This is **continuous tab scrubbing**, not an animated page-pager or whole-screen swipe area; feed and player gestures are unchanged.

## Verified release

- **Version:** 1.17.30 / 11730, signed non-debuggable ARM64-only release.
- [Download APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/48942193984/artifacts/16603680559); extract `zTube-1.17.30-arm64-v8a.apk`. The artifact also includes identity and packaging-inventory JSON.
- [Successful CI run](https://github.com/ZahidIUBAT/zTube/actions/runs/48942193984), source commit `27f1be96f69b3366bcc2bc2fc8a9a924d9aa3af2`.
- **1,203 passing tests**, 0 failures/errors, 1 existing opt-in offline benchmark skipped (1,204 total).
- [Test reports](https://github.com/ZahidIUBAT/zTube/actions/runs/48942193984/artifacts/16603425994).
- Runtime-surface removal audit passed: 164 mobile Java / 251 mobile XML files. Nine local release-verifier tests, Java syntax and workflow YAML checks passed. Synthetic inventory classification checks passed.
- APK SHA256: `10d6a323dd8599d2d11a2d6494cb1e19247843f9042a37542cb9bc45b7bdbf4d`.
- Signer SHA256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured and baseline-pinned key checks passed.
- Source ZIP SHA256: `15b53aa4408beb324c3024ba79cc7926018b8affd7da6aae1271d51de6fee0c2` (1,360 files; 5,468,322 bytes).

New gesture regressions exercise movement-time changes, same-direction selection, multi-tab fast motion, reversal, release without duplicate callback, cancellation after live selection, boundaries/overshoot, short/vertical gestures, multi-touch, disabled items and RTL.

Device gesture feel, frame smoothness and performance have not been physically measured here. Use the earlier performance checklist with the installed version recorded as 1.17.30. Add slow and fast navbar drags, reversal at both ends, ordinary taps, long presses, and gesture-navigation checks.

## Source / APK audit

See `SOURCE-APK-AUDIT-1.17.30.md`. No speculative removal of functional engines, translations or optimization profiles was made. The inventory is CI-only tooling; it adds no runtime diagnostics or profiling surface.
