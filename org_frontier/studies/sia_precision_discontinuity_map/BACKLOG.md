# SIA Precision Discontinuity Map — Backlog & Follow-Ups

1. **Upstream PyPhi PR (`wmayner/pyphi`):** Open an issue + PR attaching `results/test_sia_precision_reproducer.py` and `results/upstream_patch_preview.diff` addressing `PYPHI4-PREC-1..3` (`select_mip_sia`, `shortcircuit_func`, and `sia_minimization_key`).
2. **Upstream PyPhi performance issue (`PYPHI4-PREC-4`):** Profile `pyphi.config.override()` (`pyphi/conf.py:295-330`) to eliminate the ~87 ms/call overhead during parameter sweeps.
3. **Analytical derivation of the bimodal `O(ε)` vs `O(ε²)` criterion:** Characterize the exact Boolean gate symmetry condition separating the 70 quadratic (`β ≈ 2.0`) jumping triples from the 144 linear (`β ≈ 1.0`) jumping triples in 3-node networks.
4. **Negative-`Φ` normalization audit:** Investigate why `n4_rand3in_10` (`sub=(1,2,3)`) produces negative `sia.phi = -0.053655` under `ε = 1e-9` and verify whether `select_mip_sia` should clamp or flag negative `phi` partitions upstream.
