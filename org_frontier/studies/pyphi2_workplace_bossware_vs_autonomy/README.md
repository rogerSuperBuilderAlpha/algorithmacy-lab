# Workplace Bossware Surveillance vs Autonomous Team Governance (n = 6 Exact + n = 16, 20 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`).

## Model Architecture

The 6-unit workplace assigns units 0 and 1 to executive and HR-analytics controllers, units 2 and 3 to middle managers and telemetry dashboards, and units 4 and 5 to workers. Three governance regimes are evaluated on the aligned state `(1, 1, 1, 1, 1, 1)` and the single-worker dissent state `(1, 1, 1, 1, 1, 0)`.

1. `invasive_bossware_lockin`: continuous surveillance and automated disciplinary triggers with zero upward worker voice.
2. `kpi_dashboard_management`: downward KPI metrics paired with nominal upward reporting filtered and attenuated at middle management, with zero direct worker-to-executive channel.
3. `codetermined_autonomous_team`: reciprocal worker, manager, and executive deliberative cross-review.

## Main Results

### Part A: 6-Unit Exact Analysis (IIT_4_0_2023 and IIT_4_0_2026)

| Regime | phi_s (all-1) | phi_s (d=1) | maximal_complex (2023 / 2026) | macro winner 2026 (groups) | AC top-down / bottom-up (asym) | AC exec->wrk / wrk->exec |
|---|---:|---:|---|---|---|---:|
| `invasive_bossware_lockin` | 0.0000 | 0.0000 | 1.0527 / 0.2067 `[0, 1]` | 0.2067 `[[0], [1]]` | 6.20 / 0.00 (+1.00) | 2.89 / 0.00 |
| `kpi_dashboard_management` | 0.0181 | 0.0000 | 0.4130 / 0.1877 `[0, 1]` | 0.2584 `[[0, 1]]` | 6.16 / 2.49 (+0.42) | 2.74 / 0.00 |
| `codetermined_autonomous_team` | 0.6247 | 0.2983 | 0.6247 / 0.6247 `[0..5]` | 1.1344 `[[0], [1], [2, 3], [4], [5]]` | 1.27 / 1.27 (+0.00) | 0.40 / 0.64 |

Invasive bossware lock-in produces zero whole-system micro integration, zero bottom-up actual causation (asymmetry +1.00), and executive-only macro capture `[[0], [1]]`. Filtering nominal upward reporting through middle-management KPI dashboards raises micro integration modestly to 0.0181, yet collapses to zero under single-worker dissent, leaves direct worker-to-executive actual causation at zero, and keeps macro exclusion captured strictly by the executive tier `[[0, 1]]`. Co-determined autonomous team governance raises micro integration to 0.6247 (34.5x KPI dashboard management), retains 0.2983 under single-worker dissent, makes all six units the maximal complex, unifies all three tiers in a tier-respecting 6-unit macro winner (1.1344 under IIT 4.0 2026; 1.2948 under IIT 4.0 2023), and restores symmetric actual causation (asymmetry 0.00).

### Part B: Large-n Scaling (n = 16, 20, UPPER_BOUND, IIT_4_0_2026)

| n | Regime | phi_s (all-1) | certified (all-1) | phi_s (d=1) | certified (d=1) |
|---:|---|---:|---|---:|---|
| 16 | `invasive_bossware_lockin` | 0.0000 | False | 0.0000 | False |
| 16 | `kpi_dashboard_management` | 0.0011 | False | 0.0000 | False |
| 16 | `codetermined_autonomous_team` | 0.0395 | False | 0.0000 | False |
| 20 | `invasive_bossware_lockin` | 0.0000 | False | 0.0000 | False |
| 20 | `kpi_dashboard_management` | 0.0003 | False | 0.0000 | False |
| 20 | `codetermined_autonomous_team` | 0.0198 | False | 0.0000 | False |

At n = 16 and n = 20, invasive bossware lock-in stays identically zero, while co-determined autonomous team governance holds 36x to 66x the whole-system integration of KPI dashboard management (0.0395 vs 0.0011 at n = 16; 0.0198 vs 0.0003 at n = 20).

## Reproduce

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
