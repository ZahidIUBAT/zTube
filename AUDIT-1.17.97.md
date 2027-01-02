# v1.17.97 — bulk queue editing and lyric image sharing

## Implementation scope

This round implements three previously missing Music capabilities without replacing playback/session owners:

1. **Bulk upcoming-queue selection/removal.** Enter with Select songs, or hold an upcoming song. Tap songs/checkboxes to select; Select all selects the upcoming range. Remove applies one compare-and-swap mutation through the original playlist host. Current playback and history are excluded. Cancel exits without changing the queue.
2. **Shuffle upcoming, with undo.** Randomizes only upcoming objects through the same host, preserving current/history and object identities. If randomization happens to return the same order, a rotation makes the explicit action observable. This is a one-shot queue-order operation, not a persistent shuffle playback mode or provider shuffle.
3. **Lyric image sharing.** Select lyrics, open lyrics options, then choose Share selection as image. Rendering is local text plus title/artist, with no artwork download or network service. Existing one-tap text sharing is preserved.

The prior v1.17.96 playback/artwork, word-timed lyrics, local editing and stale-action protections remain intact.

## Queue correctness and presentation

- Selection is bound to the exact queue snapshot and indices, not video-ID equality. Same-ID replacement objects, autoplay/current changes and intervening structural mutations invalidate selection rather than applying it to another queue.
- Metadata-only refresh retains selection for the same objects. Recycled checkbox binding removes listeners before assigning state.
- Native full-width checkboxes carry the song metadata during selection. The separate playback button is hidden then, avoiding duplicate labels and title starvation at large font sizes. Selection never starts another song.
- Drag reordering remains on the existing row edit handle outside selection mode; selected mode cannot reorder accidentally.
- Bulk removal and shuffle use the existing ten-second exact-snapshot undo. Owner changes, queue edits, expiry and release invalidate undo. Failed host mutations do not leave a local shadow queue or false undo offer.
- The list remains a recycled, constrained viewport. Action controls are measured before allocating list height; selection actions stack when width/font scale requires it. Current/history are never included in bulk edits.

## Image-sharing boundaries

- Excerpts remain limited to six physical lines and 2,000 UTF-16 characters. Image dimensions are capped at 720 × 2,560; text is sized to fit or rejected rather than allocating an unbounded bitmap. Metadata is bounded without splitting surrogate pairs.
- Files are uniquely named PNGs in the private `cache/lyrics_share/` subdirectory. Cleanup retains at most eight generated cards and removes old cards during later generation. Cache files may remain until cleanup/OS eviction after a chooser is opened; no permanent gallery entry is created.
- A distinct `LyricsShareProvider` subclass avoids colliding with the updater library's FileProvider. It is unexported and grants temporary URI access only to the narrow card directory.
- Sharing uses `content://`, image/png, ClipData and a read grant only. No write grant, source lyric cache, original import URI, account token or external provider request is shared.
- Rendering runs on the existing I/O worker. Delivery rechecks visible view, track, document, cache revision and selected excerpt. Stale results are deleted without launching another app. Missing handlers and encoding/provider failures are handled without handing out a partial file.

## Regression evidence and corrections

- Initial integration runs exposed a manifest identity collision with the updater's FileProvider and an Android `Intent.setClipData` void-setter chaining error. Both were fixed rather than overriding/removing the updater provider or weakening build checks.
- Successful signed run [53328886975](https://github.com/ZahidIUBAT/zTube/actions/runs/53328886975): 1,805 tests, zero failures/errors, one skipped.
- Expanded layout run [53330070136](https://github.com/ZahidIUBAT/zTube/actions/runs/53330070136): 1,808 tests, zero failures/errors, one skipped. This includes additional short-window/large-font and rejected/empty bulk-edit cases.
- Tests cover owner rejection, current/history preservation, exact-object undo, all/partial selection, same-ID replacement, autoplay invalidation, metadata refresh, cancellation, release/inactive ownership, checkbox recycling, shuffle, native PNG rendering, Unicode/RTL and maximum excerpt sizing, cache pruning, path confinement/readback, chooser read-only grants, changed-track delivery and concurrent import invalidation.
- 80 Python checks pass. Runtime-surface audit: 240 mobile Java / 269 XML files. Canonical Music core is unchanged and byte-identical. Prior public source archives retain their recorded hashes.
- [Visual transport run 53330974150](https://github.com/ZahidIUBAT/zTube/actions/runs/53330974150) reconstructed 54 SHA-256-verified native synthetic PNGs. Inspected actual lyric card, selected queue, cleared queue/undo, constrained landscape and large-text selection. The large-text inspection prompted replacing a space-consuming generic selection label with the full-width native song checkbox.

The full-width checkbox revision subsequently exposed native Choreographer liveness failures in runs `53331147815` and `53334260600`; neither is counted as a successful validation. Settling checkbox drawables alone was insufficient. The final correction makes text binding idempotent and skips metadata updates on the hidden playback control, avoiding repeated hidden-text relayout during ListView binding. The drawables also settle to their bound recycled state.

Post-fix signed run [53337525903](https://github.com/ZahidIUBAT/zTube/actions/runs/53337525903) passed **1,809 tests, zero failures/errors, one skipped**, on app source `414debb1c7ebb466b1ce110e790b2f2ef0baae61`. [Final visual review 53338650113](https://github.com/ZahidIUBAT/zTube/actions/runs/53338650113) reconstructed 54 SHA-256-verified native synthetic PNGs; the full-width normal/large-text selected rows were inspected again and song titles are readable. These remain synthetic evidence, not phone screenshots.

Release source removes only `zTube/RELEASE_HOLD` from that validated archive; no Java/XML/test code changed during release preparation. Final signed run [53338816917](https://github.com/ZahidIUBAT/zTube/actions/runs/53338816917) passed all 1,809 tests (zero failures/errors, one skipped), signing and APK checks, and published v1.17.97. Exact final source/APK hashes and asset IDs are recorded in [RELEASE-1.17.97.md](RELEASE-1.17.97.md).

## Limits — not full Metrolist parity

- No physical phone was connected. Synthetic renders and tests do not prove compositor trail elimination, full gesture feel, TalkBack quality, background/focus/headset behavior, timer expiry/fade, real download handling or process/offline-grant restoration.
- Translation/romanization services, broader lyric providers, sophisticated timing editing, continuously animated word fill, persistent shuffle semantics, full overflow-menu parity, rotating artwork, visualizer, EQ and system PiP remain unimplemented or outside this round.
- Explicit word timing continues to come from supplied enhanced LRC; the app does not invent timings or translations. Simultaneous supplied lyric lines remain supported by the existing parser.
- Queue clearing does not disable the existing recommendation continuation mode. The empty-queue message continues to explain that recommendations may still play according to playback mode.
- No claim of complete feature/pixel/physics parity, universal provider coverage or improved CPU/RAM usage follows from the green test count.
- PR1 stays open/unmerged. Published v1.17.96 remains immutable. See `RELEASE-1.17.97.md` for final publication status and identity.
