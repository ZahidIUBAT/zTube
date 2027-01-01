# 1.17.87 — Whole Music sheet transition stage (held)

The transition now has one interpolated surface rectangle, from the laid-out Music panel to the destination mini card. The surface changes corner radius and colour continuously; full-size panel contents translate and crop within it rather than shrinking transport controls. Shared artwork retains its independent uniform-crop trajectory, above panel and endpoint preview. Existing separated transport fade phases remain.

Temporary panel translation, alpha, Z, clip bounds, outline provider and outline-clipping mode are restored on release. Missing geometry retains the existing fallback. Normal-video transition paths, playback owner, feed/navigation and header gesture thresholds/settling curves are unchanged.

Validation pending Android CI and synthetic frame review. Publication remains held. This does not establish real-phone motion quality, complete Metrolist parity, new spring/velocity physics or decoded-art delivery when the expanded image has not loaded.
