# 1.17.85 — Music presentation correction (held)

This is an in-progress correction after the user's phone screenshots rejected the previous player as Metrolist parity. **Not a complete Metrolist import, not published, and not phone/motion validated.**

## Changes
- Music's fresh download action uses the existing audio-only queue path, not the ordinary-video resolution picker. Normal-video download routing is unchanged.
- Player lyrics show a centred loading/empty/error state, with direct search/import actions. Technical source and timing metadata move into the Music lyrics options sheet; plain lyrics retain an unsynced notice.
- Music lyrics options use their own compact scrollable sheet rather than opening the standalone management screen inside another sheet. Manual lookup fields remain editable and visible in a scrolling form.
- A narrowly identified `track | channel | season | artist` title offers manual-search suggestions only. Automatic matching still requires the original conservative metadata/duration/uniqueness rules. User selection remains mandatory for manual results.
- Remove native elevated-button state animation from Music controls, mini transport and queue/repeat/download/lyrics actions. Normal-video styling is not changed.

## Reference and limits
Reviewed Metrolist `585c28bf6beb9a6933e3f53ebd94a63e1ff69dd7`, `LyricsView.kt` loading/empty-state branch; independently implemented in Java Views, no copied Compose code/assets. This does not establish motion parity, artwork handoff parity, full queue interaction parity, timer parity or device integration correctness.

Local Python checks: 44 passed. Runtime-surface audit: 224 Java / 267 XML. Android compilation/regression validation pending CI; do not install based on local Python checks alone.
