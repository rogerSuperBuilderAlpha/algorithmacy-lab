# Financial Clearinghouse and Algorithmic Trading Contagion (n = 6 Exact + n = 16, 20, 24 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`).

## Model Architecture

The 6-unit market infrastructure assigns units 0 and 1 to clearinghouse and exchange engines (matching and margin collateral), units 2 and 3 to algorithmic market-makers, and units 4 and 5 to institutional participants. Four governance regimes are evaluated on the calm unanimous state `(1, 1, 1, 1, 1, 1)` and the single-participant flash-crash shock state `(1, 1, 1, 1, 1, 0)`.

1. `opaque_margin_cascade`: one-way forced liquidation cascade from clearinghouse engines through market-makers to institutional participants with zero upward feedback.
2. `hft_herd_momentum`: conformist momentum alignment across all three tiers that integrates during calm consensus and shatters under a single-participant shock.
3. `circuit_breaker_decoupled`: halted cross-tier feedback during stress, leaving each tier coupled only internally.
4. `multilateral_risk_clearing`: reciprocal deliberative cross-checking across clearinghouse engines, market-makers, and institutional participants.

## Main Results

### Part A: 6-Unit Exact Analysis (IIT_4_0_2023 and IIT_4_0_2026)

| Regime | phi_s (all-1) | phi_s (d=1) | maximal_complex (2023 / 2026) | macro winner 2026 (groups) | AC top-down / bottom-up (asym) | AC ch->part / part->ch |
|---|---:|---:|---|---|---|---:|
| `opaque_margin_cascade` | 0.0000 | 0.0000 | 1.0527 `[0, 1]` / 0.2067 `[0, 1]` | 0.2067 `[[0], [1]]` | 6.20 / 0.00 (+1.00) | 2.89 / 0.00 |
| `hft_herd_momentum` | 0.0751 | 0.0000 | 0.1753 `[0, 1]` / 0.1703 `[0, 1, 2, 5]` | 0.5304 `[[0, 2], [1, 5]]` | 5.51 / 3.55 (+0.22) | 2.00 / 1.33 |
| `circuit_breaker_decoupled` | 0.0000 | 0.0000 | 0.9061 `[0, 1]` / 0.3662 `[4, 5]` | 0.3662 `[[4], [5]]` | 0.00 / 0.00 (+0.00) | 0.00 / 0.00 |
| `multilateral_risk_clearing` | 0.6247 | 0.2983 | 0.6247 `[0..5]` / 0.6247 `[0..5]` | 1.1344 `[[0], [1], [2, 3], [4], [5]]` | 1.27 / 1.27 (+0.00) | 0.40 / 0.64 |

Opaque margin cascades and circuit-breaker decoupling both yield zero whole-system micro integration, yet actual causation separates them cleanly: opaque margin cascades drive 6.20 bits of one-way top-down actual causation (asymmetry +1.00) with clearinghouse-only macro capture, while halted circuit-breaker decoupling drops cross-tier actual causation to 0.00 in both directions and fragments the maximal complex onto a single isolated tier. Conformist HFT momentum herding produces 0.0751 micro integration in calm consensus and pulls participant unit 5 into the macro winner, yet collapses to 0.0000 under a single-participant flash-crash shock. Multilateral risk clearing raises micro integration to 0.6247 (8.3x HFT momentum), retains 0.2983 under a single-participant shock, unifies all six units in both maximal complex and tier-respecting macro winner (1.1344 under IIT 4.0 2026; 1.2948 under IIT 4.0 2023), and restores symmetric actual causation (asymmetry 0.00).

### Part B: Large-n Scaling (n = 16, 20, 24, UPPER_BOUND, IIT_4_0_2026)

| n | Regime | phi_s (all-1) | certified (all-1) | phi_s (d=1) | certified (d=1) |
|---:|---|---:|---|---:|---|
| 16 | `opaque_margin_cascade` | 0.0000 | False | 0.0000 | False |
| 16 | `hft_herd_momentum` | 0.0015 | False | 0.0000 | False |
| 16 | `circuit_breaker_decoupled` | 0.0000 | False | 0.0000 | False |
| 16 | `multilateral_risk_clearing` | 0.0395 | False | 0.0000 | False |
| 20 | `opaque_margin_cascade` | 0.0000 | False | 0.0000 | False |
| 20 | `hft_herd_momentum` | 0.0004 | False | 0.0000 | False |
| 20 | `circuit_breaker_decoupled` | 0.0000 | False | 0.0000 | False |
| 20 | `multilateral_risk_clearing` | 0.0198 | False | 0.0000 | False |
| 24 | `opaque_margin_cascade` | 0.0000 | False | 0.0000 | False |
| 24 | `hft_herd_momentum` | 0.0001 | True | 0.0000 | True |
| 24 | `circuit_breaker_decoupled` | 0.0000 | False | 0.0000 | False |
| 24 | `multilateral_risk_clearing` | 0.0099 | True | 0.0000 | True |

Across n = 16, 20, and 24, opaque margin cascades and circuit-breaker decoupling remain identically zero, while multilateral risk clearing sustains 26x to 99x the integration of HFT momentum herding (0.0099 vs 0.0001 at n = 24, both certified with `specified_state_certified = True`).

## Reproduce

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
