# v1.17.76 — remaining Music player work (held)

First stage: supported advanced sleep behaviour and visible timer feedback.
- Music sleep dialog updates the remaining time each second while shown; callback removed on dismissal.
- Optional finish-current-song after countdown expiry, final-minute engine-gain fade, and saved duration/options defaults. Defaults do not persist or rearm a running timer.
- Fade restores original gain on pause/cancel/detach unless manual volume changed; it never adjusts system volume. Both options together fade to silence at expiry, then pause at song end. This is disclosed in the UI.
- Pending end after expiry is bound to the track active at expiry; explicit navigation to a different track cancels that pending end, matching existing end-of-song semantics.
- Music footer shows active countdown/end-of-song state rather than an unchanging moon icon.
- Music timer content scrolls for constrained screens. Original video CC/lyrics boundary, feed/navigation, and excluded features remain unchanged.

Added 11 advanced timer regressions alongside the existing timer tests. Validation pending full Android/common CI; release held. This is not completion of the entire Metrolist parity backlog, live device validation or PR merge.
