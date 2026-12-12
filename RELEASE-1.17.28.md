# zTube 1.17.28 — performance-test readiness

## Status

Candidate under comprehensive CI verification. Not yet a final APK handoff.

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

Pending final build/test results. CI was widened from the previous focused suite to **all mobile unit-test classes and the complete shared-module unit-test suite**. Old tests that expected retired shell properties to alter codec/preload/buffer/resume policy were changed to verify those properties no longer override production behavior; the removed knobs were not restored.

Added regressions cover deep-feed sync work/duplicates/hash collisions, shared list mutations, transition expiry/ownership, chat visibility lifecycle, sign-in timers, QR wrapper validation, and majority-title inference.

Local checks: all candidate Java/XML syntax parsed, runtime-surface removal guard passed, source ZIP CRC/version/wrapper mode/parity checked, and 9 release-verifier tests passed. No physical-device performance/security/vulnerability certification is implied.

## Performance-test handoff

Use `PERFORMANCE-TEST-1.17.28.md` for a repeatable device pass. Record the actual installed baseline version rather than assuming 1.17.27 is installed. Keep 1.17.28 fixed during the test; do not compare debug/benchmark variants or change quality/theme/refresh-rate/network conditions between matched runs.
