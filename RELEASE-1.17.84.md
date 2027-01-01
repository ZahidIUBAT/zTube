# v1.17.84 — Music queue and management ownership (HELD)

Based on immutable held83. Published v75 unchanged; PR remains open.

## Implemented
- Music queue uses a recycled native ListView instead of constructing every queue row/control eagerly. The existing Playlist remains the only queue owner; no new polling loop, provider or playback engine.
- Actions bind original item identity, absolute position and snapshot revision. Old controls cannot act on a refreshed snapshot's different item. Existing host snapshot validation and guarded replaceUpcoming remain in force.
- Refresh preserves the visible original item/top offset when possible; current/history protection, current-row selection styling, boundary actions and empty/unavailable messages remain. Recycled row state is fully rebound. Narrow large-text action groups stack rather than squeezing labels.
- Queue release/detachment invalidates callbacks, clears its adapter/snapshot and blocks further host access. The Activity dismiss listener releases it.
- Shared Music-management guard requires resumed Music presentation, the exact current showing sheet, a non-stopped/live Activity. Queue/repeat/download action callbacks use it; switching presentation or destroying Activity invalidates/dismisses the current management sheet.
- Download registry listener registers only for the current sheet's actual onShow and is removed on dismissal. A delayed onShow after dismissal cannot re-register it. Delete confirmation retains original item/state checks plus resumed/live Activity guards.

## Verification status
Pending Android/native and visual validation. Local 39 Python guards and runtime audit (224 mobile Java/267 XML) pass. Native tests expanded for stale/recycled controls, same-ID replacement identity, owner rejection, release/inactive host, bounded visible rows on a synthetic 1000-item queue (not a supported engine capacity or RAM measurement), scroll anchors, large text and exact Activity sheet predicate. Repeat/download large-text captures exercise existing scroll wrappers, not new action owners.

## Boundaries
No feed/navigation, normal-video captions, expanded player layout, mini geometry, transition, provider or queue capacity change. No upstream implementation/assets imported. Publication held. No full Metrolist parity, measured resource savings or real-device task/codec/Bluetooth/gesture/accessibility validation claim. Existing exclusions and V3 downgrade limits remain.
