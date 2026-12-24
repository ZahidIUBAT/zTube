# zTube 1.17.57 — per-video imported-caption settings

[Signed ARM64 APK](https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.57/zTube-1.17.57-arm64-v8a.apk) · [Release](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.57)

## New

Gear → **Imported caption display** now offers **This video** and **Global defaults**.

- Save enabled/off, text size and timing adjustment for an individual video.
- Videos without an override keep inheriting global defaults.
- Changing any setting under This video saves a snapshot of all three current values. Later global changes do not alter that video's override.
- **Reset this video to global defaults** removes its override after confirmation, immediately restoring inheritance. Media, imported captions, notes and global settings are kept.
- The per-video dialog identifies the captured video ID and whether it has a saved override or inherits defaults. Queue advancement does not redirect edits to a different video's record.
- Existing default-off global behavior, plain-text rendering, native-caption fallback and ±30-second offset bounds remain. Timing adjustments still do not rewrite transcript/export timestamps.

Overrides persist separately in private preferences, up to **200 videos**. New overrides beyond the bound are refused; existing records can still be edited/reset, and no user settings are silently evicted. There is no all-overrides browser or bulk export in this batch: reopen the relevant video to reset its record. Removing an imported sidecar does not erase its display override; a later import for the same ID can reuse it. The sidecar cache remains independently evictable (30 documents / 8 MiB).

No network provider, account sync, media rewrite or new playback session was added. Recovered local media keeps its existing ID semantics; preferences are not automatically remapped when a recovered URI/ID changes. OS app-data backup policies may apply. New strings use English fallback; independent implementation with no Flow source files copied.

## Phone checklist

1. Set a global delay of zero. Open video A → This video, set +0.5 seconds and Large. Verify A displays delayed/larger imported text while video B still uses global settings.
2. Change global delay/size: B should follow; A should keep its saved snapshot. Turn A's imported display off without disabling B's inherited display.
3. Reset A after confirmation. It should inherit the latest global values; media, caption data, notes and global values must remain unchanged.
4. Cancel a reset and confirm nothing changes. Restart the app and verify saved override persistence.
5. Open A's settings, advance the queue, then edit: the displayed captured ID must still identify A, and the new video's override must not be modified.
6. Remove/reimport A's sidecar: native caption fallback should work without a sidecar, then A's settings should apply to the new import. Export timestamps must remain unchanged.
7. Recheck native-caption switching, PiP, seeks, layout/accessibility, Shazam, notes backup, sleep countdown and downloads. No physical-device testing was performed here.

## Validation

- [Build 49260523205](https://github.com/ZahidIUBAT/zTube/actions/runs/49260523205): signed compilation, certificate pin, APK inventory, runtime audit, comprehensive regression suite and public Release upload passed.
- **1,468 tests total: 1,467 passed, 1 skipped, zero failures/errors.** Twelve new tests cover defaults, inheritance, isolated overrides, snapshot persistence after global changes, reset, bounds, invalid IDs, record capacity/editing, freeing slots, corruption fallback and all-field persistence.
- [Live Shazam fixture 49260523234](https://github.com/ZahidIUBAT/zTube/actions/runs/49260523234): passed; Java/NumPy 1349/1349 and Java/Rust matched *I Will Survive — Gloria Gaynor*, track 482734446. Not a phone microphone test.
- APK: **48,519,213 bytes**, SHA-256 `fa7575dfdf36799bcf2c38e6a6ba1e0aaf87ff6fcc960dc2d1d718f088d61303`; public asset digest matches build identity.
- Signer `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured key and baseline pin match.
- Archive integrity/version/workflow equality and mobile XML parsing passed (1,453 entries).

Source commit: `e3149916fbc4b68909a9c43d755475755ac25168`. Archive **5,832,670 bytes**, SHA-256 `d27b0af351025aa08f8e1537e9b9bec2d6e6b2e92ed7bf99183a46a820df1a24`. Runtime-surface audit: **205 mobile Java / 261 mobile XML**. Local release-verification tooling: **9 tests passed**.

Automated preference/component tests are not proof of actual device synchronization, native caption interoperability, PiP, video transitions, process lifecycle or accessibility/layout.
