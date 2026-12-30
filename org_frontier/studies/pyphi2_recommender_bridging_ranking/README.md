# Recommender Echo Chambers vs Bridging-Based Ranking (n = 6 Exact + n = 16, 20 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`).

## Model Architecture

The 6-unit public-sphere recommender assigns units 0 and 1 to ranking algorithms, units 2 and 3 to cluster curators, and units 4 and 5 to two opposing user clusters. Three governance regimes are evaluated on the concordant state `(1, 1, 1, 1, 1, 1)` and the cross-cluster disagreement state `(1, 1, 1, 1, 1, 0)`.

1. `engagement_echo_chamber`: one-way algorithmic amplification locking each user cluster into its own echo silo with zero user-to-ranker feedback.
2. `chronological_unamplified`: weak passive chronological relay without cross-cluster bridging.
3. `bridging_based_ranking`: deliberative cross-cluster bridging rewarding mutual cross-checking across opposing user clusters, curators, and ranking algorithms.

## Main Results

### Part A: 6-Unit Exact Analysis (IIT_4_0_2023 and IIT_4_0_2026)

| Regime | phi_s (all-1) | phi_s (d=1) | maximal_complex (2023 / 2026) | macro winner 2026 (groups) | AC top-down / bottom-up (asym) | AC rnk->clu / clu->rnk |
|---|---:|---:|---|---|---|---:|
| `engagement_echo_chamber` | 0.0000 | 0.0000 | 1.0527 / 0.2067 `[0, 1]` | 0.2067 `[[0], [1]]` | 6.03 / 0.00 (+1.00) | 4.76 / 0.00 |
| `chronological_unamplified` | 0.0516 | 0.0000 | 0.2215 / 0.2215 `[5]` | 0.2215 `[[4]]` | 4.34 / 3.87 (+0.06) | 0.00 / 0.00 |
| `bridging_based_ranking` | 0.6247 | 0.2983 | 0.6247 / 0.6247 `[0..5]` | 1.1344 `[[0], [1], [2, 3], [4], [5]]` | 1.27 / 1.27 (+0.00) | 0.40 / 0.64 |

Engagement echo chambers produce zero whole-system micro integration, zero user-to-ranker actual causation (top-down asymmetry +1.00), and a ranker-only macro complex `[[0], [1]]`. Removing algorithmic amplification in the chronological baseline restores near-symmetric actual causation (asymmetry +0.06) and lifts micro integration to 0.0516, yet without cross-cluster bridging it collapses to zero under cross-cluster disagreement and leaves the winning macro complex isolated on a single user cluster (`[[4]]` at 0.2215). Bridging-based ranking raises micro integration to 0.6247 (12.1x chronological), preserves 0.2983 under cross-cluster disagreement, unifies both user clusters, curators, and rankers into a 6-unit maximal complex and a tier-respecting macro winner (1.1344 under IIT 4.0 2026; 1.2948 under IIT 4.0 2023), and achieves symmetric actual causation (asymmetry 0.00).

### Part B: Large-n Scaling (n = 16, 20, UPPER_BOUND, IIT_4_0_2026)

| n | Regime | phi_s (all-1) | certified (all-1) | phi_s (d=1) | certified (d=1) |
|---:|---|---:|---|---:|---|
| 16 | `engagement_echo_chamber` | 0.0000 | False | 0.0000 | False |
| 16 | `chronological_unamplified` | 0.0009 | False | 0.0000 | False |
| 16 | `bridging_based_ranking` | 0.0395 | False | 0.0000 | False |
| 20 | `engagement_echo_chamber` | 0.0000 | False | 0.0000 | False |
| 20 | `chronological_unamplified` | 0.0003 | False | 0.0000 | False |
| 20 | `bridging_based_ranking` | 0.0198 | False | 0.0000 | False |

At n = 16 and n = 20, engagement echo chambers remain identically zero, while bridging-based ranking maintains 44x to 66x the whole-system integration of an unamplified chronological feed (0.0395 vs 0.0009 at n = 16; 0.0198 vs 0.0003 at n = 20).

## Reproduce

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
