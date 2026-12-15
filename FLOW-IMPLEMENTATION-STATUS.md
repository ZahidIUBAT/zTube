## Latest scope — keep feed intact, adapt only the Music player UI

The user's current request supersedes the older whole-section redesign plan below: preserve the existing Music feed and all navigation, and adapt only the Metrolist-inspired player presentation. No standalone Music screen/service reactivation or provider/account rewrite. See [Music player review](MUSIC-PLAYER-UI-REVIEW.md) and [1.17.72 validation status](RELEASE-1.17.72.md). Earlier entries below are historical, not the scope of this iteration.

## 1.17.71 follow-up — video player cleanup shipped

Signed [1.17.71](https://github.com/ZahidIUBAT/zTube/releases/tag/v1.17.71) removes the requested player tools and More submenu, promotes native Repeat/Playback queue, and preserves menu-only feature implementations. Home/Search/Downloads/You/Music navigation remains as recovered in 1.17.70; browse source changes only remove the obsolete PiP restore import/call. The standalone Music Activity/service remain disabled and the Music redesign is still unfinished. [Release scope and verification](RELEASE-1.17.71.md): CI passed 1,377 tests plus one skip; no phone UI certification.

# Flow-inspired roadmap — implementation status

## User correction after 1.17.69 phone failure — authoritative boundary

**Home, Search, Downloads and You remain unchanged. The regular video player stays simple and separate. Only the existing Music section receives the Metrolist-style experience.** The user rejected the standalone replacement/navigation takeover; do not ask for further confirmation.

Signed 1.17.70 recovery is released (build 49440261738 attempt 2 passed; 1,667 tests passed / one skipped / zero failures/errors; three navigation-boundary checks passed). This is a recovery, not completion: restore the browse shell byte-for-byte to its pre-preview version, disable standalone Music Activity/service, and keep the obsolete regular-video Music overlay removed. The original Music feed is temporarily restored. The 1.17.69 preview is withdrawn as a recommended build. See [navigation recovery notes](RELEASE-1.17.70.md). Prior implementation entries below are historical, not proof of a working or approved product.


## Music scope correction after 1.17.68 phone feedback

The user wants a complete, account-integrated YouTube Music section, not a manual overlay for regular videos. Batch 22 delivered only the earlier narrow presentation scope and does **not** complete this revised requirement. Regular video must remain separate/simple. Existing Music/liked routes do not certify full YouTube Music authentication/library synchronization. See [revised scope, source findings and implementation gates](MUSIC-SECTION-IMPLEMENTATION-PLAN.md). No new APK was released for this discovery checkpoint.

## Full Music section: implementation checkpoint 1 (not released)

Typed music catalog/request/renderer/page contracts, a separate bounded queue, account-generation-safe repository delivery and an account-switch cancellation/state coordinator now exist in `music-foundation/`. The dedicated CI contract run [49365263377](https://github.com/ZahidIUBAT/zTube/actions/runs/49365263377) passed. This code is not yet wired into the Android source ZIP; no new APK, working music sign-in/sync, or complete UI is claimed. The existing release/video experience is unchanged. See the revised plan for remaining implementation gates.

## Full Music section: native integration preview 1.17.69 (signed prerelease)

Native music pages/search/details, fixed-origin scoped read transport, separate foreground audio service/queue/session, notification/mini-player, music-first lyrics and regular-video arbitration are now implemented in the Android source archive. The old video Music overlay is removed. This is **not complete Metrolist or YouTube Music sync parity**; authenticated/live/device checks and library mutations remain unfinished. See [preview implementation/limits](RELEASE-1.17.69.md). The preview marker keeps the existing stable latest release unchanged. Signed build 49369194496 attempt 2 passed: 1,668 tests total / 1,667 passed / 1 skipped / zero failures/errors; canonical core and Shazam fixture checks passed. The first attempt was blocked by Maven 429 before compilation.

## Batch 1: delivered in 1.17.47

- Native persisted Android download-recovery job, serialized with foreground transfers.
- Interrupted transfers returned to queue; bounded transient-transfer retry state persisted.
- Unmetered-only download policy and explicit waiting states.
- Downloads settings: retry failed files; resume/forget saved collection requests.
- Saved collection download intent and restart-on-Home discovery, with existing-file deduplication.
- Finite playlist versus generated Mix classification fix.
- Searchable, capped, deduplicated local recognition history, with delete and clear controls.
- Job stop-callback lifecycle regression coverage.

[Release and device-testing notes](RELEASE-1.17.47.md).

Independent implementation in the existing Java/XML/Media3 architecture; no Flow implementation files copied. Current licensing was not changed.

## Batch 2: delivered in 1.17.48

- Persistent downloaded collection membership, per-kind exclusions and latest check status.
- Searchable member manager, manual incremental checks, explicit file-retention behavior.
- Opt-in finite-playlist following via a persisted six-hour Android job plus due checks on Home.
- Deletion/cancellation exclusions; no automatic deletion for upstream removals.
- Partial-enumeration and continuation regression coverage.

[Release and device-testing notes](RELEASE-1.17.48.md). Background checks are subject to Android/OEM restrictions; there is no exact timing guarantee. Existing collections need a fresh download/check to establish membership.

## Batch 3: delivered in 1.17.49

- Separate opt-in channel rules, settings/card-menu entry points and persisted constrained scheduler.
- Safe first-check baseline of the latest 100 uploads; no automatic back-catalogue download.
- Audio/video maximum quality and labelled-Shorts policies; pause/forget invalidates stale lookups.
- Five files per channel per check, 20 active automatic downloads globally, separate configurable admission/retention budget and conservative space/size guards.
- Persistent pending reasons, deletion/cancellation exclusions and bounded discovery history; no automatic file eviction.

[Release, limits and device checklist](RELEASE-1.17.49.md). Channel enumeration and OEM background behavior still need phone testing. This is bounded recent-upload following, not an archival mirror.

## Batch 4: delivered in 1.17.50

- In-player timed/plain lyrics, guarded tap-to-seek and saved timing adjustment.
- UTF-8 LRC/text import and a bounded atomic offline cache, with per-video/all-cache deletion.
- Explicit LRCLIB search, editable track/artist fields, recording selection and privacy disclosure; request/response behavior tested, live provider access still needs phone testing.
- System-picker export of metadata JSON, adjusted lyrics and already cached cover images; media files are not rewritten.
- Parser/cache/lookup/export regression coverage and bounded intent/import payloads.

[Release and phone checklist](RELEASE-1.17.50.md). This is the lyrics + portable-file foundation, not embedded-tag rewriting or a media-recovery scanner.

## Batch 5: delivered in 1.17.51

- User-selected saved-media recovery: bounded inspection, selectable preview, durable read-only document links and explicit unlink-without-delete behavior.
- Local IDs without guessed YouTube associations; automatic remote metadata/history and rating writes guarded for recovered local documents.
- Persisted bounded chapter metadata, local-download chapter restoration and cached chapter JSON export fallback.
- Component regression coverage for recovery references, URI/media aliases, ownership/state validation and chapter cache behavior.

[Release and device checklist](RELEASE-1.17.51.md). Real document-provider grants, codec playback and original-file retention must still be checked on a phone. Recovery is a user-selected tool, not an automatic whole-storage scan.

## Batch 6: delivered in 1.17.52

- Offline UTF-8 SRT/WebVTT import with bounded cue/timestamp/text parsing and atomic per-video cache.
- Searchable in-player transcript, active-cue highlighting, guarded seek, explicit clipboard copy and follow/browse controls.
- Normalized VTT/SRT and timestamped text exports; cached subtitle data included in metadata JSON exports.
- Per-video/all-cache removal preserves media, lyrics, chapters and original documents.
- Parser/cache regression coverage, including overlaps/gaps, markup normalization, round trips, invalid replacements and cache budgets.

[Release and device checklist](RELEASE-1.17.52.md). Imported sidecars are not installed in native on-video CC tracks, and no automatic caption-provider retrieval was added.

## Batch 7: private timestamp notes (1.17.53)

- User-authored per-video timestamp notes, tap-to-seek and long-press edit/delete with stable keys and timestamp preservation.
- Readable timestamped text export through Android's document picker.
- Separate atomic private storage; no automatic eviction. Limits reject excess records rather than discarding existing notes.
- Queue/video identity guards; corrupt/unreadable records are not treated as empty by the editor.
- Thirteen new storage/export component tests; physical UI/player checks remain necessary.

[Release notes and phone checklist](RELEASE-1.17.53.md). No note sync/import or embedded-tag rewriting was added.

## Batch 8: timestamp-note backup/restore and search (1.17.54)

- Versioned single-video JSON backups and picker-mediated restore with explicit count/ID preview and merge confirmation.
- Non-destructive merge, content deduplication, conflicting-key preservation and exact video-ID checks; bounds reject an entire over-limit merge.
- Local literal note search and correct filtered-row seek/edit/delete indexing.
- Background note storage and export-choice scans; key-level edits/deletes preserve other keys saved since a sheet was loaded.
- Eighteen new backup/merge/search component tests, retaining all earlier notes tests.

[Release notes and phone checklist](RELEASE-1.17.54.md). No automatic sync, cross-video remapping, encrypted/all-library backup or text-file restore.

## Batch 9: one-shot sleep countdown (1.17.55)

- Player gear quick countdowns (5–120 minutes), live remaining time and replace/cancel controls.
- Monotonic, one-shot pause through the existing shared playback controller; independent of media speed/seek and saved inactivity timeout.
- Engine release cancels callbacks and countdown state; no persisted alarm, new service/session or autoplay/repeat preference changes.
- Twelve deadline-policy tests and eight Robolectric scheduler/lifecycle tests added.

[Release notes and phone checklist](RELEASE-1.17.55.md). OS sleep/suspension can delay pausing; no exact-alarm guarantee, fade-out or end-of-video mode.

## Batch 10: imported on-video caption display (1.17.56)

- Optional imported SRT/WebVTT text over the existing player viewport, with explicit default-off global enable and native-caption-view suppression/fallback.
- Overlap-aware cue projection, gap/end clearing, playhead-following seeks and speed-independent timestamps; three text sizes and ±30-second display-only adjustment.
- Background per-video document loading with revision/generation guards and Activity-release cleanup; no new player/session/service or media rewrite.
- Thirty new timing/view-component regression tests, retaining earlier subtitle/parser/cache checks.

[Release notes and phone checklist](RELEASE-1.17.56.md). This supersedes the earlier lack of on-video imported text but does not install a native CC selector track, preserve source styling/regions, or retrieve online captions. Physical synchronization, PiP and native-caption interoperability still need phone testing.

## Batch 11: per-video caption display overrides (1.17.57)

- Per-video enabled/size/delay snapshots, global fallback and confirmed reset to inheritance.
- Captured-ID settings scope and bounded 200-record non-evicting private preference store.
- Twelve new preference tests for isolation, inheritance, reset, corruption fallback and bounds.

[Release notes and phone checklist](RELEASE-1.17.57.md). Overrides are separate from sidecar cache records; no bulk settings browser/export or cross-ID remapping.

## Batch 12: guarded local queue management (1.17.58)

- Manage local queue sheet: move to next, move up/down, remove, shuffle/clear upcoming and one-level conditional Undo.
- Shared queue snapshot/current-identity guard preserves current/history and rejects stale whole edits; explicit Refresh discards Undo.
- Eighteen new queue-component tests cover ordering, membership, current/history protection, stale edit/undo refusal and empty/boundary behavior.

[Release notes and phone checklist](RELEASE-1.17.58.md). Local queue only: no YouTube playlist mutation, remote-list materialization, autoplay disabling, saved queues, drag/multi-select or import/export. Existing playback modes remain authoritative.

## Batch 13: queue title search and multi-select (1.17.59)

- Local literal title filtering, identity-mapped filtered actions and explicit checkbox selection mode.
- Ordered selected-next and confirmed bulk removal, including hidden selected rows with explicit counts; same guarded one-level Undo.
- Fourteen new model tests for search, selection validation/order, bulk undo, stale guards and identity lookup.

[Release notes and phone checklist](RELEASE-1.17.59.md). No saved queues, drag/select-all, remote playlist materialization or queue import/export; actual checkbox/filter UI and next-item playback remain device checks.

## Batch 14: direct lyrics and automatic timed matching (1.17.60)

- CC tap opens Lyrics directly; native subtitles remain on long-press/gear. Taller lyrics view and explicit Follow playback resume.
- Default-on, user-requested automatic LRCLIB metadata lookup when the open track lacks saved lyrics and has a known ready-player duration; persistent off switch and inline disclosure.
- Conservative unique timed title/artist/duration matching, saved/imported cache protection and one-attempt-per-open-track behavior; manual fallback remains.
- Lyrics view follows queue video-ID changes, cancels old requests/dialogs and uses current-track import/export/seek guards.
- Eighteen new policy/cache tests. Live LRCLIB and physical music synchronization are unverified; no full-screen dedicated music mode/EQ or invented timing.

[Release notes and phone checklist](RELEASE-1.17.60.md).

## Batch 15: newer-feature UI consistency audit/polish (1.17.61)

- Shared responsive player-tool controls, themed shaped fields/actions, empty/loading states and scrollable headers preserving list area.
- Material dialog consistency across newer lyrics/notes/caption/queue/download/recovery/history/settings flows; timer action styling and recovery dp spacing.
- Background saved lyrics/transcript reads/parsing; notes stale-error/dismissal fixes and disabled empty-selection queue actions.
- Nine new structural UI component tests; existing behavior suites retained. No navbar/recognition-engine/storage-format changes.

[Detailed findings and limits](AUDIT-1.17.61.md) · [Release/phone checklist](RELEASE-1.17.61.md). No claim of physical screenshot/font-scale/provider validation or all main-thread write paths being eliminated.

## Batch 16: device audio-effects access (1.17.62)

- Gear → Device audio effects opens a compatible installed panel for the existing positive ExoPlayer audio session; unavailable/not-ready/failure states are explicit.
- Standard opt-in OPEN/CLOSE session notifications, session-change rebinding and teardown cleanup; no new player, DSP instance or session-zero effect.
- Fifteen new intent/session-state tests. Device/provider controls, audible processing, routes/offload and lifecycle behavior remain unverified on a phone.

[Release notes and phone checklist](RELEASE-1.17.62.md). This is device-panel integration, not a built-in equalizer/preset editor or guaranteed provider support.

## Batch 17: end-of-current-item sleep timer (1.17.63)

- Mutually exclusive end-of-item / existing countdown modes with explicit active status and shared cancel.
- One-shot pause before repeat/queue/autoplay end dispatch, direct/synthetic loader-end and deferred playback-mode guards; manual replay allowed afterward.
- Different video IDs cancel end mode, same-ID reloads preserve it; engine teardown clears either mode. Live streams must actually end; end-as-error stops conservatively.
- Fourteen new timer state tests. Physical repeat/autoplay/PiP/notification end-to-end checks remain required.

[Release notes and phone checklist](RELEASE-1.17.63.md). User declined further EQ work; device audio-effects integration was not expanded in this batch. No fade-out or guessed live ending.

## Batch 18: all-notes library backup and restore (1.17.64)

- Explicit Android document picker all-notes JSON export/import alongside per-video file tools; 8 MiB / 200 videos / 100 notes per video bounds.
- Exact-ID merge preview, duplicate-content skip, conflicting-key preservation, post-preview re-read and whole-plan preflight before imported saves.
- Per-video atomic saves, explicit partial-write failure counts, safe idempotent retry; no global transaction/rollback claim. Corrupt/oversized local export fails rather than skipping notes.
- Twenty-four new library model tests including injected first/mid-write failure. No physical phone/provider durability or visual audit; no cloud sync or storage scan.

[Release notes and phone checklist](RELEASE-1.17.64.md). Plain-text private notes/IDs; file-provider cloud behavior belongs to the chosen provider. Oversized libraries need per-video backups.

## Batch 19: saved local queues (1.17.65)

- App-private named current+loaded-tail snapshots with ordered ID/title preview, confirmed Play now / Append / Rename / Delete.
- Stale active-queue guards before play/append; append deduplicates against current/history/tail and preserves playback. Play replacement discards local queue/history only after confirmation; no Undo claimed.
- Bounded AtomicFile store: 20 queues, 300 unique IDs each, 80-character names, 200-character title snapshots, 4 MiB file; active device capacity can be lower. No silent corrupt-store reset.
- Thirty-five new store/action tests. No full remote-list materialization, local-file queue restore, position persistence, export/import, availability preflight or verified unavailable badges; preview states availability is unknown and existing engine errors/recovery apply when played.

[Release notes and phone checklist](RELEASE-1.17.65.md). Repeat/shuffle/autoplay policies unchanged; actual playback/provider/OEM/visual behavior remains a phone check. Further EQ work skipped.

## Batch 20: saved-queue document backup and merge restore (1.17.66)

- Saved queues → Queue backup files: export all named queues / import UTF-8 JSON via Android document picker, private plain-text disclosure and preview counts.
- Non-destructive ordered-ID-sequence deduplication, key-collision rekeying, current-data re-read/capacity checks and one AtomicFile saved-library write. No Play/Append or active Playlist mutation on import; explicit Refresh afterward.
- Shared 4 MiB / 20 queues / 300 unique IDs limits; corrupt existing data/over-capacity merge fail rather than reset/truncate. No automatic cloud sync, media transfer, position persistence or availability preflight.
- Twenty-two new transfer model tests, including bounded-nesting/trailing-document checks. Physical provider/Activity lifecycle/storage failure/visual checks remain outstanding.

[Release notes and phone checklist](RELEASE-1.17.66.md). Keep JSON private; failed provider export may leave an incomplete destination. Existing background/PiP policies still apply; further EQ work skipped.

## Batch 21: guarded saved-queue item editing (1.17.67)

- Saved preview → More → Edit saved items: immediate move-first/up/down and confirmed removal, persisted copy only; no live queue/account mutation or Undo.
- At least one item remains; whole-queue removal uses existing confirmed Delete. Boundary actions omitted, error state disables item actions until explicit Refresh.
- Full expected name/ordered ID/title content checks now protect edits and existing Rename/Delete against stale dialogs. Existing save/import/export schema and limits unchanged.
- Nineteen new edit model tests, including stale rename/delete/content preservation and no active Playlist mutation. No drag/multi-select/arbitrary item insertion or physical UI/playback/storage durability claim.

[Release notes and phone checklist](RELEASE-1.17.67.md). Existing unavailable-item disclosure, repeat/autoplay and player architecture retained; further EQ work skipped.

## Batch 22: approved dedicated music presentation (1.17.68)

- Gear → Music, manual Video view/Back return. Artwork/Lyrics tabs with real metadata, contained thumbnail fallback, timeline, existing Like/Previous/Play/Pause/Replay/Next/Repeat, Queue and active Sleep timer actions.
- Embedded reuse of existing LyricsSheet lookup/cache/timing/import/follow controller, not a new provider. Portrait height-capped content/scrollable controls and split landscape; saved Music/Lyrics view state and PiP overlay hide/restore.
- Opaque presentation sibling only: no second player/session/queue, engine restart or audio-only/network savings promised. No new swipe gestures/global navbar redesign; actual native surface/lifecycle/inset/font behavior remains a phone check.
- Fourteen new structural/component tests including minimum Android 24 construction, action routing, unready/live/unknown seeks, layout measurement, content reuse and late artwork metadata identity.

[Release notes and phone checklist](RELEASE-1.17.68.md). First native implementation of the approved prototype, not a pixel-identical or device-certified rendering. Further EQ work skipped.

## Not yet implemented / next batches

1. **Offline metadata follow-up**: embedded tags, native imported-track registration/source-layout preservation and optional association recovery from exported metadata. Optional on-video imported text display shipped in batch 10; manual sidecars/transcripts shipped in batch 6; chapter persistence and user-selected recovery in batch 5. Automatic whole-storage scanning was not added.
2. **Optional caption retrieval and notes refinements**: provider-backed caption retrieval if pursued; notes sync and cross-video migration remain separate; all-library backup shipped in batch 18. Manual transcript tools shipped in batch 6; private notes with seek/edit/delete/text export in batch 7; per-video JSON backup/restore and note search in batch 8.
3. **Music UI follow-up / timer refinements**: first dedicated music presentation shipped in batch 22; native phone visual/lifecycle/lyrics listening feedback and further polish remain. Keep one playback service and avoid competing media sessions. One-shot fixed-duration sleep countdown shipped in batch 9; end-of-current-item shipped in batch 17; fade remains separate.
4. **Optional expansion**: imports/exports, widgets, local discovery/taste controls, profiles and audited local-device transfer.

Recognition from audio files, history synchronization and fully unattended collection discovery are not included in batch 1. Preserve the working Shazam engine, account playback, PiP/native engines, navbar-only physical swipes, bottom Search, themes and icon throughout.

## Validation rule

Each release needs signed build verification, existing + feature regression tests, runtime/content audits and truthful device limitations. Source review or a successful compilation is not treated as proof of OEM/account behavior. Test and fix each batch before stacking the next major subsystem.
