# Non-Monotonicity and Integration Under Disagreement (n = 4, 5, 6)

Tests all 5 symmetric Boolean governance families (`monotone_threshold`, `antimonotone_threshold`, `exact_weight_bandpass`, `parity_xor`, and `hybrid_majority_parity` for `lambda in {0, 0.25, 0.50, 0.75, 1.0}`) across every Hamming weight `w = 0..n` on `n = 4, 5, 6` under both `IIT_4_0_2023` and `IIT_4_0_2026` (192 rule evaluations), comparing `all_to_all` (`k = n`) vs `leave_one_out` peer assemblies (`k = n - 1`).

## Key Results

1. **All-to-all identical coupling (`k = n`):** 100% of monotone and anti-monotone rules (and even identical non-monotone rules) yield `phi_s = 0.000000` on 100% of mixed disagreement states (`1 <= w <= n - 1`) because identical output maps restrict `im(M) = {0^n, 1^n}`.
2. **Leave-one-out peer-voting assemblies (`k = n - 1`) reveal a strict 5-tier non-monotonicity hierarchy (`IIT_4_0_2026`):**
   - `monotone_threshold`: `4.44%` mean mixed-state survival (max `33.3%`, max `phi_s = 0.145243`, surviving only at a single razor-thin tie-split weight).
   - `antimonotone_threshold`: `25.00%` mean mixed-state survival (max `33.3%`, max `phi_s = 0.463429`).
   - `exact_weight_bandpass` (non-monotone): `43.89%` mean mixed-state survival (up to `66.7%`, max `phi_s = 0.576186`, **4.0x monotone**).
   - `hybrid_majority_parity`: `43.44%` mean mixed-state survival, ramping with `lambda` up to `100%`.
   - `parity_xor` (maximally non-monotone): `83.33%` mean mixed-state survival (**100.0%** of disagreement states on even `n = 4, 6`; max `phi_s = 0.721765`, **5.0x monotone**).

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_nonmonotone_disagreement_theorem/study.py
```
