# Lab Guideline: Exact Multi-Step TPM Construction Under PyPhi 2.0 (PW-14)

## Context

In PyPhi 2.0 (both `main` `bffcf18ea` and PR #185 `20f48af6b`), IIT 4.0 partition evaluation deliberately uses exact positivity (`pyphi.numerics.strictly_positive`, commit `36aa2b276`) and exact probability comparison in `FactoredTPM._varies_along_axis`.

## Observed Hazard

Calling `pyphi.timescale.run_tpm(sbn, t)`, `dense_time(sbs, t)`, or `sparse_time(sbs, t)` on stochastic TPMs performs float64 matrix multiplication (`np.linalg.matrix_power` or `scipy.sparse.linalg.matrix_power`). Even though PR #185's `_remove_rounding` removes single-axis rounding noise so `infer_cm()` stays accurate, it does not collapse equal probabilities across distinct parent-state combinations (such as `(0, 0)` vs `(1, 1)` in XOR/parity gates).

Resulting 1 to 4 ULP (`~1e-16`) differences produce phantom distinctions with `phi ~ 1e-17..1e-16`:
- Conditionally independent 5-unit XOR system via `run_tpm(sbn, 2)`: 1 phantom distinction on PR #185 (`mech=(3,)`, `phi=1.001e-17`); 5 phantom distinctions on `main`.
- 5-unit parity ring at `t=2` (`eps=0.06`) via `dense_time` + `state_by_state2state_by_unit`: 5 phantom distinctions on PR #185, inflating `n_dist` `16 -> 21` and `n_rel` `28,863 -> 141,503` (4.9x).
- Deterministic (0/1) TPMs are unaffected.

## Lab Rule for Algorithmacy Studies

1. For multi-step stochastic studies with algebraic symmetries (XOR, parity, symmetric cooptation rings), compute the multi-step TPM analytically in closed form or in exact rational arithmetic (`fractions.Fraction`) before converting to `float64`.
2. When `run_tpm` or `dense_time` must be used on a general stochastic TPM, audit `ces.distinctions` for near-machine-epsilon distinctions (`phi < 1e-13`) and record any such sensitivity in `FINDINGS.md`.
3. Never construct `sbn = sbs @ states` directly via float64 matmul without checking `infer_cm()` against the analytical connectivity matrix.
