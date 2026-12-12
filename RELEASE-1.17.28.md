# zTube 1.17.28 — performance-test readiness

## Status

**Ready for device performance testing.** Signed release build and expanded regressions passed.

- [Download the signed ARM64 APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/48934609470/artifacts/16598929172) and extract `zTube-1.17.28-arm64-v8a.apk`.
- [Successful CI run](https://github.com/ZahidIUBAT/zTube/actions/runs/48934609470), source commit `93db3269a8f1c40cf1b0a7149d7d6d88d17c15c9`.
- Version **1.17.28 / 11728**; package `com.zahid.ztube`; non-debuggable ARM64-only release validation passed.
- APK SHA256: `dff276e466a5191cfc5cdb651f78bb651902f0c76758a3f205a016d555623608`.
- Signer SHA256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured signing key and pinned baseline both match. This is not an independent comparison against the APK currently installed on your phone.
- Source ZIP SHA256: `99b2cf5287717a3ea983887a8e85da5e713f17e31d8f2e16470c887abef393db` (1,357 files; 5,463,700 bytes).

Use the artifact from this successful run, not an earlier 1.17.28 candidate run.

This is a consolidated readiness release after 1.17.27, not a claim of measured performance improvement. Device measurements will be performed by the owner after handoff. Source remains in the repository-root `zTube-v1.17.28-Source.zip` (version code `11728`). Custom runtime diagnostics/accessibility additions removed in 1.17.27 remain removed.

## Batched fixes

1. **Deep-feed updates:** replace nested identity scans during metadata/progress sync with transient hash indexes. Search/channel/playlist continuation deduplication also uses a shared, linear-pass implementation. Preserve row order, hash-collision correctness, existing duplicate-row behavior, and first-slot/last-update sync semantics. Indexes are rebuilt for every operation because Video identities can change during metadata sync.
2. **Download-page lifecycle:** unsubscribe Browse from registry progress while it is paused; reconcile on return. Do not trigger an extra initial reload just to attach the listener. Transfers/notifications continue independently.
3. **Transition bitmap ownership:** abandoned thumbnail snapshots now expire and recycle without needing another navigation event. Consuming a snapshot transfers ownership to the player and cancels expiry; an old timeout cannot recycle a newer snapshot.
4. **Account-avatar correctness:** clear previous Glide requests before showing the signed-out/no-avatar glyph, preventing a late account image from repainting it.
5. **Live-chat rendering:** stop observing/draining hidden sheet rows; reseed from the bounded host snapshot and reattach on return. This does not redefine chat-stream ownership or intentionally dismiss the panel.
6. **Sign-in completion:** a named, cancellable success timer is removed on pause/destruction; returning to a successful screen can rearm it. A stale background timer cannot finish another screen flow.
7. **Channel-link titles:** infer a channel name only from a strict majority of known authors, not a repeated guest cluster or tie. Ignore unknown/blank author names.
8. **Browser handoff:** unwrap only the official HTTPS QR endpoint and only web-URL payloads; a substring lookalike host no longer substitutes a target URL.

## Sector review

The table records source/lifecycle/contract review and automated coverage, **not a claim that every page was manually opened on a phone**. No Android device/emulator was available locally.

| Sector | Review / release decision | Device follow-up |
|---|---|---|
| Startup, Home, Subscriptions, History, Music, You/navigation | Startup/deferred gates, feed snapshots/account invalidation, pagination, targeted rebinds, avatar request ownership, nav/return state. Keep existing cache limits and restore policy. | Cold/warm launch; tab switches; deep scroll; return after playback. |
| Search and suggestions | Debounced suggestion cancellation, request generation, keyboard submission, filtering/top-up, grid dedup/sync. Linearize repeated collection work; preserve query/ranking behavior. | Type rapidly; submit via IME; open/back; empty/offline/retry. |
| Channels, uploads and playlists | Tab state, load-more failure/retry, queue entry points, dedup/sync, bare-link title inference. | Multiple tabs, playlist play/shuffle, back-stack and pagination. |
| Playback / quality / speed / captions / chapters / queue | First-frame scheduling, async-source generation, track/quality choices, seek/resume, renderer/background policy, artwork ownership, handoff bitmap expiry. Leave codec/buffer/ABR defaults unchanged for a controlled test. | Same videos and quality; repeated open/back; seek/chapters; captions; queue transitions. |
| Comments and replies | Request generations, continuation-cycle/retry guards, bounded top-up, drafts/account ownership, view release. No speculative comment-behavior rewrite. | Open/close, sort, replies, timestamps, optional posting/deletion. |
| Live chat | Bounded history and frame batching, observer teardown, background/resume behavior. Add visibility-scoped observation. | Live stream: scroll up, background/return, latest button, close/reopen. |
| Settings / search / theme / dialogs | Worker cancellation, keyboard callbacks, list/view detachment, highlight cancellation, supported mobile option routing. No new rendering framework or expanded UI feature set. | Search/open result/back; light/dark; rotate; return to player. |
| Accounts / sign-in / pairing | Presenter ownership, browser return, keepalive teardown, successful-sign-in timer, avatar image replacement. Preserve account storage/signing identity. | Switch accounts/signed-out; optional sign-in/pairing round trip. |
| Downloads / storage / notifications | Queue/service handoff, cancellation and timeout paths, persistence coalescing, card progress/lifecycle. Limit changes to hidden UI observation; do not rewrite transfer/storage formats. | Start/pause/cancel/retry; background transfer; play/share completed file. |
| Links / About / external browser / updates | Host routing, URL handoff, update-install state and pending callbacks. Harden QR unwrapping; retain existing updater/installer behavior. | Share supported links; open About links; notification destination; installer if an update is available. |
| Background audio / mini-player / PiP | Surface transfer, host pause/stop, foreground service/notification artwork, renderer suppression and restore paths. No new profiling hooks. | Mini-player among pages; Home/PiP; screen off; restore and PiP dismissal. |

Existing compatibility callbacks without a mobile surface (TV-only transforms/background-art hooks) were not turned into experimental rendering features before benchmarking. Mobile zoom's offered fit/fill/stretch modes use the implemented resize path; the old percentage-only controls are already omitted.

## Verification

**Final CI result: 1,199 tests, 0 failures, 0 errors, 1 skipped (1,198 passed).** The skip is the existing opt-in, fixture-dependent offline source-build benchmark; no runtime hook was restored and no failing regression was disabled. [Test reports](https://github.com/ZahidIUBAT/zTube/actions/runs/48934609470/artifacts/16599099344). Release identity Check `150506604435`; combined regression Check `150507585520`.

CI was widened from the previous focused suite to **all mobile unit-test classes and the complete shared-module unit-test suite**. Old tests that expected retired shell properties to alter codec/preload/buffer/resume policy were changed to verify those properties no longer override production behavior; the removed knobs were not restored.

Added regressions cover deep-feed sync work/duplicates/hash collisions, shared list mutations, transition expiry/ownership, chat visibility lifecycle, sign-in timers, QR wrapper validation, and majority-title inference.

Local checks: all candidate Java/XML syntax parsed, runtime-surface removal guard passed (163 mobile Java / 251 mobile XML files), source ZIP CRC/version/wrapper mode/parity checked, and 9 release-verifier tests passed. CI also passed its mandatory runtime-surface audit.

Verification caught and corrected three test-fixture/expectation problems before this successful run: an attempted subclass of the final Video model, a framework pause dispatched on an uncreated test Activity, and a stale assertion expecting a removed diagnostic log. The timer test isolates cancellation/rearming; chat lifecycle is exercised with a created FragmentActivity. These automated checks are not a substitute for the real-device lifecycle pass. No physical-device performance/security/vulnerability certification is implied.

## Performance-test handoff

Use `PERFORMANCE-TEST-1.17.28.md` for a repeatable device pass. Record the actual installed baseline version rather than assuming 1.17.27 is installed. Keep 1.17.28 fixed during the test; do not compare debug/benchmark variants or change quality/theme/refresh-rate/network conditions between matched runs.
