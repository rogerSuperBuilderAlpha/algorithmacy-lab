# Hypotheses: PyPhi 2.0 Invariance and PR #185 Audit

- Formalisms tested: `IIT_4_0_2023` and `IIT_4_0_2026`
- Builds tested: `main` (`bffcf18e`, `2.0.0rc5.dev338`) and PR #185 (`review/package-2.0` at `20f48af6`, `2.0.0rc5.dev1306`)

## Pre-registered Predictions

1. Unit permutation invariance: permuting unit indices and the state tuple preserves `phi_s` and `big_phi` within floating-point tolerance when `phi_s > 0`.
2. Binary state relabeling invariance: swapping `0 <-> 1` on a unit preserves `phi_s` and `big_phi` when `phi_s > 0`. Any discrepancy between `main` and PR #185 at `phi_s > 0` indicates a genuine numerical bug on one build.
3. Zero-weight connectivity matrix invariance: adding an unused `1` entry in `cm` that does not alter the TPM leaves `phi_s` and `big_phi` unchanged when `phi_s > 0`.
4. Timescale input validation: `dense_time` and `sparse_time` should reject negative integers, non-integer floats, and booleans with `ValueError`, matching `run_tpm` and `run_cm`.
