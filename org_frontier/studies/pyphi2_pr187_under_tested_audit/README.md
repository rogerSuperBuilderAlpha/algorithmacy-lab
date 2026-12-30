# PyPhi 2.0 PR #187 (`404a74b81`) Under-Tested Areas Verification Audit

Reproducible verification study covering four under-tested subsystems on `wmayner/pyphi` PR #187 (`review/option-names`, head `404a74b81`, including PR #185 `20f48af6` and PR #186 `b80441dfc`):

1. **IIT 3.0 on symmetric networks after commit `b80441dfc`:** Direct per-subset `System(...).sia()` sweep vs `pyphi.maximal_complex()`, plus full-campaign differential check against PR #185 (`0 / 132` mismatches across `n=3, 4` circulant Ising and symmetric deterministic Boolean networks).
2. **IIT 3.0 `ces_measure="SUM_SMALL_PHI"` after commit `fac591b1a`:** Independent `min_cut |sum_phi_unpart - sum_phi_part|` verification, reducibility safety check (`0 / 20` DAG/disconnected networks made positive), and partition-choice audit comparing `min_cut |Delta|` against signed `min_cut Delta` (documenting the exact `19 / 104` deterministic `n=3` networks with negative-diff cuts, including `det_17` / `det_35` where `abs()` preserves `Phi = 0` reducibility and `det_20` / `det_25` / Will's 2-unit OR/XOR where `abs()` flips `bool(sia)` from `False` to `True`).
3. **Actual Causation (AC 2019):** Independent zero-PyPhi Albantakis et al. (2019) PMI brute-force oracle across binary stochastic, binary deterministic, and non-binary `(3, 2)` `FactoredTPM` transitions, plus unit-permutation and state-relabeling invariance checks.
4. **Serialization / saving & loading:** Round-trip tests across `pyphi.serialize.dumps/loads`, `pyphi.serialize.save/load` (`.json.gz`), and `pickle.dumps/loads`, plus malformed-payload rejection and PR #185 -> PR #187 cross-version `ConfigSnapshot` `ValueError` verification.

Run:
```bash
python study.py
```
