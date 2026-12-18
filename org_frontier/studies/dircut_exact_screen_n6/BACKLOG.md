# Backlog — dircut_exact_screen_n6

- [ ] **Cause-side exact screen:** Pair the forward-repertoire zero-TV directional-cut screen with an analogous backward-repertoire (cause-side) zero-TV check to see whether it eliminates the remaining `tv > 0, Φ = 0` false positives (such as `P6 idx=10`, which cost `10.26s` at `n = 6`).
- [ ] **Upstream PyPhi PRs:** Open minimal, test-backed PRs to `wmayner/pyphi` for (1) `partitions == "GENERAL"` typo fix (`pyphi/new_big_phi/__init__.py:352`), (2) exact zero-TV directional-cut pre-screen before `SET_UNI/BI` enumeration, and (3) lazy `graphillion` import for Python 3.13 compatibility.
- [ ] **Larger `n = 6` mixed-k stress test:** Extend `P6` to mixed in-degree `k ∈ {1, 2, 3}` at `n = 6` to test whether `BASE + CUT` maintains `0.0%` `cascade@10%` miss out-of-family at `n = 6`.
