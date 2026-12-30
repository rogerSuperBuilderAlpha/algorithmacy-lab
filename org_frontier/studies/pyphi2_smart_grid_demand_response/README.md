# Smart Grid and Algorithmic Demand-Response Governance (n = 6 Exact + n = 16, 20 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`).

## Model Architecture

The 6-unit electricity grid assigns units 0 and 1 to utility and ISO dispatch algorithms (generation dispatch and real-time pricing or curtailment), units 2 and 3 to substation and smart-meter aggregators, and units 4 and 5 to prosumer households with distributed storage. Three governance regimes are evaluated on the balanced state `(1, 1, 1, 1, 1, 1)` and the single-prosumer outage shock state `(1, 1, 1, 1, 1, 0)`.

1. `unilateral_load_shedding`: top-down remote curtailment without prosumer or aggregator feedback into ISO dispatch.
2. `price_broadcast_only`: dynamic price signals broadcast top-down with passive household elasticity and one-way substation load telemetry into the pricing controller, with zero bidirectional prosumer bidding.
3. `transactive_microgrid_cogov`: bidirectional prosumer, aggregator, and ISO cross-balancing over storage and dispatch.

## Main Results

### Part A: 6-Unit Exact Analysis (IIT_4_0_2023 and IIT_4_0_2026)

| Regime | phi_s (all-1) | phi_s (d=1) | maximal_complex (2023 / 2026) | macro winner 2026 (groups) | AC top-down / bottom-up (asym) | AC iso->pros / pros->iso |
|---|---:|---:|---|---|---|---:|
| `unilateral_load_shedding` | 0.0000 | 0.0000 | 1.0527 / 0.2067 `[0, 1]` | 0.2067 `[[0], [1]]` | 6.20 / 0.00 (+1.00) | 2.89 / 0.00 |
| `price_broadcast_only` | 0.0000 | 0.0000 | 0.2530 / 0.1839 `[0, 1]` | 0.3267 `[[0], [1, 3]]` | 6.25 / 1.06 (+0.71) | 3.12 / 0.00 |
| `transactive_microgrid_cogov` | 0.6247 | 0.2983 | 0.6247 / 0.6247 `[0..5]` | 1.1344 `[[0], [1], [2, 3], [4], [5]]` | 1.27 / 1.27 (+0.00) | 0.40 / 0.64 |

Unilateral load shedding and dynamic price broadcast without prosumer bidding both yield zero whole-system micro integration, zero prosumer-to-ISO actual causation, and macro exclusion of prosumer households (`[[0], [1]]` under load shedding; `[[0], [1, 3]]` under price broadcast with substation telemetry). Transactive microgrid co-governance lifts whole-system micro integration to 0.6247, retains 0.2983 under a single-prosumer outage shock, makes all six units the maximal complex, yields a tier-respecting 6-unit macro winner at 1.1344 under IIT 4.0 2026 (1.2948 under IIT 4.0 2023), and restores symmetric actual causation (asymmetry 0.00).

### Part B: Large-n Scaling (n = 16, 20, UPPER_BOUND, IIT_4_0_2026)

| n | Regime | phi_s (all-1) | certified (all-1) | phi_s (d=1) | certified (d=1) |
|---:|---|---:|---|---:|---|
| 16 | `unilateral_load_shedding` | 0.0000 | False | 0.0000 | False |
| 16 | `price_broadcast_only` | 0.0000 | False | 0.0000 | False |
| 16 | `transactive_microgrid_cogov` | 0.0395 | False | 0.0000 | False |
| 20 | `unilateral_load_shedding` | 0.0000 | False | 0.0000 | False |
| 20 | `price_broadcast_only` | 0.0000 | False | 0.0000 | False |
| 20 | `transactive_microgrid_cogov` | 0.0198 | False | 0.0000 | False |

At n = 16 and n = 20, both unilateral load shedding and price-broadcast-only demand response remain identically zero, while transactive microgrid co-governance sustains 0.0395 at n = 16 and 0.0198 at n = 20.

## Reproduce

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
