# Algorithmic Credit Scoring & Adverse-Action Recourse (n = 6 Micro/Macro/AC + n = 16, 20 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`, `mip_search="UPPER_BOUND"`).

## Model
Three-tier credit-allocation system:
- Tier 0 (Lender risk-model controllers): `[0, 1]` at `n = 6` (~1/3 at large `n`)
- Tier 1 (Credit-bureau / scoring pipelines): `[2, 3]` at `n = 6` (~1/3 at large `n`)
- Tier 2 (Loan applicants): `[4, 5]` at `n = 6` (~1/3 at large `n`)

## Main Results
1. `blackbox_redlining` vs `explanation_without_recourse`:
   - Disclosure without binding error correction or model retraining is IIT-equivalent to blackbox redlining: both yield whole-system `phi_s = 0.0000` at `n = 6, 16, 20`, `maximal_complex = 0.1153 [0, 1]`, and lender-only macro capture `[[0, 1]]` (`0.1273` under 2026, `0.7268` under 2023).
   - Adverse-action explanation alone nudges token-level AC slightly (`bu = 0.54`, `asym = +0.84` vs `+1.00`) without breaking lender capture.
2. `binding_contestation_retraining`:
   - Unifies all 6 units `[0, 1, 2, 3, 4, 5]` at `phi_s = 0.7750` (both 2023 and 2026), symmetric AC (`0.00`).
   - Scales cleanly and survives `d = 1` applicant dispute at `n = 16` (`0.1143`, `d1 = 0.1143`) and `n = 20` (`0.0591`, `d1 = 0.0590`).
3. Deterministic parity: re-run verified `0.00e+00` max diff (0 mismatches) in `7.7-7.8 s`.

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
