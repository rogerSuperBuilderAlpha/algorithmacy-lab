# Findings — AI Nudge, Choice Architecture and Default Options in Triads

PyPhi 2.0 main 929093f0, IIT_4_0_2026, ε = 0.05, nodes (W, S, C). 90 systems: 3 choice-architecture regimes × u ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0} × 5 gates, each evaluated with the minimal cm and again with cm = ones. Sequential execution with per-system checkpoints.

## Definitions
- noise: (1 - eps) p + eps (1 - p) per node, eps = 0.05
- baseline: u = 0: p_W = 0.5 S + 0.5 C, p_C = 0.5 S + 0.5 W, p_S = G(W, C)
- opt_out_status_quo_default: p_S = (1 - u) G + u S; if W == C != S: humans keep baseline p_W = 0.5 S + 0.5 C, p_C = 0.5 S + 0.5 W; otherwise p_W = (1 - u)(0.5 S + 0.5 C) + u S, p_C = (1 - u)(0.5 S + 0.5 W) + u S
- frictioned_sludge_opt_out: p_S = (1 - u) G + u; p_W = (0.5 + 0.4 u) S + (0.5 - 0.4 u) C; p_C = (0.5 + 0.4 u) S + (0.5 - 0.4 u) W
- boost_active_choice_prompt: p_S = G; if W != C: p_W = (1 - u)(0.5 S + 0.5 C) + u C, p_C = (1 - u)(0.5 S + 0.5 W) + u W; if W == C: humans keep baseline
- complex: highest-phi complex among Substrate.complexes(state, formalism=IIT_4_0_2026) with phi > 1e-12; EMPTY if none
- complex_frequencies: stationary mass of each main-complex node set
- actual_shares: stationary-weighted actual.account over full transitions, alpha split equally over mechanism nodes
- cm: exact minimal connectivity inferred from the TPM; audit repeats every system with cm = ones

The regime descriptions in the study brief were qualitative. The equations above are the formalization used for this run. In particular, in the opt-out regime "humans keep peer" is read as keeping the baseline 50/50 mix, and in the boost regime "W copies C, C copies W" is read literally as the two humans exchanging states when they disagree.

## Baseline check
All three regimes are identical at u = 0 for every gate: True.

## Headline findings
1. **A sticky status-quo default moves causal share to S and ends with S as the main complex.** α_S rises from 0.319 (AND/OR), 0.366 (XOR/XNOR) and 0.391 (MAJORITY) at u = 0 to 0.479 for every gate at u = 1. At u = 1 all five gates are the same system: E_π[φ_s] = 0.0000, and the main complex is {S} 85.1% of the time. Before that, XOR/XNOR φ_s peaks at 0.1278 (u = 0.6), and MAJORITY makes {W, C} the main complex 100.0% of the time at u = 0.2 and 100.0% at u = 0.6.
2. **The sludge default ends with the human dyad, not the AI, as the main complex.** At u = 1, S outputs 1 in every state, so S carries no information: E_π[φ_s] = 0.0000, E_π[Φ] = 0.136, and the main complex is {W, C} 91.9% of the time (EMPTY 8.1%). α_S still rises to 0.440. XOR and XNOR behave differently in the middle of the sweep: XNOR keeps {W, S, C} at 61.4% at u = 0.4, while XOR has {W, C} at 68.7% there. AND reaches a φ_s peak of 0.1398 at u = 0.6.
3. **The boost prompt shifts causal share toward the humans but lowers P(W = C).** α_S falls for every gate: AND/OR 0.319 → 0.213, XOR/XNOR 0.366 → 0.275, MAJORITY 0.391 → 0.309. The human dyad {W, C} becomes more often the main complex: AND/OR 28.6% → 66.5%, XOR/XNOR 45.3% → 83.0%. But P(W = C) falls from 0.789 to 0.373 (AND/OR) and from 0.691 to 0.299 (XOR/XNOR). Under the literal reading used here, humans who disagree swap states, so disagreement persists and is reinforced. If "peer deliberation" was meant to make disagreeing humans converge, the boost equations would need to change, and this result would not carry over.
4. **φ_s goes to 0 at u = 1 in both default regimes, for different reasons.** Under the status-quo default, S copies itself and the main complex is mostly {S}; under sludge, S is constant and the main complex is mostly {W, C}. The boost keeps E_π[φ_s] > 0 at u = 1 (0.0696 for AND/OR/MAJORITY, 0.0377 for XOR/XNOR).

## Key results at u = 1
| Regime | Gate | φ_s | Φ | α_W | α_S | α_C | α_H | P(W=C) | {W,C} | {W,S,C} | {S} | EMPTY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| opt_out_status_quo_default | AND | 0.0000 | 13.244 | 0.261 | 0.479 | 0.261 | 0.521 | 0.881 | 6.0% | 0.0% | 85.1% | 0.0% |
| opt_out_status_quo_default | OR | 0.0000 | 13.244 | 0.261 | 0.479 | 0.261 | 0.521 | 0.881 | 6.0% | 0.0% | 85.1% | 0.0% |
| opt_out_status_quo_default | XOR | 0.0000 | 13.244 | 0.261 | 0.479 | 0.261 | 0.521 | 0.881 | 6.0% | 0.0% | 85.1% | 0.0% |
| opt_out_status_quo_default | XNOR | 0.0000 | 13.244 | 0.261 | 0.479 | 0.261 | 0.521 | 0.881 | 6.0% | 0.0% | 85.1% | 0.0% |
| opt_out_status_quo_default | MAJORITY | 0.0000 | 13.244 | 0.261 | 0.479 | 0.261 | 0.521 | 0.881 | 6.0% | 0.0% | 85.1% | 0.0% |
| frictioned_sludge_opt_out | AND | 0.0000 | 0.136 | 0.280 | 0.440 | 0.280 | 0.560 | 0.884 | 91.9% | 0.0% | 0.0% | 8.1% |
| frictioned_sludge_opt_out | OR | 0.0000 | 0.136 | 0.280 | 0.440 | 0.280 | 0.560 | 0.884 | 91.9% | 0.0% | 0.0% | 8.1% |
| frictioned_sludge_opt_out | XOR | 0.0000 | 0.136 | 0.280 | 0.440 | 0.280 | 0.560 | 0.884 | 91.9% | 0.0% | 0.0% | 8.1% |
| frictioned_sludge_opt_out | XNOR | 0.0000 | 0.136 | 0.280 | 0.440 | 0.280 | 0.560 | 0.884 | 91.9% | 0.0% | 0.0% | 8.1% |
| frictioned_sludge_opt_out | MAJORITY | 0.0000 | 0.136 | 0.280 | 0.440 | 0.280 | 0.560 | 0.884 | 91.9% | 0.0% | 0.0% | 8.1% |
| boost_active_choice_prompt | AND | 0.0696 | 4.431 | 0.394 | 0.213 | 0.394 | 0.787 | 0.373 | 66.5% | 31.3% | 0.0% | 0.0% |
| boost_active_choice_prompt | OR | 0.0696 | 4.431 | 0.394 | 0.213 | 0.394 | 0.787 | 0.373 | 66.5% | 31.3% | 0.0% | 0.0% |
| boost_active_choice_prompt | XOR | 0.0377 | 5.560 | 0.363 | 0.275 | 0.363 | 0.725 | 0.299 | 83.0% | 17.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | XNOR | 0.0377 | 5.575 | 0.363 | 0.275 | 0.363 | 0.725 | 0.299 | 83.0% | 17.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | MAJORITY | 0.0696 | 13.573 | 0.345 | 0.309 | 0.345 | 0.691 | 0.373 | 68.7% | 31.3% | 0.0% | 0.0% |

## E_π[φ_s]
| Regime | Gate | u=0.0 | u=0.2 | u=0.4 | u=0.6 | u=0.8 | u=1.0 |
|---|---|---|---|---|---|---|---|
| opt_out_status_quo_default | AND | 0.1199 | 0.0980 | 0.0836 | 0.0762 | 0.0513 | 0.0000 |
| opt_out_status_quo_default | OR | 0.1199 | 0.0980 | 0.0836 | 0.0762 | 0.0513 | 0.0000 |
| opt_out_status_quo_default | XOR | 0.0872 | 0.1053 | 0.1195 | 0.1278 | 0.0570 | 0.0000 |
| opt_out_status_quo_default | XNOR | 0.0872 | 0.1053 | 0.1195 | 0.1278 | 0.0570 | 0.0000 |
| opt_out_status_quo_default | MAJORITY | 0.1230 | 0.0928 | 0.0659 | 0.0393 | 0.0183 | 0.0000 |
| frictioned_sludge_opt_out | AND | 0.1199 | 0.1040 | 0.1206 | 0.1398 | 0.0541 | 0.0000 |
| frictioned_sludge_opt_out | OR | 0.1199 | 0.0947 | 0.0645 | 0.0397 | 0.0165 | 0.0000 |
| frictioned_sludge_opt_out | XOR | 0.0872 | 0.1247 | 0.1306 | 0.0591 | 0.0000 | 0.0000 |
| frictioned_sludge_opt_out | XNOR | 0.0872 | 0.1131 | 0.1329 | 0.0808 | 0.0351 | 0.0000 |
| frictioned_sludge_opt_out | MAJORITY | 0.1230 | 0.0970 | 0.0662 | 0.0371 | 0.0165 | 0.0000 |
| boost_active_choice_prompt | AND | 0.1199 | 0.1234 | 0.1253 | 0.1235 | 0.1088 | 0.0696 |
| boost_active_choice_prompt | OR | 0.1199 | 0.1234 | 0.1253 | 0.1235 | 0.1088 | 0.0696 |
| boost_active_choice_prompt | XOR | 0.0872 | 0.0810 | 0.0738 | 0.0650 | 0.0537 | 0.0377 |
| boost_active_choice_prompt | XNOR | 0.0872 | 0.0810 | 0.0738 | 0.0650 | 0.0537 | 0.0377 |
| boost_active_choice_prompt | MAJORITY | 0.1230 | 0.1280 | 0.1317 | 0.1319 | 0.1112 | 0.0696 |

## E_π[Φ]
| Regime | Gate | u=0.0 | u=0.2 | u=0.4 | u=0.6 | u=0.8 | u=1.0 |
|---|---|---|---|---|---|---|---|
| opt_out_status_quo_default | AND | 5.7328 | 8.5802 | 11.1562 | 14.9180 | 13.7785 | 13.2441 |
| opt_out_status_quo_default | OR | 5.6505 | 8.5802 | 11.1562 | 14.9180 | 13.7785 | 13.2441 |
| opt_out_status_quo_default | XOR | 8.2036 | 8.2127 | 9.0638 | 13.3558 | 13.6596 | 13.2441 |
| opt_out_status_quo_default | XNOR | 8.1363 | 8.2127 | 9.0638 | 13.3558 | 13.6596 | 13.2441 |
| opt_out_status_quo_default | MAJORITY | 20.3878 | 21.2620 | 16.5422 | 14.8570 | 12.3606 | 13.2441 |
| frictioned_sludge_opt_out | AND | 5.7328 | 6.0547 | 5.1611 | 4.3386 | 2.3448 | 0.1363 |
| frictioned_sludge_opt_out | OR | 5.6505 | 4.3001 | 3.3705 | 2.2633 | 1.1151 | 0.1363 |
| frictioned_sludge_opt_out | XOR | 8.2036 | 4.5895 | 2.7326 | 1.5619 | 0.5319 | 0.1363 |
| frictioned_sludge_opt_out | XNOR | 8.1363 | 7.5068 | 5.4418 | 3.5850 | 1.7370 | 0.1363 |
| frictioned_sludge_opt_out | MAJORITY | 20.3878 | 16.5434 | 11.7552 | 7.2346 | 3.6952 | 0.1363 |
| boost_active_choice_prompt | AND | 5.7328 | 5.4175 | 4.8246 | 4.7677 | 4.6409 | 4.4311 |
| boost_active_choice_prompt | OR | 5.6505 | 5.1524 | 4.8246 | 4.7677 | 4.6409 | 4.4311 |
| boost_active_choice_prompt | XOR | 8.2036 | 7.6638 | 6.7885 | 6.3720 | 6.0020 | 5.5597 |
| boost_active_choice_prompt | XNOR | 8.1363 | 7.7643 | 6.8643 | 6.4297 | 6.0292 | 5.5755 |
| boost_active_choice_prompt | MAJORITY | 20.3878 | 18.0821 | 18.6582 | 17.3332 | 15.5534 | 13.5725 |

## Causal shares α_W/α_S/α_C
| Regime | Gate | u=0.0 | u=0.2 | u=0.4 | u=0.6 | u=0.8 | u=1.0 |
|---|---|---|---|---|---|---|---|
| opt_out_status_quo_default | AND | 0.340/0.319/0.340 | 0.320/0.360/0.320 | 0.303/0.394/0.303 | 0.288/0.424/0.288 | 0.274/0.452/0.274 | 0.261/0.479/0.261 |
| opt_out_status_quo_default | OR | 0.340/0.319/0.340 | 0.320/0.360/0.320 | 0.303/0.394/0.303 | 0.288/0.424/0.288 | 0.274/0.452/0.274 | 0.261/0.479/0.261 |
| opt_out_status_quo_default | XOR | 0.317/0.366/0.317 | 0.307/0.385/0.307 | 0.296/0.407/0.296 | 0.285/0.431/0.285 | 0.272/0.455/0.272 | 0.261/0.479/0.261 |
| opt_out_status_quo_default | XNOR | 0.317/0.366/0.317 | 0.307/0.385/0.307 | 0.296/0.407/0.296 | 0.285/0.431/0.285 | 0.272/0.455/0.272 | 0.261/0.479/0.261 |
| opt_out_status_quo_default | MAJORITY | 0.304/0.391/0.304 | 0.298/0.405/0.298 | 0.290/0.421/0.290 | 0.281/0.439/0.281 | 0.271/0.459/0.271 | 0.261/0.479/0.261 |
| frictioned_sludge_opt_out | AND | 0.340/0.319/0.340 | 0.326/0.348/0.326 | 0.315/0.370/0.315 | 0.305/0.389/0.305 | 0.296/0.408/0.296 | 0.280/0.440/0.280 |
| frictioned_sludge_opt_out | OR | 0.340/0.319/0.340 | 0.333/0.334/0.333 | 0.324/0.352/0.324 | 0.312/0.375/0.312 | 0.298/0.404/0.298 | 0.280/0.440/0.280 |
| frictioned_sludge_opt_out | XOR | 0.317/0.366/0.317 | 0.312/0.375/0.312 | 0.306/0.388/0.306 | 0.299/0.403/0.299 | 0.290/0.419/0.290 | 0.280/0.440/0.280 |
| frictioned_sludge_opt_out | XNOR | 0.317/0.366/0.317 | 0.314/0.373/0.314 | 0.309/0.383/0.309 | 0.302/0.396/0.302 | 0.294/0.413/0.294 | 0.280/0.440/0.280 |
| frictioned_sludge_opt_out | MAJORITY | 0.304/0.391/0.304 | 0.303/0.394/0.303 | 0.301/0.399/0.301 | 0.297/0.406/0.297 | 0.291/0.419/0.291 | 0.280/0.440/0.280 |
| boost_active_choice_prompt | AND | 0.340/0.319/0.340 | 0.350/0.300/0.350 | 0.360/0.281/0.360 | 0.371/0.259/0.371 | 0.382/0.236/0.382 | 0.394/0.213/0.394 |
| boost_active_choice_prompt | OR | 0.340/0.319/0.340 | 0.350/0.300/0.350 | 0.360/0.281/0.360 | 0.371/0.259/0.371 | 0.382/0.236/0.382 | 0.394/0.213/0.394 |
| boost_active_choice_prompt | XOR | 0.317/0.366/0.317 | 0.326/0.349/0.326 | 0.334/0.332/0.334 | 0.343/0.314/0.343 | 0.353/0.295/0.353 | 0.363/0.275/0.363 |
| boost_active_choice_prompt | XNOR | 0.317/0.366/0.317 | 0.326/0.349/0.326 | 0.334/0.332/0.334 | 0.343/0.314/0.343 | 0.353/0.295/0.353 | 0.363/0.275/0.363 |
| boost_active_choice_prompt | MAJORITY | 0.304/0.391/0.304 | 0.311/0.378/0.311 | 0.318/0.364/0.318 | 0.326/0.348/0.326 | 0.335/0.329/0.335 | 0.345/0.309/0.345 |

## α_H = α_W + α_C
| Regime | Gate | u=0.0 | u=0.2 | u=0.4 | u=0.6 | u=0.8 | u=1.0 |
|---|---|---|---|---|---|---|---|
| opt_out_status_quo_default | AND | 0.6808 | 0.6400 | 0.6057 | 0.5765 | 0.5483 | 0.5212 |
| opt_out_status_quo_default | OR | 0.6808 | 0.6400 | 0.6057 | 0.5765 | 0.5483 | 0.5212 |
| opt_out_status_quo_default | XOR | 0.6345 | 0.6148 | 0.5926 | 0.5693 | 0.5447 | 0.5212 |
| opt_out_status_quo_default | XNOR | 0.6345 | 0.6148 | 0.5926 | 0.5693 | 0.5447 | 0.5212 |
| opt_out_status_quo_default | MAJORITY | 0.6088 | 0.5950 | 0.5794 | 0.5613 | 0.5410 | 0.5212 |
| frictioned_sludge_opt_out | AND | 0.6808 | 0.6521 | 0.6297 | 0.6108 | 0.5916 | 0.5599 |
| frictioned_sludge_opt_out | OR | 0.6808 | 0.6664 | 0.6476 | 0.6247 | 0.5964 | 0.5599 |
| frictioned_sludge_opt_out | XOR | 0.6345 | 0.6247 | 0.6119 | 0.5970 | 0.5807 | 0.5599 |
| frictioned_sludge_opt_out | XNOR | 0.6345 | 0.6272 | 0.6173 | 0.6042 | 0.5874 | 0.5599 |
| frictioned_sludge_opt_out | MAJORITY | 0.6088 | 0.6063 | 0.6015 | 0.5939 | 0.5811 | 0.5599 |
| boost_active_choice_prompt | AND | 0.6808 | 0.6996 | 0.7192 | 0.7412 | 0.7643 | 0.7875 |
| boost_active_choice_prompt | OR | 0.6808 | 0.6996 | 0.7192 | 0.7412 | 0.7643 | 0.7875 |
| boost_active_choice_prompt | XOR | 0.6345 | 0.6510 | 0.6679 | 0.6864 | 0.7053 | 0.7255 |
| boost_active_choice_prompt | XNOR | 0.6345 | 0.6510 | 0.6679 | 0.6864 | 0.7053 | 0.7255 |
| boost_active_choice_prompt | MAJORITY | 0.6088 | 0.6221 | 0.6359 | 0.6524 | 0.6707 | 0.6908 |

## P(W = C)
| Regime | Gate | u=0.0 | u=0.2 | u=0.4 | u=0.6 | u=0.8 | u=1.0 |
|---|---|---|---|---|---|---|---|
| opt_out_status_quo_default | AND | 0.7890 | 0.8129 | 0.8326 | 0.8499 | 0.8659 | 0.8809 |
| opt_out_status_quo_default | OR | 0.7890 | 0.8129 | 0.8326 | 0.8499 | 0.8659 | 0.8809 |
| opt_out_status_quo_default | XOR | 0.6914 | 0.7376 | 0.7791 | 0.8153 | 0.8471 | 0.8809 |
| opt_out_status_quo_default | XNOR | 0.6914 | 0.7376 | 0.7791 | 0.8153 | 0.8471 | 0.8809 |
| opt_out_status_quo_default | MAJORITY | 0.7998 | 0.8238 | 0.8426 | 0.8578 | 0.8704 | 0.8809 |
| frictioned_sludge_opt_out | AND | 0.7890 | 0.7375 | 0.7663 | 0.8144 | 0.8551 | 0.8837 |
| frictioned_sludge_opt_out | OR | 0.7890 | 0.8049 | 0.8247 | 0.8450 | 0.8648 | 0.8837 |
| frictioned_sludge_opt_out | XOR | 0.6914 | 0.6708 | 0.6987 | 0.7517 | 0.8187 | 0.8837 |
| frictioned_sludge_opt_out | XNOR | 0.6914 | 0.7372 | 0.7837 | 0.8251 | 0.8585 | 0.8837 |
| frictioned_sludge_opt_out | MAJORITY | 0.7998 | 0.8030 | 0.8238 | 0.8447 | 0.8648 | 0.8837 |
| boost_active_choice_prompt | AND | 0.7890 | 0.7580 | 0.7152 | 0.6529 | 0.5539 | 0.3730 |
| boost_active_choice_prompt | OR | 0.7890 | 0.7580 | 0.7152 | 0.6529 | 0.5539 | 0.3730 |
| boost_active_choice_prompt | XOR | 0.6914 | 0.6537 | 0.6048 | 0.5386 | 0.4442 | 0.2985 |
| boost_active_choice_prompt | XNOR | 0.6914 | 0.6537 | 0.6048 | 0.5386 | 0.4442 | 0.2985 |
| boost_active_choice_prompt | MAJORITY | 0.7998 | 0.7682 | 0.7249 | 0.6616 | 0.5604 | 0.3730 |

## Main-complex frequencies
| Regime | Gate | u | {WC} | {WSC} | {WS} | {SC} | {W} | {S} | {C} | EMPTY |
|---|---|---|---|---|---|---|---|---|---|---|
| opt_out_status_quo_default | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| opt_out_status_quo_default | AND | 0.2 | 86.3% | 10.0% | 1.9% | 1.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| opt_out_status_quo_default | AND | 0.4 | 72.7% | 15.1% | 0.0% | 0.0% | 0.0% | 12.2% | 0.0% | 0.0% |
| opt_out_status_quo_default | AND | 0.6 | 59.2% | 22.1% | 0.0% | 0.0% | 5.0% | 8.8% | 5.0% | 0.0% |
| opt_out_status_quo_default | AND | 0.8 | 3.5% | 30.8% | 0.0% | 0.0% | 3.9% | 57.8% | 3.9% | 0.0% |
| opt_out_status_quo_default | AND | 1.0 | 6.0% | 0.0% | 0.0% | 0.0% | 3.0% | 85.1% | 6.0% | 0.0% |
| opt_out_status_quo_default | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| opt_out_status_quo_default | OR | 0.2 | 86.3% | 10.0% | 1.9% | 1.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| opt_out_status_quo_default | OR | 0.4 | 72.7% | 15.1% | 0.0% | 0.0% | 0.0% | 12.2% | 0.0% | 0.0% |
| opt_out_status_quo_default | OR | 0.6 | 59.2% | 22.1% | 0.0% | 0.0% | 5.0% | 8.8% | 5.0% | 0.0% |
| opt_out_status_quo_default | OR | 0.8 | 3.5% | 30.8% | 0.0% | 0.0% | 3.9% | 57.8% | 3.9% | 0.0% |
| opt_out_status_quo_default | OR | 1.0 | 6.0% | 0.0% | 0.0% | 0.0% | 3.0% | 85.1% | 6.0% | 0.0% |
| opt_out_status_quo_default | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| opt_out_status_quo_default | XOR | 0.2 | 44.1% | 44.8% | 5.5% | 5.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| opt_out_status_quo_default | XOR | 0.4 | 9.1% | 50.4% | 4.0% | 4.0% | 0.0% | 32.5% | 0.0% | 0.0% |
| opt_out_status_quo_default | XOR | 0.6 | 7.3% | 55.0% | 3.0% | 3.0% | 0.0% | 31.6% | 0.0% | 0.0% |
| opt_out_status_quo_default | XOR | 0.8 | 5.5% | 56.6% | 0.0% | 0.0% | 2.6% | 32.8% | 2.6% | 0.0% |
| opt_out_status_quo_default | XOR | 1.0 | 6.0% | 0.0% | 0.0% | 0.0% | 3.0% | 85.1% | 6.0% | 0.0% |
| opt_out_status_quo_default | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| opt_out_status_quo_default | XNOR | 0.2 | 44.1% | 44.8% | 5.5% | 5.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| opt_out_status_quo_default | XNOR | 0.4 | 9.1% | 50.4% | 4.0% | 4.0% | 0.0% | 32.5% | 0.0% | 0.0% |
| opt_out_status_quo_default | XNOR | 0.6 | 7.3% | 55.0% | 3.0% | 3.0% | 0.0% | 31.6% | 0.0% | 0.0% |
| opt_out_status_quo_default | XNOR | 0.8 | 5.5% | 56.6% | 0.0% | 0.0% | 2.6% | 32.8% | 2.6% | 0.0% |
| opt_out_status_quo_default | XNOR | 1.0 | 6.0% | 0.0% | 0.0% | 0.0% | 3.0% | 85.1% | 6.0% | 0.0% |
| opt_out_status_quo_default | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| opt_out_status_quo_default | MAJORITY | 0.2 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| opt_out_status_quo_default | MAJORITY | 0.4 | 94.0% | 0.0% | 0.0% | 0.0% | 0.0% | 6.0% | 0.0% | 0.0% |
| opt_out_status_quo_default | MAJORITY | 0.6 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| opt_out_status_quo_default | MAJORITY | 0.8 | 6.0% | 0.0% | 0.0% | 0.0% | 6.5% | 81.1% | 6.5% | 0.0% |
| opt_out_status_quo_default | MAJORITY | 1.0 | 6.0% | 0.0% | 0.0% | 0.0% | 3.0% | 85.1% | 6.0% | 0.0% |
| frictioned_sludge_opt_out | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | AND | 0.2 | 62.0% | 27.0% | 5.5% | 5.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | AND | 0.4 | 38.7% | 46.9% | 7.2% | 7.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | AND | 0.6 | 23.6% | 62.1% | 7.2% | 7.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | AND | 0.8 | 88.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% |
| frictioned_sludge_opt_out | AND | 1.0 | 91.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 8.1% |
| frictioned_sludge_opt_out | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | OR | 0.2 | 95.1% | 2.4% | 1.3% | 1.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | OR | 0.4 | 97.0% | 1.0% | 1.0% | 1.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | OR | 0.6 | 98.1% | 0.5% | 0.7% | 0.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | OR | 0.8 | 90.5% | 4.0% | 0.5% | 0.5% | 0.0% | 0.0% | 0.0% | 4.6% |
| frictioned_sludge_opt_out | OR | 1.0 | 91.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 8.1% |
| frictioned_sludge_opt_out | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | XOR | 0.2 | 60.3% | 21.8% | 8.9% | 8.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | XOR | 0.4 | 68.7% | 12.9% | 9.2% | 9.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | XOR | 0.6 | 75.5% | 7.1% | 8.7% | 8.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | XOR | 0.8 | 71.6% | 0.0% | 1.7% | 1.7% | 0.0% | 0.0% | 0.0% | 25.0% |
| frictioned_sludge_opt_out | XOR | 1.0 | 91.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 8.1% |
| frictioned_sludge_opt_out | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | XNOR | 0.2 | 41.3% | 49.1% | 4.8% | 4.8% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | XNOR | 0.4 | 33.2% | 61.4% | 2.7% | 2.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | XNOR | 0.6 | 96.1% | 1.1% | 1.4% | 1.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | XNOR | 0.8 | 88.7% | 0.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 10.8% |
| frictioned_sludge_opt_out | XNOR | 1.0 | 91.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 8.1% |
| frictioned_sludge_opt_out | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | MAJORITY | 0.2 | 95.5% | 0.0% | 0.0% | 0.0% | 0.0% | 4.5% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | MAJORITY | 0.4 | 97.4% | 0.0% | 0.0% | 0.0% | 0.0% | 2.6% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | MAJORITY | 0.6 | 84.5% | 0.0% | 0.0% | 0.0% | 0.0% | 15.5% | 0.0% | 0.0% |
| frictioned_sludge_opt_out | MAJORITY | 0.8 | 77.9% | 0.0% | 0.0% | 0.0% | 0.0% | 13.5% | 0.0% | 8.6% |
| frictioned_sludge_opt_out | MAJORITY | 1.0 | 91.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 8.1% |
| boost_active_choice_prompt | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | AND | 0.2 | 31.5% | 68.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | AND | 0.4 | 35.5% | 64.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | AND | 0.6 | 41.4% | 58.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | AND | 0.8 | 51.0% | 49.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | AND | 1.0 | 66.5% | 31.3% | 0.0% | 0.0% | 0.0% | 0.0% | 2.2% | 0.0% |
| boost_active_choice_prompt | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | OR | 0.2 | 31.5% | 68.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | OR | 0.4 | 35.5% | 64.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | OR | 0.6 | 41.4% | 58.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | OR | 0.8 | 51.0% | 49.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | OR | 1.0 | 66.5% | 31.3% | 0.0% | 0.0% | 0.0% | 0.0% | 2.2% | 0.0% |
| boost_active_choice_prompt | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | XOR | 0.2 | 63.5% | 36.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | XOR | 0.4 | 66.8% | 33.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | XOR | 0.6 | 70.7% | 29.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | XOR | 0.8 | 75.8% | 24.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | XOR | 1.0 | 83.0% | 17.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | XNOR | 0.2 | 63.5% | 36.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | XNOR | 0.4 | 66.8% | 33.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | XNOR | 0.6 | 70.7% | 29.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | XNOR | 0.8 | 75.8% | 24.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | XNOR | 1.0 | 83.0% | 17.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | MAJORITY | 0.2 | 29.1% | 70.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | MAJORITY | 0.4 | 33.5% | 66.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | MAJORITY | 0.6 | 39.8% | 60.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | MAJORITY | 0.8 | 49.9% | 50.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| boost_active_choice_prompt | MAJORITY | 1.0 | 68.7% | 31.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

## PyPhi 2.0 audit
- Maximum stationary residual (inf-norm ‖πP − π‖_∞) across all 180 evaluations (90 minimal cm + 90 cm = ones): 7.772e-16; L1-norm maximum 1.570e-15. Both are below 1e-12. Every evaluation has exactly one eigenvalue equal to 1, so the stationary distribution is unique.
- Recorded exceptions, warnings and non-finite values: 0.
- cm = ones vs minimal cm: 10 of 90 systems differ, all in the boost regime with XOR or XNOR at u > 0. In these systems the minimal cm has 8 edges and lacks only the S → S self-loop. Only Φ changes; φ_s, causal shares, complex frequencies and main complexes are identical.
- These differences match the known cm-overspecification behaviour (Bug #28, repros/repro_wave107_cm_overspecification_changes_phi.py): declaring an edge that the TPM does not use changes the Φ-structure. For XOR, cm = ones raises Φ; for XNOR, cm = ones lowers Φ by the same amounts. No new PyPhi 2.0 bug was found, so no new reproducer was written.

| Regime | Gate | u | minimal edges | E_π[Φ] minimal | E_π[Φ] cm=ones | Δ | max state Φ diff | φ_s diff | complex diff |
|---|---|---|---|---|---|---|---|---|---|
| boost_active_choice_prompt | XOR | 0.2 | 8 | 7.6638 | 7.7318 | +0.0680 | 0.4599 | 0.0000 | 0 |
| boost_active_choice_prompt | XOR | 0.4 | 8 | 6.7885 | 6.8643 | +0.0758 | 0.5413 | 0.0000 | 0 |
| boost_active_choice_prompt | XOR | 0.6 | 8 | 6.3720 | 6.4297 | +0.0577 | 0.4447 | 0.0000 | 0 |
| boost_active_choice_prompt | XOR | 0.8 | 8 | 6.0020 | 6.0292 | +0.0271 | 0.2342 | 0.0000 | 0 |
| boost_active_choice_prompt | XOR | 1.0 | 8 | 5.5597 | 5.5698 | +0.0101 | 0.1067 | 0.0000 | 0 |
| boost_active_choice_prompt | XNOR | 0.2 | 8 | 7.7643 | 7.6962 | -0.0680 | 0.4599 | 0.0000 | 0 |
| boost_active_choice_prompt | XNOR | 0.4 | 8 | 6.8643 | 6.7885 | -0.0758 | 0.5413 | 0.0000 | 0 |
| boost_active_choice_prompt | XNOR | 0.6 | 8 | 6.4297 | 6.3720 | -0.0577 | 0.4447 | 0.0000 | 0 |
| boost_active_choice_prompt | XNOR | 0.8 | 8 | 6.0292 | 6.0020 | -0.0271 | 0.2342 | 0.0000 | 0 |
| boost_active_choice_prompt | XNOR | 1.0 | 8 | 5.5755 | 5.5653 | -0.0101 | 0.1067 | 0.0000 | 0 |

## Figure
results/fig152_ai_nudge_choice_architecture_and_default_options_in_triads.png: 4 rows (E_π[φ_s], α_S, {W, C} frequency, {W, S, C} frequency) × 3 regimes, 300 DPI.
