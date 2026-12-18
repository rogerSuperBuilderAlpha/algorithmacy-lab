# ergodic_shifted_cycle_remainder — follow-up backlog

1. Test why `Cov_basin(D_trans, D_cyc)` (constructive sign alignment between transient excess and cycle-entry polarity) predicts triadic `Φ > 0` on `n = 3` (`AUC 0.6871` on Panel A at `T = 64`, `0.6362` on Panel B_new at `T = 60, 120`) but disappears on random `n = 4` mixed 2/3-input forms (`Δ_shift AUC 0.4736–0.5410`): compare 2-input vs 3-input gate density and attractor period distributions across `n = 3, 4`.
2. Upstream PyPhi PRs/issues from `results/pyphi_audit.json`:
   - Bugfix PR: `pyphi/new_big_phi/__init__.py:352` (`if partitions == "GENERAL":` → `if partition_scheme == "GENERAL":`).
   - Bugfix PR: `pyphi/new_big_phi/__init__.py:578–582` (`maximal_complex()` `default=NullSystemIrreducibilityAnalysis()`).
   - Feature/warning issue: silent state-tie Φ spread (13/226 forms, max 1.0 bit, 5 binary verdict flips) and cache-retention across tied `system_state` evaluations on `n = 4`.
