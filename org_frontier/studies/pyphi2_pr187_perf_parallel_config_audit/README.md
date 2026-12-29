# PyPhi 2.0 PR #187 (`404a74b81`) Round 25 Audit: Performance, Parallel Determinism, and Config Edge Cases

Reproducible verification study covering:

1. **Asymmetric `maximal_complex()` regression root cause (commit `d21a53780`):** Quantifies that `MinimumPartition.ties` (`pyphi/formalism/iit4/_minimum.py:206`) triggers `exact=True` (`fractions.Fraction`) on `141 / 189` candidate subsystems across 3 asymmetric `n=6` Ising networks even when `141 / 141` already have `|phi| > 1e-6` in both directions, causing a `+26.7%` to `+41.5%` slowdown on asymmetric `maximal_complex()` vs PR #185.
2. **Parallel determinism & worker-count invariance:** Verifies `0` mismatches across `parallel=False` and `parallel=True` (`parallel_workers=1, 2, 4, 8`, including forced `sequential_threshold=1`) at `n=6..8`.
3. **Config edge cases:** Verifies all `15 / 15` PR #185 removed/renamed attributes raise clear errors naming their replacements, conflicting overrides raise cleanly, and nested overrides restore config snapshots bit-for-bit even after exceptions.

Run:
```bash
python study.py
```
