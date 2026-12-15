# zTube 1.17.38 (11738) — full-page themed Search

Search now paints an opaque theme background across the full Browse window, including behind the translucent floating navbar and system-navigation area. Light/dark colors come from the active theme. The feed can no longer show through the gap beneath the Search box or behind the navbar while Search is open.

Only Search's children receive status/navbar safe padding: its text field remains above the navbar. Navbar opacity, continuous swipe behavior, recording and result navigation are unchanged.

## Verification
- Source commit: `ef409bab003f86d647fb85dc13903482af932d25`.
- Source ZIP: 1,370 entries; 5,484,392 bytes; SHA-256 `3596bf706fef153070b73fc886f6341328793e391a4ef812ee557020a8232d5a`.
- Runtime-surface audit passed (168 Java / 252 XML files).
- Added regression coverage for parent-to-parent Search bounds, opaque theme color, safe content padding and nonaccumulating insets.
- CI passed: https://github.com/ZahidIUBAT/zTube/actions/runs/48966795162
- Tests: **1,224 passed**, 1,225 total, zero failures/errors; one existing optional benchmark skip.
- Signing: configured key and baseline pin matched; signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`.
- APK: https://github.com/ZahidIUBAT/zTube/actions/runs/48966795162/artifacts/16613334858 ; extract `zTube-1.17.38-arm64-v8a.apk`.
- APK SHA-256: `00bca913607c588f2271db14a0c26cacf2c89fbe6e3af7921fe12592aaaead5e`.
- Tests artifact: `16613409548`; build log: `16613444380`.

No physical-device screenshot verification was performed. Experimental Google recognition limits from 1.17.37 still apply; this release changes Search surface layout only.
