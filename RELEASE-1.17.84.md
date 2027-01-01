# v1.17.84 — Music queue and management ownership (HELD)

Based on immutable held83. Published v75 unchanged; PR remains open.

## Implemented
- Music queue uses a recycled native ListView instead of constructing every queue row/control eagerly. The existing Playlist remains the only queue owner; no new polling loop, provider or playback engine.
- Actions bind original item identity, absolute position and snapshot revision. Old controls cannot act on a refreshed snapshot's different item. Existing host snapshot validation and guarded replaceUpcoming remain in force.
- Refresh preserves the visible original item/top offset when possible; current/history protection, current-row selection styling, boundary actions and empty/unavailable messages remain. Recycled row state is fully rebound. Narrow large-text action groups stack rather than squeezing labels.
- Queue release/detachment invalidates callbacks, clears its adapter/snapshot and blocks further host access. The Activity dismiss listener releases it.
- Shared Music-management guard requires resumed Music presentation, the exact current showing sheet, a non-stopped/live Activity. Queue/repeat/download action callbacks use it; switching presentation or destroying Activity invalidates/dismisses the current management sheet.
- Download callbacks also bind render generation and original download state; obsolete controls are rejected after a state/view change or dismissal. The registry listener registers only after a successful, current show, then immediately reconciles any missed state change; dismissal removes it. The shared landscape onShow listener is left intact. Delete confirmation retains original item/state checks plus resumed/live Activity guards.
- Music repeat/download scroll content has explicit wrap-content height so long labels/content can scroll naturally. No ordinary-video sheet changes.

## Verification
- Exact Android source: `282930d0998977c0ac15ec46b9001176f941ba14`.
- [Android build 53089707249](https://github.com/ZahidIUBAT/zTube/actions/runs/53089707249): **1,602 tests / 0 failures / 0 errors / 1 skipped**, including 21 added native tests relative to held83. Compilation, signing, APK inventory and runtime audit passed.
- Foundation `53089707142` and independent recognition smoke `53089707139` passed. Local **44 Python checks** pass, including four lossless-evidence transport tests. Runtime surface **224 mobile Java / 267 XML**; ZIP CRC/mobile resource XML parse and diff checks pass.
- Archive delta from immutable held83: eight entries changed (queue View, Music-specific Activity wiring, four existing native test files, version/hold metadata), no additions/deletions. Original Playlist implementation/capacity and shared sheet presenter are byte-pinned by a new guard. Feed/navigation, video caption routing, expanded-player implementation, mini geometry, transition and resources remain unchanged. No new third-party code/assets.

### Added native coverage (21 tests)
- Revisions reject retained remove/select controls after refresh/reorder; same-ID replacement objects fail identity checks; external queue changes and host mutation rejection preserve ownership.
- Inactive hosts and released/detached views cannot dispatch or read the host; adapters/snapshots clear on release.
- Recycled rows reset current styling, tags and movement boundaries; history is excluded and last-track state shows no upcoming items.
- A **synthetic** 1,000-item source attaches fewer than 20 visible rows in the tested viewport and selects the original final item. This does not change Playlist capacity or establish allocation, CPU, RAM or battery savings.
- Refresh preserves an original visible item after an earlier item disappears; autoplay past an anchor reveals the new current item on refresh rather than skipping ahead numerically.
- Actual native ListView dispatch preserves button taps and cancels selection when dragging the list.
- 2× queue rows stack actions and scroll to a fully visible Remove button; short-landscape viewport stays within its bounds. Repeat/download wrappers preserve large-text final-action reachability and exact existing action values.
- Actual Activity predicate/dismiss methods are exercised with synthetic dialog showing-state fixtures: exact owner, resumed/Music/stopped/showing guards, invalidation before dismiss and paused-open rejection. These are **not complete BottomSheet/task/Activity lifecycle or real presenter/codec tests**. Download listener/generation wiring additionally has source guards, not an end-to-end registry/file-operation test.

### Findings addressed while integrating/reviewing
1. Old queue buttons previously captured positions but read the replaced snapshot. They now bind a revision and original item as well as position.
2. The shared presenter owns/replaces onShow in landscape. Music download listener registration now occurs after the guarded show returns and immediately re-renders; the ordinary-video/shared presenter is unchanged. No extra polling loop was added.
3. Queue font fixtures originally scaled only newly constructed rows. Final fixtures recreate the complete view after setting font scale, so fixed heading/status receive the same scale.
4. Large-text scrolled tool fixtures now draw through a native parent, rather than directly drawing a scrolled root without its parent-applied scroll translation. They assert real scroll movement/reachability. This is evidence correction, not a claim of device behaviour.
5. The first render transport stopped at its single-check size limit on the larger repeat image. A tested helper now uses numbered, bounded lossless parts (48,000 encoded characters per part; maximum eight), sharing the exact PNG digest. Small-image format is preserved. Final reconstruction verified all parts and SHA-256 for each image; no downscaling or synthetic redraw was used to hide layout findings.

## Native visual evidence
[Transport 53090343285](https://github.com/ZahidIUBAT/zTube/actions/runs/53090343285) reconstructed and SHA-256 verified **29 synthetic fixtures from build 53089707249**. Ten final fixtures freshly inspected and retained with source/run/hash manifest in `design/evidence-1.17.84/`; the remaining nineteen were not freshly visually reviewed at this stage.

| Reviewed fixture | Size / scale | What it demonstrates |
| --- | --- | --- |
| Queue | 360×600, 1× | Native rows, current/upcoming styling, movement boundaries. |
| Queue, large text and scrolled actions | 320×600, 2× | Scaled fixed header/status, stacked actions, fully reachable Remove. Scrolling can intentionally clip earlier content. |
| Queue, short landscape | 640×260, 1× | List remains inside the constrained sheet; rows scroll. |
| Repeat, default and large text scrolled | 360×500 1× / 320×480 2× | Original mode labels/selection and scroll-reachable final advanced action. |
| Download, default and large text | 360×420 1× / 320×480 2× | Original completed-download actions and readable status. |
| Expanded portrait / synthetic mini host | 360×800, 1× | Existing player and mini endpoint visually retained. |

[Queue](design/evidence-1.17.84/music-player-queue.png) · [2× queue](design/evidence-1.17.84/music-player-queue-large-text.png) · [2× actions reached](design/evidence-1.17.84/music-player-queue-large-text-actions.png) · [2× repeat scrolled](design/evidence-1.17.84/music-player-repeat-large-text.png) · [2× download](design/evidence-1.17.84/music-player-download-large-text.png).

Synthetic SDK28 linear-font scaling, fake metadata/download state and fallback artwork are not modern nonlinear font, TalkBack, real-file/provider/network or device validation. Exact-height fixtures are not measurements of the actual dialog window/insets.

## Signed test artifact and identity
- [ARM64 test APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/53089707249/artifacts/18381727567) — Actions artifact only, **not a published release**.
- Source ZIP: 5,905,986 bytes; SHA-256 `f8a8d9fb26a42ffbf43e1eac3886799e11a591c61e17cf8d596ab802adabfb70`.
- APK: 48,605,623 bytes; SHA-256 `4a79d0fa605ac2ac347037c8ed22030829e8626ee47eae386b3830b29f7da707`.
- Signer SHA-256 `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442` matches the existing baseline.

## Boundaries
No feed/navigation, normal-video captions, expanded player layout, mini geometry, transition, provider or queue capacity change. No upstream implementation/assets imported. Publication held. No full Metrolist parity, measured resource savings or real-device task/codec/Bluetooth/gesture/accessibility validation claim. Existing exclusions and V3 downgrade limits remain.

Queue display still refreshes through the existing action/stale-interaction paths; this stage adds neither a proactive remote/autoplay observer nor a background poller. Anchor behaviour is tested when refresh is requested. Very small/extreme-font windows and broader locale/device matrices remain open. This completes this management-hardening batch, not the full Metrolist goal.
