# Findings — Counterfactual Accountability and the Responsibility Gap

PyPhi 2.0 main 929093f0, IIT_4_0_2026. 24 systems: 8 canonical triads (oracy direct dyad W' = C, S' = S, C' = W; literacy moderator; AND, OR, XOR, MAJ, W_AND_NOT_C, NAND) × ε ∈ {0.01, 0.05, 0.15}. Exact minimal connectivity matrix. All 64 transitions weighted by π(x_t)·P(x_t+1 | x_t).

## Definitions
- Framework 1: CAUSE-direction links of pyphi.actual.account, with α summed by mechanism. RGI = Σ α(mechanisms of size ≥ 2) / Σ α(all mechanisms). Human-algorithm coalition share = (α(WS) + α(SC) + α(WSC)) / Σ α. Consensus-next: W_t+1 = C_t+1; disagreement-next: W_t+1 ≠ C_t+1.
- Framework 2 (Pearl do(i)): Δ_i = E_π mean over j ∈ {W, C} of |P(j' = 1 | x) − P(j' = 1 | flip x_i, hold the others)|, normalized over i.
- Framework 3 (Shapley): exact 3-player Shapley values with uniform marginalization over excluded nodes, for the human outcome ½(P(W' = 1) + P(C' = 1)) and for P(W' ≠ C'). Attribution = E_π|φ_i|, normalized.
- TRUE_MACRO strict / lenient follow the macro.complexes convention of Waves 111/120.

## IIT metrics, RGI and co-option
| Triad | ε | E_π[φ_s] | E_π[Φ] | TM strict | TM lenient | RGI | RGI consensus-next | RGI disagreement-next | H-A coalition share | effect-link RGI |
|---|---|---|---|---|---|---|---|---|---|---|
| oracy_ring | 0.01 | 0.0000 | 5.854 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| oracy_ring | 0.05 | 0.0000 | 5.278 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| oracy_ring | 0.15 | 0.0000 | 3.904 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| literacy_moderator | 0.01 | 0.0000 | 5.062 | 0.0% | 0.0% | 24.7% | 24.3% | 25.6% | 16.8% | 12.7% |
| literacy_moderator | 0.05 | 0.0000 | 4.586 | 0.0% | 0.0% | 24.8% | 24.2% | 25.9% | 17.1% | 12.9% |
| literacy_moderator | 0.15 | 0.0000 | 3.433 | 0.0% | 0.0% | 25.9% | 26.0% | 25.8% | 18.5% | 13.5% |
| AND | 0.01 | 0.0028 | 4.712 | 2.0% | 20.6% | 0.5% | 0.5% | 0.0% | 0.0% | 7.4% |
| AND | 0.05 | 0.0148 | 4.123 | 16.4% | 34.5% | 2.5% | 2.7% | 0.0% | 0.0% | 7.5% |
| AND | 0.15 | 0.0534 | 2.856 | 17.2% | 34.1% | 7.0% | 8.4% | 0.0% | 0.0% | 7.7% |
| OR | 0.01 | 0.0028 | 4.696 | 2.0% | 20.6% | 0.5% | 0.5% | 0.0% | 0.0% | 7.4% |
| OR | 0.05 | 0.0148 | 4.053 | 16.4% | 34.5% | 2.5% | 2.7% | 0.0% | 0.0% | 7.5% |
| OR | 0.15 | 0.0534 | 2.712 | 17.2% | 34.1% | 7.0% | 8.4% | 0.0% | 0.0% | 7.7% |
| XOR | 0.01 | 0.0426 | 2.851 | 98.0% | 98.0% | 0.5% | 0.5% | 0.0% | 0.0% | 33.3% |
| XOR | 0.05 | 0.2009 | 2.323 | 90.5% | 90.5% | 2.3% | 2.5% | 0.0% | 0.0% | 33.3% |
| XOR | 0.15 | 0.2351 | 1.385 | 0.0% | 0.0% | 6.6% | 8.0% | 0.0% | 0.0% | 33.3% |
| MAJ | 0.01 | 0.0109 | 16.264 | 2.0% | 2.0% | 14.6% | 14.7% | 10.9% | 14.2% | 22.2% |
| MAJ | 0.05 | 0.0555 | 13.602 | 9.5% | 9.5% | 16.0% | 16.4% | 10.5% | 14.0% | 21.5% |
| MAJ | 0.15 | 0.1758 | 8.380 | 0.0% | 0.0% | 19.7% | 21.6% | 10.2% | 14.2% | 20.0% |
| W_AND_NOT_C | 0.01 | 0.0000 | 1.252 | 99.0% | 99.0% | 0.6% | 0.6% | 0.0% | 0.0% | 0.4% |
| W_AND_NOT_C | 0.05 | 0.0000 | 1.233 | 95.2% | 95.2% | 2.8% | 2.9% | 0.0% | 0.0% | 1.8% |
| W_AND_NOT_C | 0.15 | 0.0000 | 1.007 | 66.4% | 66.4% | 7.2% | 8.6% | 0.0% | 0.0% | 4.4% |
| NAND | 0.01 | 0.0106 | 4.078 | 2.0% | 27.0% | 0.4% | 0.5% | 0.0% | 0.0% | 12.7% |
| NAND | 0.05 | 0.0486 | 3.415 | 32.1% | 56.9% | 2.2% | 2.4% | 0.0% | 0.0% | 12.6% |
| NAND | 0.15 | 0.1199 | 2.130 | 14.3% | 37.5% | 6.5% | 7.9% | 0.0% | 0.0% | 11.8% |

## Cause-link α shares by mechanism
| Triad | ε | {W} | {S} | {C} | {W,S} | {S,C} | {W,C} | {W,S,C} |
|---|---|---|---|---|---|---|---|---|
| oracy_ring | 0.01 | 33.3% | 33.3% | 33.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| oracy_ring | 0.05 | 33.3% | 33.3% | 33.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| oracy_ring | 0.15 | 33.3% | 33.3% | 33.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| literacy_moderator | 0.01 | 21.7% | 31.8% | 21.7% | 6.2% | 6.2% | 7.9% | 4.3% |
| literacy_moderator | 0.05 | 21.9% | 31.4% | 21.9% | 6.3% | 6.3% | 7.7% | 4.5% |
| literacy_moderator | 0.15 | 22.2% | 29.7% | 22.2% | 6.7% | 6.7% | 7.4% | 5.2% |
| AND | 0.01 | 35.4% | 28.6% | 35.4% | 0.0% | 0.0% | 0.5% | 0.0% |
| AND | 0.05 | 34.8% | 27.9% | 34.8% | 0.0% | 0.0% | 2.5% | 0.0% |
| AND | 0.15 | 33.0% | 26.9% | 33.0% | 0.0% | 0.0% | 7.0% | 0.0% |
| OR | 0.01 | 35.4% | 28.6% | 35.4% | 0.0% | 0.0% | 0.5% | 0.0% |
| OR | 0.05 | 34.8% | 27.9% | 34.8% | 0.0% | 0.0% | 2.5% | 0.0% |
| OR | 0.15 | 33.0% | 26.9% | 33.0% | 0.0% | 0.0% | 7.0% | 0.0% |
| XOR | 0.01 | 33.2% | 33.2% | 33.2% | 0.0% | 0.0% | 0.5% | 0.0% |
| XOR | 0.05 | 32.6% | 32.6% | 32.6% | 0.0% | 0.0% | 2.3% | 0.0% |
| XOR | 0.15 | 31.1% | 31.1% | 31.1% | 0.0% | 0.0% | 6.6% | 0.0% |
| MAJ | 0.01 | 28.4% | 28.5% | 28.4% | 7.0% | 7.0% | 0.4% | 0.3% |
| MAJ | 0.05 | 27.9% | 28.2% | 27.9% | 6.4% | 6.4% | 2.0% | 1.3% |
| MAJ | 0.15 | 26.3% | 27.6% | 26.3% | 5.7% | 5.7% | 5.6% | 2.8% |
| W_AND_NOT_C | 0.01 | 40.7% | 18.0% | 40.7% | 0.0% | 0.0% | 0.6% | 0.0% |
| W_AND_NOT_C | 0.05 | 38.3% | 20.6% | 38.3% | 0.0% | 0.0% | 2.8% | 0.0% |
| W_AND_NOT_C | 0.15 | 34.2% | 24.5% | 34.2% | 0.0% | 0.0% | 7.2% | 0.0% |
| NAND | 0.01 | 31.2% | 37.2% | 31.2% | 0.0% | 0.0% | 0.4% | 0.0% |
| NAND | 0.05 | 31.1% | 35.5% | 31.1% | 0.0% | 0.0% | 2.2% | 0.0% |
| NAND | 0.15 | 30.7% | 32.0% | 30.7% | 0.0% | 0.0% | 6.5% | 0.0% |

## Three-framework attribution
| Triad | ε | actual singleton W/S/C | Pearl W/S/C | Shapley human outcome W/S/C | Shapley disagreement W/S/C |
|---|---|---|---|---|---|
| oracy_ring | 0.01 | 0.333/0.333/0.333 | 0.500/0.000/0.500 | 0.500/0.000/0.500 | 0.500/0.000/0.500 |
| oracy_ring | 0.05 | 0.333/0.333/0.333 | 0.500/0.000/0.500 | 0.500/0.000/0.500 | 0.500/0.000/0.500 |
| oracy_ring | 0.15 | 0.333/0.333/0.333 | 0.500/0.000/0.500 | 0.500/0.000/0.500 | 0.500/0.000/0.500 |
| literacy_moderator | 0.01 | 0.289/0.423/0.289 | 0.371/0.259/0.371 | 0.299/0.403/0.299 | 0.276/0.447/0.276 |
| literacy_moderator | 0.05 | 0.292/0.417/0.292 | 0.355/0.291/0.355 | 0.293/0.414/0.293 | 0.272/0.457/0.272 |
| literacy_moderator | 0.15 | 0.300/0.401/0.300 | 0.321/0.359/0.321 | 0.281/0.438/0.281 | 0.262/0.476/0.262 |
| AND | 0.01 | 0.356/0.288/0.356 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| AND | 0.05 | 0.357/0.287/0.357 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| AND | 0.15 | 0.355/0.290/0.355 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| OR | 0.01 | 0.356/0.288/0.356 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| OR | 0.05 | 0.357/0.287/0.357 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| OR | 0.15 | 0.355/0.290/0.355 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| XOR | 0.01 | 0.333/0.333/0.333 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| XOR | 0.05 | 0.333/0.333/0.333 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| XOR | 0.15 | 0.333/0.333/0.333 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| MAJ | 0.01 | 0.333/0.334/0.333 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| MAJ | 0.05 | 0.332/0.336/0.332 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| MAJ | 0.15 | 0.328/0.344/0.328 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| W_AND_NOT_C | 0.01 | 0.410/0.181/0.410 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| W_AND_NOT_C | 0.05 | 0.394/0.212/0.394 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| W_AND_NOT_C | 0.15 | 0.368/0.264/0.368 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| NAND | 0.01 | 0.313/0.374/0.313 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| NAND | 0.05 | 0.318/0.363/0.318 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |
| NAND | 0.15 | 0.329/0.342/0.329 | 0.000/1.000/0.000 | 0.000/1.000/0.000 | 0.000/0.000/0.000 |

## Correlations across 24 systems
| Comparison | Spearman | Pearson |
|---|---|---|
| TM_strict_vs_RGI | -0.1321 | -0.3478 |
| TM_lenient_vs_RGI | -0.2078 | -0.4644 |
| phi_s_vs_RGI | 0.1562 | 0.0491 |
| Phi_vs_RGI | 0.0361 | 0.3673 |
| TM_strict_vs_human_algorithm_coalition_share | -0.4977 | -0.3669 |
| agreement_actualSingleton_vs_pearl_W | -0.3841 | -0.4563 |
| agreement_actualSingleton_vs_shapley_W | -0.3841 | -0.4102 |
| agreement_pearl_vs_shapley_W | 1.0 | 0.9954 |
| agreement_pearl_vs_shapleyDisagreement_W | 1.0 | 0.9913 |
| agreement_actualSingleton_vs_pearl_S | -0.3841 | -0.4563 |
| agreement_actualSingleton_vs_shapley_S | -0.3841 | -0.4102 |
| agreement_pearl_vs_shapley_S | 1.0 | 0.9954 |
| agreement_pearl_vs_shapleyDisagreement_S | -0.5337 | -0.487 |
| agreement_actualSingleton_vs_pearl_C | -0.3841 | -0.4563 |
| agreement_actualSingleton_vs_shapley_C | -0.3841 | -0.4102 |
| agreement_pearl_vs_shapley_C | 1.0 | 0.9954 |
| agreement_pearl_vs_shapleyDisagreement_C | 1.0 | 0.9913 |

## Findings
1. TRUE_MACRO does not widen the responsibility gap. Spearman(TRUE_MACRO strict, RGI) = -0.1321 and Pearson = -0.3478; lenient: -0.2078 / -0.4644. The highest RGIs belong to systems with no TRUE_MACRO: literacy (24.7–25.9%) and MAJ at ε = 0.15 (19.7%, TRUE_MACRO 0%). The most co-opted gates, XOR and W_AND_NOT_C, have RGI of only 0.5–7.2%.
2. Cause-side accountability in the algorithmic gates stays with individuals. In AND, OR, XOR, W_AND_NOT_C and NAND the only multi-agent cause is the human pair {W, C}, which accounts for 0.4–7.2%, and the human-algorithm coalition share is 0. Only literacy and MAJ carry human-algorithm coalition causes ({W,S}, {S,C}, {W,S,C}), at 14.0–18.5%.
3. RGI rises with noise in every mediator gate (for example AND 0.5% → 2.5% → 7.0%), so coalition accountability grows as the dynamics become noisier, not as co-option grows.
4. Outcome type: in the mediator gates, disagreement-next transitions have RGI = 0, and all coalition cause α sits in consensus-next transitions. Literacy is the exception, with disagreement RGI about 25.6%.
5. Framework agreement:
   - Pearl and Shapley (human outcome) agree closely: Spearman 1.0, Pearson 0.995.
   - Both sharply disagree with IIT actual causation: Spearman −0.384.
   - In every mediator gate, Pearl and Shapley assign 100% of human-outcome attribution to the mediator S, because W' and C' copy S. Actual causation instead spreads singleton cause α across W, S and C (for example AND at ε = 0.05: 34.8% / 27.9% / 34.8%).
   - In oracy, Pearl and Shapley give S 0%, while actual causation gives S 33.3%.
   - The Shapley values for the disagreement outcome are identically zero in the mediator gates, because W' = C' = S makes P(W' ≠ C') constant across states.

## PyPhi 2.0 audit: cm over-specification and actual.account
actual.account was recomputed on all 24 systems with cm = ones(3, 3) instead of the exact minimal cm. The minimal cms are sparse (3–6 edges), so the test is not vacuous. The maximum absolute difference in RGI, total cause α and mechanism shares is 0. Over-specifying cm does not change actual.account on these systems, unlike the Φ-structure effect in Wave 107. No new PyPhi 2.0 bug was found, and no reproducer was written.
