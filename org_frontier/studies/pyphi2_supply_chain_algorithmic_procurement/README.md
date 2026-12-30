# Algorithmic Supply-Chain and Procurement Governance (n = 6 Exact + n = 16, 20, 24 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`).

## Model Architecture

The 6-unit supply chain assigns units 0 and 1 to anchor buyer and platform procurement algorithms (contract pricing and lead-time allocation), units 2 and 3 to tier-1 logistics routers, and units 4 and 5 to tier-2 suppliers. Four governance regimes are evaluated on the baseline coordinated state `(1, 1, 1, 1, 1, 1)` and the single-supplier shock state `(1, 1, 1, 1, 1, 0)`.

1. `monopsony_squeeze`: unilateral price and lead-time dictation by the buyer algorithms with zero supplier or router feedback.
2. `jit_unidirectional_forecast`: just-in-time top-down demand push with router throughput telemetry into the allocation buyer, paired with zero upstream supplier disruption feedback.
3. `collaborative_visibility`: shared inventory and disruption alerts from suppliers feeding back into routers and buyer algorithms.
4. `cooperative_risk_sharing`: bidirectional multi-tier cross-checking and joint buffer governance across buyers, routers, and suppliers.

## Main Results

### Part A: 6-Unit Exact Analysis (IIT_4_0_2023 and IIT_4_0_2026)

| Regime | phi_s (all-1) | phi_s (d=1) | maximal_complex (2023 / 2026) | macro winner 2026 (groups) | AC top-down / bottom-up (asym) | AC buy->sup / sup->buy |
|---|---:|---:|---|---|---|---:|
| `monopsony_squeeze` | 0.0000 | 0.0000 | 1.0527 / 0.2067 `[0, 1]` | 0.2067 `[[0], [1]]` | 6.20 / 0.00 (+1.00) | 2.89 / 0.00 |
| `jit_unidirectional_forecast` | 0.0000 | 0.0000 | 0.2929 / 0.1839 `[0, 1]` | 0.3642 `[[0], [1, 3]]` | 6.31 / 1.01 (+0.72) | 3.18 / 0.00 |
| `collaborative_visibility` | 0.0331 | 0.0000 | 0.1771 / 0.1771 `[0, 1]` | 0.5168 `[[0, 2], [1, 5]]` | 5.55 / 3.23 (+0.26) | 2.02 / 1.17 |
| `cooperative_risk_sharing` | 0.6247 | 0.2983 | 0.6247 / 0.6247 `[0, 1, 2, 3, 4, 5]` | 1.1344 `[[0], [1], [2, 3], [4], [5]]` | 1.27 / 1.27 (+0.00) | 0.40 / 0.64 |

Monopsony squeeze and unidirectional JIT forecasting both produce zero whole-system micro integration and zero supplier-to-buyer actual causation, and both exclude tier-2 suppliers from the winning macro complex. Adding collaborative visibility lifts whole-system micro integration to 0.0331, pulls supplier unit 5 into the winning macro complex, and lowers directional actual-causation asymmetry from +1.00 to +0.26, yet a single-supplier shock still collapses micro integration to zero. Cooperative risk sharing raises whole-system micro integration to 0.6247 (18.9x collaborative visibility), retains 0.2983 under a single-supplier shock, makes all six units the maximal complex, produces a tier-respecting 6-unit macro winner at 1.1344 under IIT 4.0 2026 (1.2948 under IIT 4.0 2023), and restores symmetric actual causation (asymmetry 0.00).

### Part B: Large-n Scaling (n = 16, 20, 24, UPPER_BOUND, IIT_4_0_2026)

| n | Regime | phi_s (all-1) | certified (all-1) | phi_s (d=1) | certified (d=1) |
|---:|---|---:|---|---:|---|
| 16 | `monopsony_squeeze` | 0.0000 | False | 0.0000 | False |
| 16 | `jit_unidirectional_forecast` | 0.0000 | False | 0.0000 | False |
| 16 | `collaborative_visibility` | 0.0008 | False | 0.0000 | False |
| 16 | `cooperative_risk_sharing` | 0.0395 | False | 0.0000 | False |
| 20 | `monopsony_squeeze` | 0.0000 | False | 0.0000 | False |
| 20 | `jit_unidirectional_forecast` | 0.0000 | False | 0.0000 | False |
| 20 | `collaborative_visibility` | 0.0002 | False | 0.0000 | False |
| 20 | `cooperative_risk_sharing` | 0.0198 | False | 0.0000 | False |
| 24 | `monopsony_squeeze` | 0.0000 | False | 0.0000 | False |
| 24 | `jit_unidirectional_forecast` | 0.0000 | False | 0.0000 | False |
| 24 | `collaborative_visibility` | 0.0001 | True | 0.0000 | True |
| 24 | `cooperative_risk_sharing` | 0.0099 | True | 0.0000 | True |

Across n = 16, 20, and 24, monopsony squeeze and unidirectional JIT forecasting remain identically zero. Cooperative risk sharing holds 49x to 99x the whole-system integration of collaborative visibility, reaching 0.0099 against 0.0001 at n = 24 with `specified_state_certified = True`.

## Reproduce

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
