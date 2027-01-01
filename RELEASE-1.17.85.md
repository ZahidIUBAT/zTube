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

Local Python checks: 44 passed. Runtime-surface audit: 224 Java / 267 XML. Final Android build [53092877453](https://github.com/ZahidIUBAT/zTube/actions/runs/53092877453) passed: **1611 tests, zero failures/errors, one skipped** (+9 from held84). Signing identity matches the existing baseline; APK inventory and runtime audit passed. Foundation/recognition checks also passed. Source commit `fc2bbb398ea47cd06d5cbfa464fca9a0587fc18d`; earlier build 53092223356 is superseded.

Final visual transport 53093504721 reconstructed 32 exact-build images, verified for complete parts and SHA-256. Five freshly inspected/retained in `design/evidence-1.17.85/`: empty lyrics, lookup error, options content, lyrics within player and download management. The other 27 were not freshly inspected. These show state/layout and flat controls, **not phone behaviour or motion**. Empty/error fixtures are isolated lyrics content; options fixture does not establish window/inset/IME integration.

## Test build
[Signed ARM64 APK artifact](https://github.com/ZahidIUBAT/zTube/actions/runs/53092877453/artifacts/18381709924) — download the artifact ZIP and extract the APK.

- APK SHA-256: `cdc3561e89a458ea5ea01d4c7ccc41469c3b2715b63f4742e74a19dcd2e3b1e3`
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`
- Source ZIP: 5,908,803 bytes; SHA-256 `2bfefdc8be8e9a8def0cc1d0439ad0c43808ca0fbc64f63bfba624738339459c`; 13 changed entries from held84, no added/removed paths; ZIP CRC/XML/diff checks passed.

## Still unfinished
The user's rejection remains the acceptance bar. This correction addresses specific screenshot failures; it does not complete the promised coherent player redesign. Shared-artwork/shape opening and collapse, drag/velocity feel, queue interaction parity, timer presentation, transport feedback and real-phone playback/download/provider/lifecycle validation remain open. No publication or PR merge; published v1.17.75 is unchanged.
