# Algorithmic Management on a Gig Platform (n = 6 Exact + n = 16, 20, 24 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`).

## Model Architecture

The 6-unit gig platform assigns unit 0 to the dispatch algorithm, unit 1 to the surge-pricing and rating controller, units 2 and 3 to regional zone routers, and units 4 and 5 to drivers. Four governance regimes are compared on both the unanimous active state `(1, 1, 1, 1, 1, 1)` and the single-driver dissent state `(1, 1, 1, 1, 1, 0)`.

1. `opaque_deactivation_lock_in`: one-way algorithmic rating and deactivation threat with zero worker appeal.
2. `surge_pricing_manipulation`: state-dependent asymmetric surge incentives driven by opaque zone telemetry, with zero driver transparency or appeal.
3. `algorithmic_transparency_appeal`: auditable dispatch paired with an explicit worker appeal channel feeding back into the pricing and rating controller.
4. `cooperative_cogoverned_dispatch`: symmetric bidirectional worker co-governance over dispatch and pricing rules.

## Main Results

### Part A: 6-Unit Exact Analysis (IIT_4_0_2023 and IIT_4_0_2026)

Both formalisms agree to six decimal places on all four regimes.

| Regime | phi_s (all-1) | phi_s (d=1) | maximal_complex | macro winner (groups) | AC top-down / bottom-up (asym) | AC ctrl->wrk / wrk->ctrl |
|---|---:|---:|---|---|---|---:|
| `opaque_deactivation_lock_in` | 0.0000 | 0.0000 | 0.2067 `[0, 1]` | 0.2067 `[[0], [1]]` | 6.20 / 0.00 (+1.00) | 2.89 / 0.00 |
| `surge_pricing_manipulation` | 0.0000 | 0.0000 | 0.1839 `[0, 1]` | 0.3267 `[[0], [1, 3]]` | 6.29 / 1.06 (+0.71) | 3.16 / 0.00 |
| `algorithmic_transparency_appeal` | 0.0331 | 0.0000 | 0.1771 `[0, 1]` | 0.5168 `[[0, 2], [1, 5]]` | 5.55 / 3.23 (+0.26) | 2.02 / 1.17 |
| `cooperative_cogoverned_dispatch` | 0.6398 | 0.2817 | 0.6398 `[0, 1, 2, 3, 4, 5]` | 1.1042 `[[0, 1], [2], [3], [4], [5]]` | 1.41 / 1.41 (+0.00) | 0.45 / 0.71 |

Opaque deactivation lock-in and surge-pricing manipulation both yield zero whole-system micro integration and zero driver-to-controller actual causation, and both exclude drivers from the winning macro complex. Adding algorithmic transparency and a worker appeal channel lifts whole-system micro integration to 0.0331, drops actual-causation directional asymmetry from +1.00 to +0.26, and pulls driver unit 5 into the winning macro complex, although single-driver dissent still collapses micro integration to zero. Cooperative co-governed dispatch raises whole-system micro integration to 0.6398 (19.3x transparency with appeal), preserves 0.2817 under single-driver dissent, makes the full 6-unit platform the maximal complex, yields a tier-respecting 6-unit macro winner at 1.1042, and restores symmetric actual causation (asymmetry 0.00).

### Part B: Large-n Scaling (n = 16, 20, 24, UPPER_BOUND, IIT_4_0_2026)

| n | Regime | phi_s (all-1) | certified (all-1) | phi_s (d=1) | certified (d=1) | time (s) |
|---:|---|---:|---|---:|---|---:|
| 16 | `opaque_deactivation_lock_in` | 0.0000 | False | 0.0000 | False | 0.001 |
| 16 | `surge_pricing_manipulation` | 0.0000 | False | 0.0000 | False | 0.001 |
| 16 | `algorithmic_transparency_appeal` | 0.0008 | False | 0.0000 | False | 0.213 |
| 16 | `cooperative_cogoverned_dispatch` | 0.0742 | False | 0.0000 | False | 0.135 |
| 20 | `opaque_deactivation_lock_in` | 0.0000 | False | 0.0000 | False | 0.001 |
| 20 | `surge_pricing_manipulation` | 0.0000 | False | 0.0000 | False | 0.001 |
| 20 | `algorithmic_transparency_appeal` | 0.0002 | False | 0.0000 | False | 0.589 |
| 20 | `cooperative_cogoverned_dispatch` | 0.0184 | False | 0.0000 | False | 0.530 |
| 24 | `opaque_deactivation_lock_in` | 0.0000 | False | 0.0000 | False | 0.005 |
| 24 | `surge_pricing_manipulation` | 0.0000 | False | 0.0000 | False | 0.001 |
| 24 | `algorithmic_transparency_appeal` | 0.0001 | True | 0.0000 | True | 0.174 |
| 24 | `cooperative_cogoverned_dispatch` | 0.0091 | True | 0.0000 | True | 0.137 |

At every scale through n = 24, cooperative co-governed dispatch maintains roughly 90x the whole-system integration of transparency with appeal (0.0091 vs 0.0001 at n = 24, both certified with `specified_state_certified = True`), while opaque deactivation and surge-pricing manipulation remain identically zero.

## Reproduce

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
