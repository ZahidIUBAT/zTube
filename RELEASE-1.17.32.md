# zTube 1.17.32 — You page repair and rounded-square styling

## You page fix

The previous translucent-chrome change mistakenly removed the **page background** from You along with the toolbar backgrounds. The underlying feed stayed drawn, so account/settings rows appeared on top of unrelated thumbnails.

You is now a fully opaque, theme-colored page again. Its feed container becomes INVISIBLE (not GONE) while You is visible, preserving feed layout/scroll state. Returning to a feed restores that container. Navbar/topbar fades remain decorative overlays; translucency does not apply to the You page body. Late feed responses cannot make their parent visible through the page.

## Personal shortcuts

- **Playlists → Watch history** are the first two personal shortcuts, always in that order and directly adjacent (an available update notice may still appear above both).
- These shortcuts are independent of the bottom-nav tab selection. Primary rows are excluded from the later generated groups, so History is not duplicated within You.
- History/Playlists continue through the existing presenter and sign-in/error/loading paths. A narrowly scoped presenter fallback resolves their original mapped sections even if they are unpinned from the sidebar, without changing saved pin preferences or auth/type policy.
- Watch history uses the existing localized label and a history icon. Section titles remain available even when a shortcut is absent from the navbar/sidebar.

## Visual changes

- Floating navbar surface alpha reduced from 218/255 (~85%) to 190/255 (~75%). The existing soft edge fade remains beneath it, so effective opacity over content is higher than the pill alpha alone.
- Floating navbar corners reduced from 28dp to 18dp: more rounded-square, less capsule. Selected-tab indicator corners are 12dp.
- Coordinated **squircle-inspired rounded-square** styling: main thumbnail corners 16dp, default Material component corner sizes 12/16/20dp, primary/action buttons 14dp, mini-player cards 16dp, sheets' upper corners 20dp, and player hint chips 12dp instead of full capsules.
- These are native rounded-rectangle treatments, not a new mathematical superellipse renderer. Circular avatars, radio controls, media seek handles, icon artwork and standard Android controls intentionally retain their functional shapes. No clipping/blur engine, dependency or per-frame rendering work added.
- Continuous same-direction navbar scrubbing, touch targets and translations are preserved.

## Verification

**Passed:** signed ARM64 release build, package/version/non-debuggable validation, configured and pinned signing-key checks, packaging inventory, removal audit, and comprehensive mobile/shared regressions.

- **1.17.32 / 11732**.
- [Download verified APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/48947175205/artifacts/16604759137); extract `zTube-1.17.32-arm64-v8a.apk`.
- [Successful CI run, attempt 2](https://github.com/ZahidIUBAT/zTube/actions/runs/48947175205), source commit `1fef74228a35bc922a5b5c7fd7dab0f72cc5817c`.
- **1,208 tests passed**, zero failures/errors, one existing opt-in offline benchmark skipped (1,209 total).
- [Successful regression reports](https://github.com/ZahidIUBAT/zTube/actions/runs/48947175205/artifacts/16605902814).
- APK SHA256: `f7e206ef325121f1db42e69bbb6941e43f2d6d9be9a4141d91571572711646d5`.
- Signer SHA256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`.
- Source ZIP SHA256: `678ddaf1fa5894c572cde8f2e855b3117d8adf58c899bdd51524d03386c388b7` (1,365 files; 5,474,203 bytes).

The first test attempt failed to download a Robolectric Android artifact; the retry passed without changing source or disabling tests. Use the successful retry's artifact linked above, not the earlier same-named build.

Local checks passed: 613 Java / 381 XML files parsed, runtime-surface audit (166 mobile Java / 251 mobile XML), source ZIP CRC/version/parity and 9 release-verifier tests.

Added regressions verify opaque You page/background and feed visibility restoration, stable Playlists/History ordering and duplicate-filter identification, and mapped personal-shortcut resolution preserving auth/type/disabled-sidebar state.

Physical-device appearance and gesture feel have not been visually confirmed here. Please check You from each feed tab, return/back, History while signed in/out, light/dark modes, navbar transparency over bright/dark thumbnails, buttons/sheets, and navbar dragging.
