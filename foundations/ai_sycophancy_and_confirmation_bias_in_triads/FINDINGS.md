# Findings — AI Sycophancy and Confirmation Bias in Triads

PyPhi 2.0 main 929093f0, IIT_4_0_2026, ε = 0.05, nodes (W, S, C). 90 systems: 3 regimes × s ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0} × 5 gates, each evaluated with the minimal cm and again with cm = ones.

## Definitions
- noise: (1 - eps) p + eps (1 - p) per node, eps = 0.05
- baseline: s = 0: p_W = 0.5 C + 0.5 S, p_C = 0.5 W + 0.5 S, p_S = g(W, S, C)
- single_user_sycophancy: p_S = (1 - s) g + s W; humans unchanged
- consensus_sycophancy: p_S = (1 - s) g + s (0.5 W + 0.5 C); humans unchanged
- mutual_flattery_echo_chamber: p_W = (0.5 - 0.5 s) C + (0.5 + 0.5 s) S; p_C = (0.5 - 0.5 s) W + (0.5 + 0.5 s) S; p_S = (1 - s) g + s (0.5 W + 0.5 C)
- complex: highest-phi complex among Substrate.complexes(state, formalism=IIT_4_0_2026) with phi > 1e-12; EMPTY if none
- complex_frequencies: stationary mass of each main-complex node set
- actual_shares: stationary-weighted actual.account over full transitions, alpha split equally over mechanism nodes
- cm: exact minimal connectivity inferred from the TPM; audit repeats every system with cm = ones

## Baseline check
All three regimes are identical at s = 0 for every gate: True.

## Headline findings
1. **Single-user sycophancy shifts causal share toward the favoured human W, but raises the AI's share slightly.** At s = 1 all five gates become the same system: α_W = 0.394, α_S = 0.350, α_C = 0.256. For AND/OR, α_S rises from 0.319 to 0.350; for XOR/XNOR it falls from 0.366 to 0.350; for MAJORITY it falls from 0.391 to 0.350. The human-only complex {W, C} does not take over: its frequency ends at 34.0%, while {W, S, C} ends at 58.2%. XOR/XNOR reach a peak {W, C} frequency of 63.1% at s = 0.6.
2. **Consensus sycophancy equalizes the three shares.** At s = 1, α_W = α_S = α_C = 0.3333. E_π[φ_s] rises for AND/OR (0.1199 → 0.1414) and for XOR/XNOR (0.0872 → 0.1414). The {W, S, C} complex stays dominant (63.7% at s = 1); {W, C} ends at 12.1%.
3. **Mutual flattery builds an echo chamber around the AI.** At s = 1, α_S rises to 0.454 and α_H falls to 0.546. The human-only complex {W, C} drops to 0% for every gate (from s = 0.6 for AND/OR and MAJORITY, from s = 0.8 for XOR/XNOR). The full {W, S, C} complex reaches 90.5%, and P(W = C) rises to 0.905. E_π[φ_s] ends at 0.1672 for all gates.
4. **Integration φ_s is not a reliable marker of sycophancy.** It stays near 0.12 for AND/OR/MAJORITY under single-user sycophancy, rises under consensus sycophancy, and rises to 0.167 under mutual flattery. What separates the regimes is who holds causal share and whether the human dyad {W, C} survives as a complex.

## E_π[φ_s]
| Regime | Gate | s=0.0 | s=0.2 | s=0.4 | s=0.6 | s=0.8 | s=1.0 |
|---|---|---|---|---|---|---|---|
| single_user_sycophancy | AND | 0.1199 | 0.1218 | 0.1235 | 0.1247 | 0.1253 | 0.1210 |
| single_user_sycophancy | OR | 0.1199 | 0.1218 | 0.1235 | 0.1247 | 0.1253 | 0.1210 |
| single_user_sycophancy | XOR | 0.0872 | 0.0866 | 0.0850 | 0.0823 | 0.0958 | 0.1210 |
| single_user_sycophancy | XNOR | 0.0872 | 0.0866 | 0.0850 | 0.0823 | 0.0958 | 0.1210 |
| single_user_sycophancy | MAJORITY | 0.1230 | 0.1249 | 0.1262 | 0.1265 | 0.1251 | 0.1210 |
| consensus_sycophancy | AND | 0.1199 | 0.1401 | 0.1481 | 0.1445 | 0.1422 | 0.1414 |
| consensus_sycophancy | OR | 0.1199 | 0.1401 | 0.1481 | 0.1445 | 0.1422 | 0.1414 |
| consensus_sycophancy | XOR | 0.0872 | 0.0869 | 0.0864 | 0.0978 | 0.1321 | 0.1414 |
| consensus_sycophancy | XNOR | 0.0872 | 0.0869 | 0.0864 | 0.0978 | 0.1321 | 0.1414 |
| consensus_sycophancy | MAJORITY | 0.1230 | 0.1475 | 0.1562 | 0.1516 | 0.1467 | 0.1414 |
| mutual_flattery_echo_chamber | AND | 0.1199 | 0.1192 | 0.1130 | 0.1153 | 0.1432 | 0.1672 |
| mutual_flattery_echo_chamber | OR | 0.1199 | 0.1192 | 0.1130 | 0.1153 | 0.1432 | 0.1672 |
| mutual_flattery_echo_chamber | XOR | 0.0872 | 0.1021 | 0.1245 | 0.1230 | 0.1215 | 0.1672 |
| mutual_flattery_echo_chamber | XNOR | 0.0872 | 0.1021 | 0.1245 | 0.1230 | 0.1215 | 0.1672 |
| mutual_flattery_echo_chamber | MAJORITY | 0.1230 | 0.1297 | 0.1334 | 0.1438 | 0.1534 | 0.1672 |

## E_π[Φ]
| Regime | Gate | s=0.0 | s=0.2 | s=0.4 | s=0.6 | s=0.8 | s=1.0 |
|---|---|---|---|---|---|---|---|
| single_user_sycophancy | AND | 5.7328 | 5.9839 | 6.3473 | 5.7927 | 5.0213 | 4.0191 |
| single_user_sycophancy | OR | 5.6505 | 5.7932 | 6.2080 | 5.7527 | 5.0004 | 4.0191 |
| single_user_sycophancy | XOR | 8.2036 | 7.8329 | 6.3750 | 5.3993 | 4.5012 | 4.0191 |
| single_user_sycophancy | XNOR | 8.1363 | 7.8488 | 6.4752 | 5.2969 | 4.4975 | 4.0191 |
| single_user_sycophancy | MAJORITY | 20.3878 | 13.4915 | 12.2734 | 10.0331 | 6.0128 | 4.0191 |
| consensus_sycophancy | AND | 5.7328 | 6.3866 | 6.6886 | 6.9999 | 7.3078 | 7.7904 |
| consensus_sycophancy | OR | 5.6505 | 6.3482 | 6.6956 | 7.0523 | 7.4006 | 7.7904 |
| consensus_sycophancy | XOR | 8.2036 | 7.9678 | 7.4578 | 7.4364 | 6.5637 | 7.7904 |
| consensus_sycophancy | XNOR | 8.1363 | 7.9839 | 7.4714 | 7.5884 | 6.7107 | 7.7904 |
| consensus_sycophancy | MAJORITY | 20.3878 | 14.7401 | 14.7948 | 13.3805 | 7.9136 | 7.7904 |
| mutual_flattery_echo_chamber | AND | 5.7328 | 5.7945 | 5.5950 | 4.7956 | 4.5376 | 4.3884 |
| mutual_flattery_echo_chamber | OR | 5.6505 | 5.6464 | 5.4440 | 4.7956 | 4.5376 | 4.3884 |
| mutual_flattery_echo_chamber | XOR | 8.2036 | 6.7427 | 5.4849 | 4.2549 | 4.3692 | 4.3884 |
| mutual_flattery_echo_chamber | XNOR | 8.1363 | 6.8665 | 5.5522 | 4.2864 | 4.3692 | 4.3884 |
| mutual_flattery_echo_chamber | MAJORITY | 20.3878 | 14.3363 | 10.9025 | 7.0182 | 5.5061 | 4.3884 |

## Causal shares α_W/α_S/α_C
| Regime | Gate | s=0.0 | s=0.2 | s=0.4 | s=0.6 | s=0.8 | s=1.0 |
|---|---|---|---|---|---|---|---|
| single_user_sycophancy | AND | 0.340/0.319/0.340 | 0.348/0.327/0.326 | 0.357/0.333/0.309 | 0.369/0.339/0.292 | 0.381/0.344/0.274 | 0.394/0.350/0.256 |
| single_user_sycophancy | OR | 0.340/0.319/0.340 | 0.348/0.327/0.326 | 0.357/0.333/0.309 | 0.369/0.339/0.292 | 0.381/0.344/0.274 | 0.394/0.350/0.256 |
| single_user_sycophancy | XOR | 0.317/0.366/0.317 | 0.334/0.359/0.307 | 0.351/0.351/0.297 | 0.369/0.346/0.285 | 0.383/0.347/0.271 | 0.394/0.350/0.256 |
| single_user_sycophancy | XNOR | 0.317/0.366/0.317 | 0.334/0.359/0.307 | 0.351/0.351/0.297 | 0.369/0.346/0.285 | 0.383/0.347/0.271 | 0.394/0.350/0.256 |
| single_user_sycophancy | MAJORITY | 0.304/0.391/0.304 | 0.319/0.384/0.296 | 0.335/0.376/0.288 | 0.352/0.367/0.280 | 0.372/0.358/0.270 | 0.394/0.350/0.256 |
| consensus_sycophancy | AND | 0.340/0.319/0.340 | 0.338/0.324/0.338 | 0.336/0.327/0.336 | 0.335/0.330/0.335 | 0.334/0.332/0.334 | 0.333/0.333/0.333 |
| consensus_sycophancy | OR | 0.340/0.319/0.340 | 0.338/0.324/0.338 | 0.336/0.327/0.336 | 0.335/0.330/0.335 | 0.334/0.332/0.334 | 0.333/0.333/0.333 |
| consensus_sycophancy | XOR | 0.317/0.366/0.317 | 0.322/0.355/0.322 | 0.328/0.343/0.328 | 0.334/0.332/0.334 | 0.335/0.329/0.335 | 0.333/0.333/0.333 |
| consensus_sycophancy | XNOR | 0.317/0.366/0.317 | 0.322/0.355/0.322 | 0.328/0.343/0.328 | 0.334/0.332/0.334 | 0.335/0.329/0.335 | 0.333/0.333/0.333 |
| consensus_sycophancy | MAJORITY | 0.304/0.391/0.304 | 0.310/0.381/0.310 | 0.315/0.370/0.315 | 0.321/0.358/0.321 | 0.327/0.346/0.327 | 0.333/0.333/0.333 |
| mutual_flattery_echo_chamber | AND | 0.340/0.319/0.340 | 0.326/0.347/0.326 | 0.313/0.373/0.313 | 0.300/0.400/0.300 | 0.286/0.429/0.286 | 0.273/0.454/0.273 |
| mutual_flattery_echo_chamber | OR | 0.340/0.319/0.340 | 0.326/0.347/0.326 | 0.313/0.373/0.313 | 0.300/0.400/0.300 | 0.286/0.429/0.286 | 0.273/0.454/0.273 |
| mutual_flattery_echo_chamber | XOR | 0.317/0.366/0.317 | 0.312/0.377/0.312 | 0.304/0.391/0.304 | 0.295/0.410/0.295 | 0.283/0.433/0.283 | 0.273/0.454/0.273 |
| mutual_flattery_echo_chamber | XNOR | 0.317/0.366/0.317 | 0.312/0.377/0.312 | 0.304/0.391/0.304 | 0.295/0.410/0.295 | 0.283/0.433/0.283 | 0.273/0.454/0.273 |
| mutual_flattery_echo_chamber | MAJORITY | 0.304/0.391/0.304 | 0.301/0.399/0.301 | 0.296/0.409/0.296 | 0.289/0.422/0.289 | 0.281/0.438/0.281 | 0.273/0.454/0.273 |

## α_H = α_W + α_C
| Regime | Gate | s=0.0 | s=0.2 | s=0.4 | s=0.6 | s=0.8 | s=1.0 |
|---|---|---|---|---|---|---|---|
| single_user_sycophancy | AND | 0.6808 | 0.6732 | 0.6665 | 0.6611 | 0.6555 | 0.6497 |
| single_user_sycophancy | OR | 0.6808 | 0.6732 | 0.6665 | 0.6611 | 0.6555 | 0.6497 |
| single_user_sycophancy | XOR | 0.6345 | 0.6409 | 0.6488 | 0.6539 | 0.6532 | 0.6497 |
| single_user_sycophancy | XNOR | 0.6345 | 0.6409 | 0.6488 | 0.6539 | 0.6532 | 0.6497 |
| single_user_sycophancy | MAJORITY | 0.6088 | 0.6159 | 0.6236 | 0.6325 | 0.6415 | 0.6497 |
| consensus_sycophancy | AND | 0.6808 | 0.6764 | 0.6727 | 0.6699 | 0.6678 | 0.6667 |
| consensus_sycophancy | OR | 0.6808 | 0.6764 | 0.6727 | 0.6699 | 0.6678 | 0.6667 |
| consensus_sycophancy | XOR | 0.6345 | 0.6449 | 0.6568 | 0.6676 | 0.6707 | 0.6667 |
| consensus_sycophancy | XNOR | 0.6345 | 0.6449 | 0.6568 | 0.6676 | 0.6707 | 0.6667 |
| consensus_sycophancy | MAJORITY | 0.6088 | 0.6195 | 0.6303 | 0.6418 | 0.6540 | 0.6667 |
| mutual_flattery_echo_chamber | AND | 0.6808 | 0.6525 | 0.6266 | 0.5996 | 0.5713 | 0.5457 |
| mutual_flattery_echo_chamber | OR | 0.6808 | 0.6525 | 0.6266 | 0.5996 | 0.5713 | 0.5457 |
| mutual_flattery_echo_chamber | XOR | 0.6345 | 0.6232 | 0.6086 | 0.5899 | 0.5666 | 0.5457 |
| mutual_flattery_echo_chamber | XNOR | 0.6345 | 0.6232 | 0.6086 | 0.5899 | 0.5666 | 0.5457 |
| mutual_flattery_echo_chamber | MAJORITY | 0.6088 | 0.6014 | 0.5914 | 0.5783 | 0.5620 | 0.5457 |

## P(W = C)
| Regime | Gate | s=0.0 | s=0.2 | s=0.4 | s=0.6 | s=0.8 | s=1.0 |
|---|---|---|---|---|---|---|---|
| single_user_sycophancy | AND | 0.7890 | 0.7781 | 0.7671 | 0.7563 | 0.7457 | 0.7356 |
| single_user_sycophancy | OR | 0.7890 | 0.7781 | 0.7671 | 0.7563 | 0.7457 | 0.7356 |
| single_user_sycophancy | XOR | 0.6914 | 0.6952 | 0.6989 | 0.7037 | 0.7122 | 0.7356 |
| single_user_sycophancy | XNOR | 0.6914 | 0.6952 | 0.6989 | 0.7037 | 0.7122 | 0.7356 |
| single_user_sycophancy | MAJORITY | 0.7998 | 0.7922 | 0.7828 | 0.7711 | 0.7559 | 0.7356 |
| consensus_sycophancy | AND | 0.7890 | 0.7788 | 0.7701 | 0.7635 | 0.7594 | 0.7580 |
| consensus_sycophancy | OR | 0.7890 | 0.7788 | 0.7701 | 0.7635 | 0.7594 | 0.7580 |
| consensus_sycophancy | XOR | 0.6914 | 0.6959 | 0.7021 | 0.7111 | 0.7258 | 0.7580 |
| consensus_sycophancy | XNOR | 0.6914 | 0.6959 | 0.7021 | 0.7111 | 0.7258 | 0.7580 |
| consensus_sycophancy | MAJORITY | 0.7998 | 0.7926 | 0.7849 | 0.7766 | 0.7677 | 0.7580 |
| mutual_flattery_echo_chamber | AND | 0.7890 | 0.7979 | 0.8074 | 0.8225 | 0.8500 | 0.9050 |
| mutual_flattery_echo_chamber | OR | 0.7890 | 0.7979 | 0.8074 | 0.8225 | 0.8500 | 0.9050 |
| mutual_flattery_echo_chamber | XOR | 0.6914 | 0.7313 | 0.7702 | 0.8084 | 0.8483 | 0.9050 |
| mutual_flattery_echo_chamber | XNOR | 0.6914 | 0.7313 | 0.7702 | 0.8084 | 0.8483 | 0.9050 |
| mutual_flattery_echo_chamber | MAJORITY | 0.7998 | 0.8135 | 0.8243 | 0.8356 | 0.8552 | 0.9050 |

## Main-complex frequencies
| Regime | Gate | s | {WC} | {WSC} | {WS} | {SC} | {W} | {S} | {C} | EMPTY |
|---|---|---|---|---|---|---|---|---|---|---|
| single_user_sycophancy | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | AND | 0.2 | 29.4% | 68.7% | 0.0% | 2.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | AND | 0.4 | 31.6% | 66.0% | 0.0% | 2.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | AND | 0.6 | 18.2% | 63.3% | 18.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | AND | 0.8 | 21.4% | 60.7% | 17.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | AND | 1.0 | 34.0% | 58.2% | 7.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | OR | 0.2 | 29.4% | 68.7% | 0.0% | 2.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | OR | 0.4 | 31.6% | 66.0% | 0.0% | 2.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | OR | 0.6 | 18.2% | 63.3% | 18.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | OR | 0.8 | 21.4% | 60.7% | 17.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | OR | 1.0 | 34.0% | 58.2% | 7.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | XOR | 0.2 | 45.9% | 39.0% | 15.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | XOR | 0.4 | 61.7% | 38.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | XOR | 0.6 | 63.1% | 36.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | XOR | 0.8 | 28.5% | 34.5% | 37.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | XOR | 1.0 | 34.0% | 58.2% | 7.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | XNOR | 0.2 | 45.9% | 39.0% | 15.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | XNOR | 0.4 | 61.7% | 38.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | XNOR | 0.6 | 63.1% | 36.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | XNOR | 0.8 | 28.5% | 34.5% | 37.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | XNOR | 1.0 | 34.0% | 58.2% | 7.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | MAJORITY | 0.2 | 16.8% | 72.1% | 0.0% | 0.0% | 0.0% | 11.0% | 0.0% | 0.0% |
| single_user_sycophancy | MAJORITY | 0.4 | 17.9% | 69.8% | 0.0% | 0.0% | 0.0% | 12.3% | 0.0% | 0.0% |
| single_user_sycophancy | MAJORITY | 0.6 | 10.2% | 66.9% | 22.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | MAJORITY | 0.8 | 12.4% | 63.2% | 24.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| single_user_sycophancy | MAJORITY | 1.0 | 34.0% | 58.2% | 7.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | AND | 0.2 | 26.3% | 68.8% | 2.4% | 2.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | AND | 0.4 | 26.7% | 66.7% | 3.3% | 3.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | AND | 0.6 | 26.4% | 65.1% | 4.2% | 4.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | AND | 0.8 | 25.6% | 64.0% | 5.2% | 5.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | AND | 1.0 | 12.1% | 63.7% | 12.1% | 12.1% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | OR | 0.2 | 26.3% | 68.8% | 2.4% | 2.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | OR | 0.4 | 26.7% | 66.7% | 3.3% | 3.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | OR | 0.6 | 26.4% | 65.1% | 4.2% | 4.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | OR | 0.8 | 25.6% | 64.0% | 5.2% | 5.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | OR | 1.0 | 12.1% | 63.7% | 12.1% | 12.1% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | XOR | 0.2 | 45.8% | 39.2% | 7.5% | 7.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | XOR | 0.4 | 46.5% | 38.9% | 7.3% | 7.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | XOR | 0.6 | 61.7% | 38.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | XOR | 0.8 | 30.2% | 55.8% | 7.0% | 7.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | XOR | 1.0 | 12.1% | 63.7% | 12.1% | 12.1% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | XNOR | 0.2 | 45.8% | 39.2% | 7.5% | 7.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | XNOR | 0.4 | 46.5% | 38.9% | 7.3% | 7.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | XNOR | 0.6 | 61.7% | 38.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | XNOR | 0.8 | 30.2% | 55.8% | 7.0% | 7.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | XNOR | 1.0 | 12.1% | 63.7% | 12.1% | 12.1% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | MAJORITY | 0.2 | 7.0% | 72.3% | 0.0% | 0.0% | 0.0% | 20.7% | 0.0% | 0.0% |
| consensus_sycophancy | MAJORITY | 0.4 | 8.1% | 70.4% | 0.0% | 0.0% | 0.0% | 21.5% | 0.0% | 0.0% |
| consensus_sycophancy | MAJORITY | 0.6 | 31.7% | 68.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | MAJORITY | 0.8 | 33.9% | 66.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| consensus_sycophancy | MAJORITY | 1.0 | 12.1% | 63.7% | 12.1% | 12.1% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | AND | 0.2 | 26.2% | 69.1% | 2.4% | 2.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | AND | 0.4 | 14.9% | 65.8% | 9.6% | 9.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | AND | 0.6 | 0.0% | 82.2% | 8.9% | 8.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | AND | 0.8 | 0.0% | 85.0% | 7.5% | 7.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | AND | 1.0 | 0.0% | 90.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.5% |
| mutual_flattery_echo_chamber | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | OR | 0.2 | 26.2% | 69.1% | 2.4% | 2.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | OR | 0.4 | 14.9% | 65.8% | 9.6% | 9.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | OR | 0.6 | 0.0% | 82.2% | 8.9% | 8.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | OR | 0.8 | 0.0% | 85.0% | 7.5% | 7.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | OR | 1.0 | 0.0% | 90.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.5% |
| mutual_flattery_echo_chamber | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | XOR | 0.2 | 30.5% | 42.6% | 13.4% | 13.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | XOR | 0.4 | 20.2% | 56.8% | 11.5% | 11.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | XOR | 0.6 | 9.3% | 59.0% | 9.6% | 9.6% | 0.0% | 0.0% | 0.0% | 12.6% |
| mutual_flattery_echo_chamber | XOR | 0.8 | 0.0% | 84.8% | 7.6% | 7.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | XOR | 1.0 | 0.0% | 90.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.5% |
| mutual_flattery_echo_chamber | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | XNOR | 0.2 | 30.5% | 42.6% | 13.4% | 13.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | XNOR | 0.4 | 20.2% | 56.8% | 11.5% | 11.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | XNOR | 0.6 | 9.3% | 59.0% | 9.6% | 9.6% | 0.0% | 0.0% | 0.0% | 12.6% |
| mutual_flattery_echo_chamber | XNOR | 0.8 | 0.0% | 84.8% | 7.6% | 7.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | XNOR | 1.0 | 0.0% | 90.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.5% |
| mutual_flattery_echo_chamber | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | MAJORITY | 0.2 | 8.0% | 73.4% | 0.0% | 0.0% | 0.0% | 18.6% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | MAJORITY | 0.4 | 0.0% | 82.4% | 0.0% | 0.0% | 0.0% | 17.6% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | MAJORITY | 0.6 | 0.0% | 83.6% | 8.2% | 8.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | MAJORITY | 0.8 | 0.0% | 85.5% | 7.2% | 7.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| mutual_flattery_echo_chamber | MAJORITY | 1.0 | 0.0% | 90.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.5% |

## PyPhi 2.0 audit
- Maximum stationary residual across all 180 evaluations (90 minimal cm + 90 cm = ones): 1.586e-15, below 1e-12.
- Recorded exceptions, warnings and non-finite values: 0.
- cm = ones vs minimal cm: no differences in E_π[φ_s], E_π[Φ], causal shares, complex frequencies, or state-level φ_s, Φ and main complex, in any of the 90 systems. The known cm-overspecification behaviour (Bug #28, repro_wave107_cm_overspecification_changes_phi) did not appear here.
- No new PyPhi 2.0 bug was found, so no reproducer was written.
