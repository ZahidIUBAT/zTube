# 1.17.93 — Music provenance, transition ownership and manual updater (published)

## Published identity

- Stable/latest: https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.93
- ARM64 APK: https://github.com/ZahidIUBAT/zTube/releases/download/v1.17.93/zTube-1.17.93-arm64-v8a.apk
- Version 1.17.93 / 11793; source `240a133a8382ae8c6e93401b23cc7b91bd488e41`.
- Final CI: https://github.com/ZahidIUBAT/zTube/actions/runs/53168441426 — SUCCESS; 1709 mobile/shared tests, zero failures/errors, one skipped. Compilation, signing/baseline certificate check, APK inventory and runtime audit passed.
- APK asset 984816720, 48,646,251 bytes. SHA-256 `ca3f20871db40f5cc9ee3d2ce6a0f4c519be53d1ba282336c72d2b46a0103d6b` matches GitHub asset digest and final build identity. Checksum asset 984816719.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` matches configured signing key and baseline pin.
- Source archive 5,963,925 bytes, SHA-256 `62ecf4236d5e28f8c54bf1c0e94a194b919fd10995e36d52bf80274dc79c31a7`. Fourteen changed and one added file relative to published 1.17.92. No RELEASE_HOLD remains. The 1.17.92 archive was not modified.

## Source-identified corrections

See `INVESTIGATION-1.17.93.md` for the source traces and aggregate diagnostic analysis.

1. **Queue rendering changed playback mode.** A generic list wrapper and then PLAYBACK_QUEUE group were treated as VIDEO origins, replacing the saved per-item Music origin when weak browse groups disappeared. These presentation containers are now origin-neutral. Explicit Home/Search contexts still override Music, and mixed queues remain mixed.
2. **Provider autoplay lost Music context.** Both regular next fallback and delayed metadata-sync continuation created bare Video models from MediaItem. Those provider-only continuations now carry the current Music origin. Explicit taps and queued items are not globally reclassified.
3. **Transition callbacks outlived ownership.** Opening/frame-fold/handoff callbacks now require their own transition generation and resumed Activity. Pause/reset invalidate queued work, cancel animators without executing completion actions, and restore geometry on resume even without an intervening onStop. Completed handoffs keep the outgoing endpoint until the host covers it.
4. **Mini host kept moving underneath expansion.** Pausing cancels the detail-host entry/control animation and invalidates its posted entry. Resync clears Y as well as X/scale, and expansion bounds include the actual entry scale.
5. **Back during opening finished playback.** It now reverses from the current geometry toward mini mode, or invalidates an unpresented opening before minimizing. Interrupted predictive-back state is restored on reset. Completed handoffs are not started a second time.
6. **Modern mini expands used a different task route.** Active owners are reordered in-task on all versions, not only below API 30. The current phone build opts into foreground-task player launches rather than the inherited system-PiP exception. Legacy non-opt-in clients keep the old policy.
7. **Personal builds hid the manual updater.** A dedicated MANUAL_RELEASE_CHECK flag separates the zTube manual entry from the disabled inherited automatic updater. F-Droid still disables self-update entry points.

## Updater behavior

Install this APK directly once if 1.17.92 has no updater row. After installation, use **Settings → Support tools → Check zTube updates** near the bottom. The dialog compares against zTube's stable GitHub release and opens the official ARM64 APK in the browser when newer. This is not an embedded APK downloader or silent installer; Android confirmation is required. No inherited upstream automatic updater was enabled.

## Validation history

- Local: 65 Python archive/ownership guards, runtime audit 235 Java / 268 XML, archive CRC/all XML parsing and whitespace checks pass.
- First held build `bee77c7`, run 53165842694: success, 1700 tests / no failures/errors / one skip.
- Intermediate held runs 53167033229 and 53167168117 were cancelled before publication to include later review findings. The attempted force-cancel of the latter returned HTTP409 because it had already completed cancellation; it was not published.
- Final held build `4256ac6`, run 53167351680: success, 1709 tests / no failures/errors / one skip. Stable latest remained 1.17.92 while held.
- Final publication-only build `240a133`, run 53168441426: success with the same 1709-test result; stable/latest confirmed as 1.17.93 targeting that exact source.
- Added 18 native test executions over 1.17.92, including the actual SuggestionsController next/queue-renderer paths, weak-group queue wrapping, mixed origins, Music provider continuation, owner reorder across APIs 28/30/35, explicitly drained stale opening/entry callbacks, 100 cancelled openings, interrupted animator completion suppression, predictive-back restoration and Back before/during opening.

## Limits and device acceptance

The user tested audio first, then video, separately. The 1.17.92 report still showed substantial memory churn (PSS maximum 810582 KiB, final 451057 KiB). Allocation/collection counters do not identify a retained leak, and app-window timing does not prove or disprove pixel flicker. No profiler, device compositor trace or new phone run was available here.

These changes correct reproduced source paths and add automated regression coverage. They do not establish complete phone flicker elimination, lower peak RAM/CPU, or exact Metrolist parity. Existing synthetic render generation passed in CI; no new fresh phone/visual-inspection claim is made. No forced GC, global cache clearing, shared-texture replacement, playback-owner replacement, media quality reduction, buffer-policy changes, or background-playback shutdown was introduced. Existing Music feed/navigation remains unchanged. Private attachments are not committed or uploaded.

Next device verification: repeated rapid mini expand/minimize and Back during opening in Music, provider next-track continuation, then a separate video cycle; confirm the updater row at the bottom of Settings. A short screen recording is useful for visible layering, with optional local TXT diagnostics for allocation/lifecycle context. PR1 remains open/unmerged.
