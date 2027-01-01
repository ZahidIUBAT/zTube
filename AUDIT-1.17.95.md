# v1.17.95 Music continuation audit

## Status and reproducible identity

Held candidate, not published and not merged. Stable v1.17.93 and the validated v1.17.94 archive are unchanged. This is a substantive continuation toward Metrolist-inspired behavior, **not a claim of complete parity or phone acceptance**.

- Tested app-source commit: `f827010e3a565fb848511a94c429934ea9215dfa`.
- Source: `zTube-v1.17.95-Source.zip`, version 1.17.95 / 11795.
- Source SHA-256: `41b0cb61a5848b9b31fa17ee01f23bb1c3672d0a8543271b74103cdefe0f30df`.
- [Successful signed Android build](https://github.com/ZahidIUBAT/zTube/actions/runs/53180745570): 1,779 mobile/shared tests, zero failures/errors, one skipped.
- Signed ARM64 APK artifact: `18417954413` (`zTube-1.17.95-arm64-v8a-apk`). APK SHA-256: `2c2f8184a75a7a59386bf591cc357a8dafe6a70ab8b282f017bfe6a72f66a307`.
- Signer SHA-256: `accb443d86203ed252fee854b70788b5425966267857d44ccc93b576a54ac442`; configured-key and baseline-pin checks passed.
- UI regression artifact `18417628043`; synthetic render artifact `18417363493`; build log artifact `18418147115`.
- 75 Python checks passed. Runtime-surface audit passed (238 mobile Java, 268 XML files). Canonical Music-core copy is byte-identical. ZIP CRC, relative-path and private-recording exclusion checks passed; RELEASE_HOLD retained.

## Implemented and reviewed

### Lyrics

- Explicit enhanced-LRC word markers drive discrete word highlighting; absent or invalid markers never generate guessed word timings. Repeated timestamps, duplicate timestamps, Unicode offsets and overflow boundaries have regression coverage.
- Parsing is bounded: 128 KiB input, 2,000 rows, 16,000 words total, 512 words per line and bounded expanded text.
- Long-press starts selection; taps toggle selection while active rather than seeking. Selection is document-bound, sorted, limited to six physical lines / 2,000 characters, visibly tinted and pauses automatic recentering.
- Explicit text-only sharing uses the system chooser. It shares no source URI, cache file or provider request. Track/document/cache-revision changes invalidate stale excerpts.
- Local editing preserves raw timing and song adjustment. Validation rejects unusable documents. Cache compare-and-swap checks identity, revision fields, text, source and metadata before replacing an entry; concurrent import/offset changes cannot be overwritten silently.
- Same-track late title/artist updates can retry an initially impossible automatic lookup. Old automatic responses are invalidated, while existing imports and explicit editor/search sessions are protected.
- Native lyric tick no longer copies a Video just to read its ID. Fast ticks are restricted to playing explicit-word lines; no fabricated continuous word animation was introduced.

### Queue and transport

- Ten-second queue-removal undo uses the existing playlist owner and exact before/after object snapshots. Track changes, intervening mutations, expiry, release or loss of active ownership invalidate it rather than overwriting another queue.
- Late queue title/artist/art metadata changes refresh presentation without changing queue identity or playback owner.
- Queue layout keeps the existing list child contract and accounts for a visible undo control when measuring the constrained viewport.
- Native keyboard/accessibility seek progress changes forward through the existing seek owner; stale/rebuilt seek bars and live/unknown-duration targets cannot act. No custom accessibility hooks were added; native controls/labels remain. Repeat and sleep views are unchanged from v1.17.94.

## Investigation and validation corrections

The first run, `53179705627`, built/signed the APK but failed two tests: local-editor callback timing and the constrained queue list index/layout contract. Neither was represented as a successful validation. The editor test now drains the posted dialog lifecycle before clicking; queue undo follows the list rather than displacing it. Intermediate run `53180553514` was canceled in favor of the final source. The successful final run includes subsequent cache, metadata, stale-sharing and recycled-row regressions.

The fresh reference review used Metrolist commit `30cb18840d4383e9e7291d2ffcf2b755fb142c05`, specifically lyric view/menu/share, queue and player bottom controls. No reference implementation was copied into the app, and no playback/provider ownership replacement was attempted.

[Synthetic render transport run](https://github.com/ZahidIUBAT/zTube/actions/runs/53181675483) completed. All 49 PNGs were reconstructed locally from bounded GitHub check payloads with SHA-256 verification. Directly inspected the new explicit-word and selected-excerpt renders plus the short queue: explicit progress and selected-row tint are visible, share/cancel controls fit, and the short queue remains a constrained scrolling viewport. These are synthetic renders, not device screenshots or physical motion evidence.

## Remaining acceptance and scope

- Physical-device compositor/trail acceptance from v1.17.94 remains open. Test Music and video separately: rapid opening/closing, reversal, Back, background/focus/headset transitions and artwork failures.
- Full translation/romanization, broader lyric providers, rich/image lyric sharing and sophisticated timing editing are not implemented. Current highlighting is discrete explicit timing, not full Metrolist word-animation parity.
- Queue bulk selection/drag interaction parity is not established. Undo covers the current removal path, not arbitrary session history.
- Native seek forwarding is not a complete accessibility audit. TalkBack, keyboard, large fonts, locale, insets and small-window behavior still need device evaluation.
- Real registry/file downloads, process restoration/offline URI grants, timer expiry/fade, metadata/artwork under slow networks and signed-in actions retain their existing device-validation backlog.
- No RAM/CPU improvement, universal provider coverage, full phone feel or pixel/physics parity is inferred from the test count. No new persistent timer alarm, provider, forced GC, blanket cache clearing or player owner was added.
- PR1 remains open/unmerged. Release hold is not bypassed by a green build.
