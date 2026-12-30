# Clinical AI Triage and Insurer-Clinician-Patient Governance (n = 6 Exact + n = 16, 20 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`).

## Model Architecture

The 6-unit clinical decision pipeline assigns unit 0 to the insurer prior-authorization algorithm, unit 1 to the clinical-AI triage model, units 2 and 3 to attending physicians, and units 4 and 5 to patients. Three governance regimes are evaluated on the baseline concordant state `(1, 1, 1, 1, 1, 1)` and the single-patient override dissent state `(1, 1, 1, 1, 1, 0)`.

1. `automated_prior_auth_lockin`: unilateral algorithmic denial and triage without clinician or patient override.
2. `alert_fatigue_friction_override`: weak nominal clinician override attenuated by administrative friction and alert fatigue, with no direct patient channel into coverage or triage rules.
3. `shared_clinical_cogovernance`: binding physician and patient override feeding back into clinical-AI triage and coverage rules through deliberative cross-checking.

## Main Results

### Part A: 6-Unit Exact Analysis (IIT_4_0_2023 and IIT_4_0_2026)

| Regime | phi_s (all-1) | phi_s (d=1) | maximal_complex (2023 / 2026) | macro winner 2026 (groups) | AC top-down / bottom-up (asym) | AC alg->pat / pat->alg |
|---|---:|---:|---|---|---|---:|
| `automated_prior_auth_lockin` | 0.0000 | 0.0000 | 1.0527 / 0.2067 `[0, 1]` | 0.2067 `[[0], [1]]` | 6.20 / 0.00 (+1.00) | 2.89 / 0.00 |
| `alert_fatigue_friction_override` | 0.0080 | 0.0000 | 0.3906 / 0.1928 `[0, 1]` | 0.2719 `[[0, 1]]` | 6.22 / 2.35 (+0.45) | 2.83 / 0.00 |
| `shared_clinical_cogovernance` | 0.6247 | 0.2983 | 0.6247 / 0.6247 `[0, 1, 2, 3, 4, 5]` | 1.1344 `[[0], [1], [2, 3], [4], [5]]` | 1.27 / 1.27 (+0.00) | 0.40 / 0.64 |

Automated prior-authorization lock-in produces zero whole-system micro integration, zero bottom-up actual causation, and an algorithm-only macro complex `[[0], [1]]`. Weak nominal clinician override under alert fatigue raises whole-system micro integration slightly to 0.0080, yet leaves patient-to-algorithm actual causation at zero, collapses to zero under single-patient dissent, and keeps macro exclusion captured strictly by the algorithmic tier `[[0, 1]]`. Shared clinical co-governance raises micro integration to 0.6247 (78.1x alert-fatigue override), preserves 0.2983 under single-patient dissent, makes all six units the maximal complex, unifies all three tiers in a tier-respecting 6-unit macro winner at 1.1344 under IIT 4.0 2026 (1.2948 under IIT 4.0 2023), and restores symmetric actual causation (asymmetry 0.00).

### Part B: Large-n Scaling (n = 16, 20, UPPER_BOUND, IIT_4_0_2026)

| n | Regime | phi_s (all-1) | certified (all-1) | phi_s (d=1) | certified (d=1) |
|---:|---|---:|---|---:|---|
| 16 | `automated_prior_auth_lockin` | 0.0000 | False | 0.0000 | False |
| 16 | `alert_fatigue_friction_override` | 0.0012 | False | 0.0000 | False |
| 16 | `shared_clinical_cogovernance` | 0.0395 | False | 0.0000 | False |
| 20 | `automated_prior_auth_lockin` | 0.0000 | False | 0.0000 | False |
| 20 | `alert_fatigue_friction_override` | 0.0004 | False | 0.0000 | False |
| 20 | `shared_clinical_cogovernance` | 0.0198 | False | 0.0000 | False |

At n = 16 and n = 20, automated prior-authorization lock-in remains identically zero. Shared clinical co-governance sustains 33x to 49.5x the whole-system integration of friction-attenuated clinician override (0.0395 vs 0.0012 at n = 16; 0.0198 vs 0.0004 at n = 20).

## Reproduce

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
