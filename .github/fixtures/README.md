# Regression baselines

These minimal ZIP fixtures replace three full historical source archives that regression tests previously opened. Only the entries actually compared by those tests are retained, byte-for-byte:

- `baseline-1.17.78.zip`: original Browse shell and the two normal-video mini-player layouts. Used with the exact reviewed mini-card patches.
- `baseline-1.17.83.zip`: original Playlist owner and Activity source containing the shared sheet-presenter section.
- `baseline-1.17.89.zip`: original global Glide module.

`baselines.json` records the original full-archive SHA-256, retained entry hashes and minimal-fixture hashes. `test_baseline_fixtures.py` verifies fixture integrity. Existing regression assertions remain in place; cleanup does not relax the source/layout boundaries.

These are test data, not application source candidates. Build workflows select only root-level `zTube*.zip` archives. Full historical archives and retired review artifacts remain available through Git history; they are no longer duplicated in the current checkout.
