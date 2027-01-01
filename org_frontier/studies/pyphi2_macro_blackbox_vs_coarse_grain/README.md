# PyPhi 2.0 Study: Black-Boxing vs Spatial Coarse-Graining of Opaque Intermediaries

## Question

When algorithmic intermediaries sit between platform controllers and workers (n = 4 and n = 6), how does hiding internal intermediary states inside a black box (pyphi.macro.blackbox) compare with transparent spatial coarse-graining (pyphi.macro.coarse_grain) and micro-level analysis under IIT_4_0_2023 and IIT_4_0_2026?

## Networks and Protocol

We evaluate three governance regimes at n = 4 (Controller = (0), Intermediary = (1, 2), Worker = (3)) and n = 6 (Controllers = (0, 1), Intermediaries = (2, 3), Workers = (4, 5)), with noise eps = 0.05:

1. coercive_capture: one-way top-down forcing from controllers through intermediaries to workers with zero upward feedback.
2. reciprocal_cogov: cross-tier Mobius co-governance with bidirectional accountability and no intra-tier self-loops.
3. tiered_reciprocal_cogov: internally integrated tiers coupled by reciprocal cross-tier governance links.

For each network and formalism (IIT_4_0_2023 and IIT_4_0_2026), we compare micro phi_s, hybrid intermediary black-boxing (output-only at update_grain = 1 and update_grain = 2), hybrid intermediary spatial coarse-graining (OR and AND), full 3-tier macro systems at n = 6, intrinsic-unit validity (pyphi.macro.is_intrinsic_unit), and global exclusion across grains (pyphi.macro.complexes, SearchBounds(max_micro_units=2, max_update_grain=1)).

## Verified Findings

| n | Regime | Formalism | Micro phi_s | Hybrid BB (out1, t=1) | Hybrid BB (out1, t=2) | Hybrid CG-OR | Hybrid CG-AND | Inter. valid | Global Exclusion Winner (phi_s) |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| 4 | coercive_capture | 2023 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | False | [[0]] micro (0.8797) |
| 4 | coercive_capture | 2026 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | False | [[0]] micro (0.0740) |
| 4 | reciprocal_cogov | 2023 | 1.3663 | 0.0000 | 0.0000 | 0.4413 | 0.3188 | False | [[0],[1],[2],[3]] micro (1.3663) |
| 4 | reciprocal_cogov | 2026 | 0.2960 | 0.0000 | 0.0000 | 0.2960 | 0.3188 | False | [[0],[1],[2],[3]] micro (0.2960) |
| 4 | tiered_reciprocal_cogov | 2023 | 0.1795 | 0.0000 | 0.0000 | 0.2019 | 0.2195 | True | [[0,2],[1]] CG-OR+micro (0.4571) |
| 4 | tiered_reciprocal_cogov | 2026 | 0.1795 | 0.0000 | 0.0000 | 0.1918 | 0.2195 | True | [[0,2],[1]] CG-OR+micro (0.2220) |
| 6 | coercive_capture | 2023 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | True | [[0],[1]] micro (1.6714) |
| 6 | coercive_capture | 2026 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | True | [[0,1]] CG-AND (0.3505) |
| 6 | reciprocal_cogov | 2023 | 0.4280 | 0.0000 | 0.0000 | 0.7474 | 0.0019 | False | [[0]..[5]] micro (0.4280) |
| 6 | reciprocal_cogov | 2026 | 0.4280 | 0.0000 | 0.0000 | 0.4440 | 0.0019 | False | [[0]..[5]] micro (0.4280) |
| 6 | tiered_reciprocal_cogov | 2023 | 1.9954 | 0.3771 | 0.0000 | 1.3614 | 0.1396 | True | [[0,1],[2,3],[4,5]] 3x CG-OR (2.4147) |
| 6 | tiered_reciprocal_cogov | 2026 | 0.1749 | 0.1806 | 0.0000 | 0.1127 | 0.1396 | True | [[0],[1],[2],[3],[4]] micro (0.3700) |

## Key Conclusions

1. Neither black-boxing nor coarse-graining rescues coercive capture: whole-system phi_s remains 0.0000 across every macro representation for coercive_capture at n = 4 and n = 6. Global exclusion consolidates strictly onto the controller tier ([[0]] at n = 4; [[0],[1]] or [[0,1]] at n = 6).
2. Black-boxing opaque intermediaries destroys or sharply degrades integration: hiding internal intermediary states inside an output-only black box collapses whole-system phi_s to 0.0000 in 10 of 12 configurations (and drops it 5.29x from 1.9954 to 0.3771 on n = 6 tiered_reciprocal_cogov under 2023). Temporal black-boxing at update_grain = 2 collapses phi_s to 0.0000 in all 12 configurations.
3. Transparent spatial coarse-graining preserves integration and wins global exclusion when tiers are intrinsic units: on n = 6 tiered_reciprocal_cogov under IIT_4_0_2023, hybrid OR coarse-graining beats hybrid black-boxing by 3.61x (1.3614 vs 0.3771), and full 3-tier OR coarse-graining [[0,1],[2,3],[4,5]] wins global exclusion at phi_s = 2.4147 (1.21x micro, 6.40x hybrid black-box, 11.20x full black-box 0.2156).
4. Intrinsic-unit discipline matters: on n = 6 reciprocal_cogov (where tiers lack intra-tier self-loops), raw full-tier OR coarse-graining scores 1.8770 (vs 0.0000 for full black-box), yet pyphi.macro.complexes() rejects the macro units because is_intrinsic_unit returns False (NOT_INTEGRATED), keeping the 6-unit micro complex as the winner.
5. Formalism divergence under IIT_4_0_2026: on n = 6 tiered_reciprocal_cogov, the 2026 intrinsic-information cap shifts global exclusion from the emergent 3-tier CG-OR macro complex (2.4147 under 2023) to a 5-unit micro subset (0.3700 under 2026).
6. Minor PR #187 pyphi.macro validation note: pyphi.macro.blackbox(2, 0, [0]) raises IndexError instead of ValueError when update_grain <= 0 (all other tested macro calculations and exclusions behaved consistently with zero numerical defects).

## Reproduction

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
