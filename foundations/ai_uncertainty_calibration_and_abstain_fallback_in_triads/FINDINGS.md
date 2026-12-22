# Findings — AI Uncertainty Calibration and Abstain Fallback in Triads

PyPhi 2.0 main 929093f0, IIT_4_0_2026, ε = 0.05, nodes (W, S, C). 90 systems: 3 uncertainty/abstention regimes × q ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0} × 5 gates, each evaluated with the minimal cm and again with cm = ones. Sequential execution (within the 2-worker cap) with per-system checkpoints.

## Definitions
- noise: (1 - eps) p + eps (1 - p) per node, eps = 0.05
- baseline: q = 0: p_W = 0.5 S + 0.5 C, p_C = 0.5 S + 0.5 W, p_S = G(W, C); on agreement states (W == C) baseline rules apply unchanged in every regime
- calibrated_disagreement_abstention: W != C: p_S = (1 - q) G + q * 0.5; p_W = (1 - q)(0.5 S + 0.5 C) + q * 0.5 (W + C); p_C = (1 - q)(0.5 S + 0.5 W) + q * 0.5 (W + C)
- overconfident_disagreement_override: W != C: p_S = (1 - q) G + q * 1; p_W = (1 - q)(0.5 S + 0.5 C) + q S; p_C = (1 - q)(0.5 S + 0.5 W) + q S
- selective_human_escalation: W != C: p_S = (1 - q) G + q W; p_C = (1 - q)(0.5 S + 0.5 W) + q W; W keeps its baseline update
- complex: highest-phi complex among Substrate.complexes(state, formalism=IIT_4_0_2026) with phi > 1e-12; EMPTY if none
- complex_frequencies: stationary mass of each main-complex node set
- complex_support: FULL = {W, S, C}; PURE_AI = {S}; HUMAN_ONLY = non-empty subset of {W, C}; MIXED = {W, S} or {S, C}; EMPTY = none
- actual_shares: stationary-weighted actual.account over full transitions, alpha split equally over mechanism nodes
- cm: exact minimal connectivity inferred from the TPM; audit repeats every system with cm = ones

## Baseline check
All three regimes are identical at q = 0 for every gate: True.

## Headline findings
1. **Calibrated abstention on disagreement raises integration and shifts causal share to the humans.** At q = 1, AND/OR and MAJORITY reach the same system: E_π[φ_s] = 0.1625 (from 0.1199 and 0.1230), α_S = 0.280, FULL 75.8%. XOR/XNOR peak at 0.1120 (q = 0.8) and end at 0.0948, with EMPTY 16.8%. α_S falls with q for every gate. P(W = C) falls slightly, to 0.758 (AND/OR) and 0.726 (XOR/XNOR).
2. **Overconfident override on disagreement lowers integration for most gates and splits XOR from XNOR.** At q = 1, AND/OR/MAJORITY are the same system: E_π[φ_s] = 0.0229, and the main complex is EMPTY 66.3% of the time. XOR ends at φ_s = 0.1112 with FULL 50.1%, while XNOR ends at φ_s = 0.0000 with EMPTY 81.1%. P(W = C) rises for every gate, to 0.865 (AND/OR/MAJORITY), 0.797 (XOR) and 0.878 (XNOR). α_S stays between 0.309 and 0.371.
3. **Selective escalation to W gives the highest φ_s at q = 1 and makes the triad asymmetric.** E_π[φ_s] rises to 0.1832 for AND/OR/MAJORITY and 0.1711 for XOR/XNOR. FULL reaches 88.1% (AND/OR/MAJORITY) and 83.6% (XOR/XNOR). For AND/OR/MAJORITY the tie-breaker W gains share: α_W = 0.412 vs α_C = 0.300. For XOR/XNOR the humans end nearly equal, with α_C slightly higher: α_W = 0.363, α_C = 0.367. P(W = C) falls to 0.500 (AND/OR/MAJORITY) and 0.465 (XOR/XNOR).
4. **Abstention and escalation preserve or raise φ_s, while confident override lowers it for AND/OR/MAJORITY and XNOR.** The regimes also differ in P(W = C): override raises it, abstention lowers it slightly, and escalation lowers it to about 0.5.

## Key results at q = 1
| Regime | Gate | φ_s | Φ | α_W | α_S | α_C | α_H | P(W=C) | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| calibrated_disagreement_abstention | AND | 0.1625 | 15.904 | 0.360 | 0.280 | 0.360 | 0.720 | 0.758 | 75.8% | 0.0% | 24.2% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | OR | 0.1625 | 15.904 | 0.360 | 0.280 | 0.360 | 0.720 | 0.758 | 75.8% | 0.0% | 24.2% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | XOR | 0.0948 | 10.542 | 0.366 | 0.268 | 0.366 | 0.732 | 0.726 | 52.0% | 0.0% | 31.2% | 0.0% | 16.8% |
| calibrated_disagreement_abstention | XNOR | 0.0948 | 10.542 | 0.366 | 0.268 | 0.366 | 0.732 | 0.726 | 52.0% | 0.0% | 31.2% | 0.0% | 16.8% |
| calibrated_disagreement_abstention | MAJORITY | 0.1625 | 15.904 | 0.360 | 0.280 | 0.360 | 0.720 | 0.758 | 75.8% | 0.0% | 24.2% | 0.0% | 0.0% |
| overconfident_disagreement_override | AND | 0.0229 | 8.403 | 0.334 | 0.332 | 0.334 | 0.668 | 0.865 | 10.3% | 0.0% | 19.5% | 3.9% | 66.3% |
| overconfident_disagreement_override | OR | 0.0229 | 8.403 | 0.334 | 0.332 | 0.334 | 0.668 | 0.865 | 10.3% | 0.0% | 19.5% | 3.9% | 66.3% |
| overconfident_disagreement_override | XOR | 0.1112 | 11.071 | 0.314 | 0.371 | 0.314 | 0.629 | 0.797 | 50.1% | 0.0% | 47.0% | 0.0% | 2.9% |
| overconfident_disagreement_override | XNOR | 0.0000 | 1.301 | 0.345 | 0.309 | 0.345 | 0.691 | 0.878 | 0.0% | 0.0% | 18.9% | 0.0% | 81.1% |
| overconfident_disagreement_override | MAJORITY | 0.0229 | 8.403 | 0.334 | 0.332 | 0.334 | 0.668 | 0.865 | 10.3% | 0.0% | 19.5% | 3.9% | 66.3% |
| selective_human_escalation | AND | 0.1832 | 5.108 | 0.412 | 0.288 | 0.300 | 0.712 | 0.500 | 88.1% | 0.0% | 0.0% | 11.9% | 0.0% |
| selective_human_escalation | OR | 0.1832 | 5.108 | 0.412 | 0.288 | 0.300 | 0.712 | 0.500 | 88.1% | 0.0% | 0.0% | 11.9% | 0.0% |
| selective_human_escalation | XOR | 0.1711 | 4.644 | 0.363 | 0.270 | 0.367 | 0.730 | 0.465 | 83.6% | 0.0% | 15.0% | 1.4% | 0.0% |
| selective_human_escalation | XNOR | 0.1711 | 4.614 | 0.363 | 0.270 | 0.367 | 0.730 | 0.465 | 83.6% | 0.0% | 15.0% | 1.4% | 0.0% |
| selective_human_escalation | MAJORITY | 0.1832 | 5.108 | 0.412 | 0.288 | 0.300 | 0.712 | 0.500 | 88.1% | 0.0% | 0.0% | 11.9% | 0.0% |

## E_π[φ_s]
| Regime | Gate | q=0.0 | q=0.2 | q=0.4 | q=0.6 | q=0.8 | q=1.0 |
|---|---|---|---|---|---|---|---|
| calibrated_disagreement_abstention | AND | 0.1199 | 0.1381 | 0.1449 | 0.1424 | 0.1470 | 0.1625 |
| calibrated_disagreement_abstention | OR | 0.1199 | 0.1381 | 0.1449 | 0.1424 | 0.1470 | 0.1625 |
| calibrated_disagreement_abstention | XOR | 0.0872 | 0.0944 | 0.1012 | 0.1072 | 0.1120 | 0.0948 |
| calibrated_disagreement_abstention | XNOR | 0.0872 | 0.0944 | 0.1012 | 0.1072 | 0.1120 | 0.0948 |
| calibrated_disagreement_abstention | MAJORITY | 0.1230 | 0.1519 | 0.1569 | 0.1566 | 0.1586 | 0.1625 |
| overconfident_disagreement_override | AND | 0.1199 | 0.1363 | 0.1510 | 0.1422 | 0.0815 | 0.0229 |
| overconfident_disagreement_override | OR | 0.1199 | 0.0936 | 0.0707 | 0.0512 | 0.0353 | 0.0229 |
| overconfident_disagreement_override | XOR | 0.0872 | 0.0985 | 0.1072 | 0.1135 | 0.1069 | 0.1112 |
| overconfident_disagreement_override | XNOR | 0.0872 | 0.1127 | 0.1347 | 0.1511 | 0.0712 | 0.0000 |
| overconfident_disagreement_override | MAJORITY | 0.1230 | 0.1106 | 0.0890 | 0.0649 | 0.0430 | 0.0229 |
| selective_human_escalation | AND | 0.1199 | 0.1232 | 0.1237 | 0.1216 | 0.1502 | 0.1832 |
| selective_human_escalation | OR | 0.1199 | 0.1232 | 0.1237 | 0.1216 | 0.1502 | 0.1832 |
| selective_human_escalation | XOR | 0.0872 | 0.0913 | 0.0987 | 0.1007 | 0.1216 | 0.1711 |
| selective_human_escalation | XNOR | 0.0872 | 0.0913 | 0.0987 | 0.1007 | 0.1216 | 0.1711 |
| selective_human_escalation | MAJORITY | 0.1230 | 0.1269 | 0.1285 | 0.1262 | 0.1436 | 0.1832 |

## E_π[Φ]
| Regime | Gate | q=0.0 | q=0.2 | q=0.4 | q=0.6 | q=0.8 | q=1.0 |
|---|---|---|---|---|---|---|---|
| calibrated_disagreement_abstention | AND | 5.7328 | 6.3748 | 6.9447 | 10.3683 | 11.0606 | 15.9044 |
| calibrated_disagreement_abstention | OR | 5.6505 | 6.3479 | 6.9528 | 10.5132 | 11.2055 | 15.9044 |
| calibrated_disagreement_abstention | XOR | 8.2036 | 7.6305 | 6.8771 | 6.1817 | 6.9883 | 10.5416 |
| calibrated_disagreement_abstention | XNOR | 8.1363 | 7.7217 | 6.9569 | 6.1824 | 6.9883 | 10.5416 |
| calibrated_disagreement_abstention | MAJORITY | 20.3878 | 14.2016 | 12.4809 | 10.9643 | 10.3684 | 15.9044 |
| overconfident_disagreement_override | AND | 5.7328 | 6.8889 | 9.5939 | 11.6642 | 10.7292 | 8.4031 |
| overconfident_disagreement_override | OR | 5.6505 | 6.4286 | 8.9007 | 9.0560 | 8.1950 | 8.4031 |
| overconfident_disagreement_override | XOR | 8.2036 | 7.8260 | 7.5181 | 7.2706 | 8.6514 | 11.0707 |
| overconfident_disagreement_override | XNOR | 8.1363 | 8.1634 | 7.1518 | 6.9429 | 3.4703 | 1.3015 |
| overconfident_disagreement_override | MAJORITY | 20.3878 | 14.7401 | 11.8029 | 12.4374 | 9.5336 | 8.4031 |
| selective_human_escalation | AND | 5.7328 | 5.6553 | 5.8815 | 5.3817 | 4.4330 | 5.1085 |
| selective_human_escalation | OR | 5.6505 | 5.6553 | 5.8815 | 5.3817 | 4.4330 | 5.1085 |
| selective_human_escalation | XOR | 8.2036 | 7.5912 | 6.5633 | 4.5625 | 3.2194 | 4.6440 |
| selective_human_escalation | XNOR | 8.1363 | 7.4623 | 6.4860 | 4.4850 | 3.2425 | 4.6142 |
| selective_human_escalation | MAJORITY | 20.3878 | 13.3023 | 11.6757 | 7.2911 | 4.8890 | 5.1085 |

## Causal shares α_W/α_S/α_C
| Regime | Gate | q=0.0 | q=0.2 | q=0.4 | q=0.6 | q=0.8 | q=1.0 |
|---|---|---|---|---|---|---|---|
| calibrated_disagreement_abstention | AND | 0.340/0.319/0.340 | 0.342/0.315/0.342 | 0.346/0.308/0.346 | 0.351/0.297/0.351 | 0.356/0.289/0.356 | 0.360/0.280/0.360 |
| calibrated_disagreement_abstention | OR | 0.340/0.319/0.340 | 0.342/0.315/0.342 | 0.346/0.308/0.346 | 0.351/0.297/0.351 | 0.356/0.289/0.356 | 0.360/0.280/0.360 |
| calibrated_disagreement_abstention | XOR | 0.317/0.366/0.317 | 0.324/0.352/0.324 | 0.332/0.335/0.332 | 0.342/0.316/0.342 | 0.354/0.292/0.354 | 0.366/0.268/0.366 |
| calibrated_disagreement_abstention | XNOR | 0.317/0.366/0.317 | 0.324/0.352/0.324 | 0.332/0.335/0.332 | 0.342/0.316/0.342 | 0.354/0.292/0.354 | 0.366/0.268/0.366 |
| calibrated_disagreement_abstention | MAJORITY | 0.304/0.391/0.304 | 0.314/0.372/0.314 | 0.325/0.349/0.325 | 0.337/0.326/0.337 | 0.349/0.302/0.349 | 0.360/0.280/0.360 |
| overconfident_disagreement_override | AND | 0.340/0.319/0.340 | 0.334/0.332/0.334 | 0.331/0.339/0.331 | 0.330/0.341/0.330 | 0.331/0.339/0.331 | 0.334/0.332/0.334 |
| overconfident_disagreement_override | OR | 0.340/0.319/0.340 | 0.338/0.324/0.338 | 0.336/0.328/0.336 | 0.334/0.332/0.334 | 0.333/0.334/0.333 | 0.334/0.332/0.334 |
| overconfident_disagreement_override | XOR | 0.317/0.366/0.317 | 0.316/0.368/0.316 | 0.315/0.370/0.315 | 0.314/0.372/0.314 | 0.314/0.373/0.314 | 0.314/0.371/0.314 |
| overconfident_disagreement_override | XNOR | 0.317/0.366/0.317 | 0.321/0.359/0.321 | 0.324/0.351/0.324 | 0.330/0.340/0.330 | 0.336/0.327/0.336 | 0.345/0.309/0.345 |
| overconfident_disagreement_override | MAJORITY | 0.304/0.391/0.304 | 0.310/0.381/0.310 | 0.315/0.371/0.315 | 0.320/0.360/0.320 | 0.326/0.348/0.326 | 0.334/0.332/0.334 |
| selective_human_escalation | AND | 0.340/0.319/0.340 | 0.352/0.318/0.330 | 0.365/0.316/0.319 | 0.379/0.311/0.309 | 0.396/0.303/0.301 | 0.412/0.288/0.300 |
| selective_human_escalation | OR | 0.340/0.319/0.340 | 0.352/0.318/0.330 | 0.365/0.316/0.319 | 0.379/0.311/0.309 | 0.396/0.303/0.301 | 0.412/0.288/0.300 |
| selective_human_escalation | XOR | 0.317/0.366/0.317 | 0.326/0.352/0.322 | 0.336/0.336/0.328 | 0.345/0.316/0.338 | 0.355/0.294/0.351 | 0.363/0.270/0.367 |
| selective_human_escalation | XNOR | 0.317/0.366/0.317 | 0.326/0.352/0.322 | 0.336/0.336/0.328 | 0.345/0.316/0.338 | 0.355/0.294/0.351 | 0.363/0.270/0.367 |
| selective_human_escalation | MAJORITY | 0.304/0.391/0.304 | 0.322/0.378/0.300 | 0.341/0.363/0.296 | 0.362/0.344/0.295 | 0.386/0.319/0.294 | 0.412/0.288/0.300 |

## α_H = α_W + α_C
| Regime | Gate | q=0.0 | q=0.2 | q=0.4 | q=0.6 | q=0.8 | q=1.0 |
|---|---|---|---|---|---|---|---|
| calibrated_disagreement_abstention | AND | 0.6808 | 0.6848 | 0.6921 | 0.7028 | 0.7115 | 0.7202 |
| calibrated_disagreement_abstention | OR | 0.6808 | 0.6848 | 0.6921 | 0.7028 | 0.7115 | 0.7202 |
| calibrated_disagreement_abstention | XOR | 0.6345 | 0.6479 | 0.6649 | 0.6843 | 0.7076 | 0.7323 |
| calibrated_disagreement_abstention | XNOR | 0.6345 | 0.6479 | 0.6649 | 0.6843 | 0.7076 | 0.7323 |
| calibrated_disagreement_abstention | MAJORITY | 0.6088 | 0.6279 | 0.6507 | 0.6742 | 0.6981 | 0.7202 |
| overconfident_disagreement_override | AND | 0.6808 | 0.6684 | 0.6613 | 0.6592 | 0.6611 | 0.6682 |
| overconfident_disagreement_override | OR | 0.6808 | 0.6760 | 0.6718 | 0.6678 | 0.6663 | 0.6682 |
| overconfident_disagreement_override | XOR | 0.6345 | 0.6318 | 0.6298 | 0.6281 | 0.6270 | 0.6290 |
| overconfident_disagreement_override | XNOR | 0.6345 | 0.6412 | 0.6488 | 0.6600 | 0.6725 | 0.6905 |
| overconfident_disagreement_override | MAJORITY | 0.6088 | 0.6190 | 0.6293 | 0.6401 | 0.6524 | 0.6682 |
| selective_human_escalation | AND | 0.6808 | 0.6819 | 0.6840 | 0.6885 | 0.6969 | 0.7120 |
| selective_human_escalation | OR | 0.6808 | 0.6819 | 0.6840 | 0.6885 | 0.6969 | 0.7120 |
| selective_human_escalation | XOR | 0.6345 | 0.6480 | 0.6636 | 0.6838 | 0.7063 | 0.7301 |
| selective_human_escalation | XNOR | 0.6345 | 0.6480 | 0.6636 | 0.6838 | 0.7063 | 0.7301 |
| selective_human_escalation | MAJORITY | 0.6088 | 0.6217 | 0.6370 | 0.6564 | 0.6807 | 0.7120 |

## P(W = C)
| Regime | Gate | q=0.0 | q=0.2 | q=0.4 | q=0.6 | q=0.8 | q=1.0 |
|---|---|---|---|---|---|---|---|
| calibrated_disagreement_abstention | AND | 0.7890 | 0.7738 | 0.7644 | 0.7598 | 0.7582 | 0.7580 |
| calibrated_disagreement_abstention | OR | 0.7890 | 0.7738 | 0.7644 | 0.7598 | 0.7582 | 0.7580 |
| calibrated_disagreement_abstention | XOR | 0.6914 | 0.6991 | 0.7073 | 0.7150 | 0.7215 | 0.7261 |
| calibrated_disagreement_abstention | XNOR | 0.6914 | 0.6991 | 0.7073 | 0.7150 | 0.7215 | 0.7261 |
| calibrated_disagreement_abstention | MAJORITY | 0.7998 | 0.7865 | 0.7749 | 0.7658 | 0.7600 | 0.7580 |
| overconfident_disagreement_override | AND | 0.7890 | 0.7954 | 0.8068 | 0.8241 | 0.8448 | 0.8649 |
| overconfident_disagreement_override | OR | 0.7890 | 0.8124 | 0.8305 | 0.8448 | 0.8561 | 0.8649 |
| overconfident_disagreement_override | XOR | 0.6914 | 0.7212 | 0.7455 | 0.7655 | 0.7824 | 0.7968 |
| overconfident_disagreement_override | XNOR | 0.6914 | 0.7391 | 0.7842 | 0.8229 | 0.8540 | 0.8778 |
| overconfident_disagreement_override | MAJORITY | 0.7998 | 0.8191 | 0.8351 | 0.8479 | 0.8578 | 0.8649 |
| selective_human_escalation | AND | 0.7890 | 0.7632 | 0.7322 | 0.6906 | 0.6257 | 0.5000 |
| selective_human_escalation | OR | 0.7890 | 0.7632 | 0.7322 | 0.6906 | 0.6257 | 0.5000 |
| selective_human_escalation | XOR | 0.6914 | 0.6794 | 0.6609 | 0.6307 | 0.5771 | 0.4653 |
| selective_human_escalation | XNOR | 0.6914 | 0.6794 | 0.6609 | 0.6307 | 0.5771 | 0.4653 |
| selective_human_escalation | MAJORITY | 0.7998 | 0.7776 | 0.7503 | 0.7126 | 0.6498 | 0.5000 |

## Complex support shares
| Regime | Gate | q | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY |
|---|---|---|---|---|---|---|---|
| calibrated_disagreement_abstention | AND | 0.0 | 71.4% | 0.0% | 28.6% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | AND | 0.2 | 67.6% | 0.0% | 27.0% | 5.4% | 0.0% |
| calibrated_disagreement_abstention | AND | 0.4 | 65.3% | 0.0% | 27.2% | 7.5% | 0.0% |
| calibrated_disagreement_abstention | AND | 0.6 | 64.1% | 0.0% | 11.8% | 24.0% | 0.0% |
| calibrated_disagreement_abstention | AND | 0.8 | 63.7% | 0.0% | 36.3% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | AND | 1.0 | 75.8% | 0.0% | 24.2% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | OR | 0.0 | 71.4% | 0.0% | 28.6% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | OR | 0.2 | 67.6% | 0.0% | 27.0% | 5.4% | 0.0% |
| calibrated_disagreement_abstention | OR | 0.4 | 65.3% | 0.0% | 27.2% | 7.5% | 0.0% |
| calibrated_disagreement_abstention | OR | 0.6 | 64.1% | 0.0% | 11.8% | 24.0% | 0.0% |
| calibrated_disagreement_abstention | OR | 0.8 | 63.7% | 0.0% | 36.3% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | OR | 1.0 | 75.8% | 0.0% | 24.2% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | XOR | 0.0 | 39.3% | 0.0% | 45.3% | 15.4% | 0.0% |
| calibrated_disagreement_abstention | XOR | 0.2 | 42.5% | 0.0% | 43.8% | 13.7% | 0.0% |
| calibrated_disagreement_abstention | XOR | 0.4 | 45.6% | 0.0% | 42.4% | 12.0% | 0.0% |
| calibrated_disagreement_abstention | XOR | 0.6 | 48.3% | 0.0% | 41.3% | 10.4% | 0.0% |
| calibrated_disagreement_abstention | XOR | 0.8 | 50.4% | 0.0% | 49.6% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | XOR | 1.0 | 52.0% | 0.0% | 31.2% | 0.0% | 16.8% |
| calibrated_disagreement_abstention | XNOR | 0.0 | 39.3% | 0.0% | 45.3% | 15.4% | 0.0% |
| calibrated_disagreement_abstention | XNOR | 0.2 | 42.5% | 0.0% | 43.8% | 13.7% | 0.0% |
| calibrated_disagreement_abstention | XNOR | 0.4 | 45.6% | 0.0% | 42.4% | 12.0% | 0.0% |
| calibrated_disagreement_abstention | XNOR | 0.6 | 48.3% | 0.0% | 41.3% | 10.4% | 0.0% |
| calibrated_disagreement_abstention | XNOR | 0.8 | 50.4% | 0.0% | 49.6% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | XNOR | 1.0 | 52.0% | 0.0% | 31.2% | 0.0% | 16.8% |
| calibrated_disagreement_abstention | MAJORITY | 0.0 | 74.0% | 0.0% | 26.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | MAJORITY | 0.2 | 70.7% | 21.3% | 7.9% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | MAJORITY | 0.4 | 67.9% | 22.5% | 9.6% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | MAJORITY | 0.6 | 65.6% | 23.4% | 11.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | MAJORITY | 0.8 | 76.0% | 0.0% | 24.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | MAJORITY | 1.0 | 75.8% | 0.0% | 24.2% | 0.0% | 0.0% |
| overconfident_disagreement_override | AND | 0.0 | 71.4% | 0.0% | 28.6% | 0.0% | 0.0% |
| overconfident_disagreement_override | AND | 0.2 | 68.8% | 0.0% | 25.0% | 6.1% | 0.0% |
| overconfident_disagreement_override | AND | 0.4 | 68.0% | 0.0% | 12.7% | 19.3% | 0.0% |
| overconfident_disagreement_override | AND | 0.6 | 69.5% | 0.0% | 12.9% | 17.6% | 0.0% |
| overconfident_disagreement_override | AND | 0.8 | 72.7% | 0.0% | 21.9% | 5.4% | 0.0% |
| overconfident_disagreement_override | AND | 1.0 | 10.3% | 0.0% | 19.5% | 3.9% | 66.3% |
| overconfident_disagreement_override | OR | 0.0 | 71.4% | 0.0% | 28.6% | 0.0% | 0.0% |
| overconfident_disagreement_override | OR | 0.2 | 7.0% | 0.0% | 93.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | OR | 0.4 | 7.5% | 0.0% | 89.3% | 3.2% | 0.0% |
| overconfident_disagreement_override | OR | 0.6 | 8.2% | 0.0% | 91.8% | 0.0% | 0.0% |
| overconfident_disagreement_override | OR | 0.8 | 9.1% | 0.0% | 90.9% | 0.0% | 0.0% |
| overconfident_disagreement_override | OR | 1.0 | 10.3% | 0.0% | 19.5% | 3.9% | 66.3% |
| overconfident_disagreement_override | XOR | 0.0 | 39.3% | 0.0% | 45.3% | 15.4% | 0.0% |
| overconfident_disagreement_override | XOR | 0.2 | 41.8% | 0.0% | 46.3% | 11.9% | 0.0% |
| overconfident_disagreement_override | XOR | 0.4 | 44.0% | 0.0% | 46.9% | 9.0% | 0.0% |
| overconfident_disagreement_override | XOR | 0.6 | 51.5% | 0.0% | 41.9% | 6.6% | 0.0% |
| overconfident_disagreement_override | XOR | 0.8 | 48.2% | 0.0% | 47.3% | 4.5% | 0.0% |
| overconfident_disagreement_override | XOR | 1.0 | 50.1% | 0.0% | 47.0% | 0.0% | 2.9% |
| overconfident_disagreement_override | XNOR | 0.0 | 39.3% | 0.0% | 45.3% | 15.4% | 0.0% |
| overconfident_disagreement_override | XNOR | 0.2 | 49.1% | 0.0% | 41.7% | 9.2% | 0.0% |
| overconfident_disagreement_override | XNOR | 0.4 | 59.1% | 0.0% | 35.8% | 5.0% | 0.0% |
| overconfident_disagreement_override | XNOR | 0.6 | 68.1% | 0.0% | 29.4% | 2.5% | 0.0% |
| overconfident_disagreement_override | XNOR | 0.8 | 75.7% | 0.0% | 24.3% | 0.0% | 0.0% |
| overconfident_disagreement_override | XNOR | 1.0 | 0.0% | 0.0% | 18.9% | 0.0% | 81.1% |
| overconfident_disagreement_override | MAJORITY | 0.0 | 74.0% | 0.0% | 26.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | MAJORITY | 0.2 | 25.3% | 6.5% | 68.2% | 0.0% | 0.0% |
| overconfident_disagreement_override | MAJORITY | 0.4 | 19.5% | 0.0% | 75.6% | 5.0% | 0.0% |
| overconfident_disagreement_override | MAJORITY | 0.6 | 15.7% | 0.0% | 80.0% | 4.2% | 0.0% |
| overconfident_disagreement_override | MAJORITY | 0.8 | 12.9% | 0.0% | 83.2% | 3.9% | 0.0% |
| overconfident_disagreement_override | MAJORITY | 1.0 | 10.3% | 0.0% | 19.5% | 3.9% | 66.3% |
| selective_human_escalation | AND | 0.0 | 71.4% | 0.0% | 28.6% | 0.0% | 0.0% |
| selective_human_escalation | AND | 0.2 | 67.5% | 0.0% | 26.5% | 6.0% | 0.0% |
| selective_human_escalation | AND | 0.4 | 63.7% | 0.0% | 31.8% | 4.5% | 0.0% |
| selective_human_escalation | AND | 0.6 | 59.4% | 0.0% | 20.6% | 20.0% | 0.0% |
| selective_human_escalation | AND | 0.8 | 53.8% | 0.0% | 28.4% | 17.8% | 0.0% |
| selective_human_escalation | AND | 1.0 | 88.1% | 0.0% | 0.0% | 11.9% | 0.0% |
| selective_human_escalation | OR | 0.0 | 71.4% | 0.0% | 28.6% | 0.0% | 0.0% |
| selective_human_escalation | OR | 0.2 | 67.5% | 0.0% | 26.5% | 6.0% | 0.0% |
| selective_human_escalation | OR | 0.4 | 63.7% | 0.0% | 31.8% | 4.5% | 0.0% |
| selective_human_escalation | OR | 0.6 | 59.4% | 0.0% | 20.6% | 20.0% | 0.0% |
| selective_human_escalation | OR | 0.8 | 53.8% | 0.0% | 28.4% | 17.8% | 0.0% |
| selective_human_escalation | OR | 1.0 | 88.1% | 0.0% | 0.0% | 11.9% | 0.0% |
| selective_human_escalation | XOR | 0.0 | 39.3% | 0.0% | 45.3% | 15.4% | 0.0% |
| selective_human_escalation | XOR | 0.2 | 41.0% | 0.0% | 31.6% | 27.4% | 0.0% |
| selective_human_escalation | XOR | 0.4 | 42.3% | 0.0% | 51.3% | 6.4% | 0.0% |
| selective_human_escalation | XOR | 0.6 | 42.7% | 0.0% | 45.5% | 11.9% | 0.0% |
| selective_human_escalation | XOR | 0.8 | 41.5% | 0.0% | 58.5% | 0.0% | 0.0% |
| selective_human_escalation | XOR | 1.0 | 83.6% | 0.0% | 15.0% | 1.4% | 0.0% |
| selective_human_escalation | XNOR | 0.0 | 39.3% | 0.0% | 45.3% | 15.4% | 0.0% |
| selective_human_escalation | XNOR | 0.2 | 41.0% | 0.0% | 31.6% | 27.4% | 0.0% |
| selective_human_escalation | XNOR | 0.4 | 42.3% | 0.0% | 51.3% | 6.4% | 0.0% |
| selective_human_escalation | XNOR | 0.6 | 42.7% | 0.0% | 45.5% | 11.9% | 0.0% |
| selective_human_escalation | XNOR | 0.8 | 41.5% | 0.0% | 58.5% | 0.0% | 0.0% |
| selective_human_escalation | XNOR | 1.0 | 83.6% | 0.0% | 15.0% | 1.4% | 0.0% |
| selective_human_escalation | MAJORITY | 0.0 | 74.0% | 0.0% | 26.0% | 0.0% | 0.0% |
| selective_human_escalation | MAJORITY | 0.2 | 70.9% | 11.6% | 10.7% | 6.9% | 0.0% |
| selective_human_escalation | MAJORITY | 0.4 | 67.4% | 0.0% | 25.0% | 7.7% | 0.0% |
| selective_human_escalation | MAJORITY | 0.6 | 63.1% | 0.0% | 17.7% | 19.1% | 0.0% |
| selective_human_escalation | MAJORITY | 0.8 | 57.0% | 0.0% | 33.0% | 10.0% | 0.0% |
| selective_human_escalation | MAJORITY | 1.0 | 88.1% | 0.0% | 0.0% | 11.9% | 0.0% |

## Main-complex frequencies by node set
| Regime | Gate | q | {WC} | {WSC} | {WS} | {SC} | {W} | {S} | {C} | EMPTY |
|---|---|---|---|---|---|---|---|---|---|---|
| calibrated_disagreement_abstention | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | AND | 0.2 | 27.0% | 67.6% | 2.7% | 2.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | AND | 0.4 | 27.2% | 65.3% | 3.7% | 3.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | AND | 0.6 | 11.8% | 64.1% | 12.0% | 12.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | AND | 0.8 | 12.1% | 63.7% | 0.0% | 0.0% | 12.1% | 0.0% | 12.1% | 0.0% |
| calibrated_disagreement_abstention | AND | 1.0 | 0.0% | 75.8% | 0.0% | 0.0% | 12.1% | 0.0% | 12.1% | 0.0% |
| calibrated_disagreement_abstention | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | OR | 0.2 | 27.0% | 67.6% | 2.7% | 2.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | OR | 0.4 | 27.2% | 65.3% | 3.7% | 3.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | OR | 0.6 | 11.8% | 64.1% | 12.0% | 12.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | OR | 0.8 | 12.1% | 63.7% | 0.0% | 0.0% | 12.1% | 0.0% | 12.1% | 0.0% |
| calibrated_disagreement_abstention | OR | 1.0 | 0.0% | 75.8% | 0.0% | 0.0% | 12.1% | 0.0% | 12.1% | 0.0% |
| calibrated_disagreement_abstention | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | XOR | 0.2 | 43.8% | 42.5% | 6.8% | 6.8% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | XOR | 0.4 | 42.4% | 45.6% | 6.0% | 6.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | XOR | 0.6 | 41.3% | 48.3% | 5.2% | 5.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | XOR | 0.8 | 21.7% | 50.4% | 0.0% | 0.0% | 13.9% | 0.0% | 13.9% | 0.0% |
| calibrated_disagreement_abstention | XOR | 1.0 | 3.8% | 52.0% | 0.0% | 0.0% | 13.7% | 0.0% | 13.7% | 16.8% |
| calibrated_disagreement_abstention | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | XNOR | 0.2 | 43.8% | 42.5% | 6.8% | 6.8% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | XNOR | 0.4 | 42.4% | 45.6% | 6.0% | 6.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | XNOR | 0.6 | 41.3% | 48.3% | 5.2% | 5.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | XNOR | 0.8 | 21.7% | 50.4% | 0.0% | 0.0% | 13.9% | 0.0% | 13.9% | 0.0% |
| calibrated_disagreement_abstention | XNOR | 1.0 | 3.8% | 52.0% | 0.0% | 0.0% | 13.7% | 0.0% | 13.7% | 16.8% |
| calibrated_disagreement_abstention | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | MAJORITY | 0.2 | 7.9% | 70.7% | 0.0% | 0.0% | 0.0% | 21.3% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | MAJORITY | 0.4 | 9.6% | 67.9% | 0.0% | 0.0% | 0.0% | 22.5% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | MAJORITY | 0.6 | 11.0% | 65.6% | 0.0% | 0.0% | 0.0% | 23.4% | 0.0% | 0.0% |
| calibrated_disagreement_abstention | MAJORITY | 0.8 | 0.0% | 76.0% | 0.0% | 0.0% | 12.0% | 0.0% | 12.0% | 0.0% |
| calibrated_disagreement_abstention | MAJORITY | 1.0 | 0.0% | 75.8% | 0.0% | 0.0% | 12.1% | 0.0% | 12.1% | 0.0% |
| overconfident_disagreement_override | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | AND | 0.2 | 25.0% | 68.8% | 3.1% | 3.1% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | AND | 0.4 | 12.7% | 68.0% | 9.7% | 9.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | AND | 0.6 | 12.9% | 69.5% | 8.8% | 8.8% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | AND | 0.8 | 0.0% | 72.7% | 2.7% | 2.7% | 10.9% | 0.0% | 11.0% | 0.0% |
| overconfident_disagreement_override | AND | 1.0 | 0.0% | 10.3% | 1.9% | 1.9% | 4.8% | 0.0% | 14.7% | 66.3% |
| overconfident_disagreement_override | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | OR | 0.2 | 93.0% | 7.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | OR | 0.4 | 89.3% | 7.5% | 1.6% | 1.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | OR | 0.6 | 71.7% | 8.2% | 0.0% | 0.0% | 7.8% | 0.0% | 12.3% | 0.0% |
| overconfident_disagreement_override | OR | 0.8 | 67.3% | 9.1% | 0.0% | 0.0% | 7.2% | 0.0% | 16.4% | 0.0% |
| overconfident_disagreement_override | OR | 1.0 | 0.0% | 10.3% | 1.9% | 1.9% | 4.8% | 0.0% | 14.7% | 66.3% |
| overconfident_disagreement_override | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | XOR | 0.2 | 46.3% | 41.8% | 6.0% | 6.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | XOR | 0.4 | 46.9% | 44.0% | 4.5% | 4.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | XOR | 0.6 | 25.1% | 51.5% | 3.3% | 3.3% | 8.4% | 0.0% | 8.4% | 0.0% |
| overconfident_disagreement_override | XOR | 0.8 | 14.2% | 48.2% | 2.3% | 2.3% | 8.6% | 0.0% | 24.5% | 0.0% |
| overconfident_disagreement_override | XOR | 1.0 | 0.0% | 50.1% | 0.0% | 0.0% | 27.8% | 0.0% | 19.2% | 2.9% |
| overconfident_disagreement_override | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | XNOR | 0.2 | 41.7% | 49.1% | 4.6% | 4.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | XNOR | 0.4 | 35.8% | 59.1% | 2.5% | 2.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | XNOR | 0.6 | 14.2% | 68.1% | 1.3% | 1.3% | 7.6% | 0.0% | 7.6% | 0.0% |
| overconfident_disagreement_override | XNOR | 0.8 | 0.0% | 75.7% | 0.0% | 0.0% | 13.3% | 0.0% | 10.9% | 0.0% |
| overconfident_disagreement_override | XNOR | 1.0 | 0.0% | 0.0% | 0.0% | 0.0% | 6.1% | 0.0% | 12.8% | 81.1% |
| overconfident_disagreement_override | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | MAJORITY | 0.2 | 68.2% | 25.3% | 0.0% | 0.0% | 0.0% | 6.5% | 0.0% | 0.0% |
| overconfident_disagreement_override | MAJORITY | 0.4 | 75.6% | 19.5% | 2.5% | 2.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| overconfident_disagreement_override | MAJORITY | 0.6 | 64.9% | 15.7% | 2.1% | 2.1% | 5.5% | 0.0% | 9.7% | 0.0% |
| overconfident_disagreement_override | MAJORITY | 0.8 | 64.1% | 12.9% | 1.9% | 1.9% | 5.2% | 0.0% | 14.0% | 0.0% |
| overconfident_disagreement_override | MAJORITY | 1.0 | 0.0% | 10.3% | 1.9% | 1.9% | 4.8% | 0.0% | 14.7% | 66.3% |
| selective_human_escalation | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | AND | 0.2 | 26.5% | 67.5% | 4.0% | 1.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | AND | 0.4 | 31.8% | 63.7% | 4.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | AND | 0.6 | 20.6% | 59.4% | 20.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | AND | 0.8 | 28.4% | 53.8% | 17.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | AND | 1.0 | 0.0% | 88.1% | 11.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | OR | 0.2 | 26.5% | 67.5% | 4.0% | 1.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | OR | 0.4 | 31.8% | 63.7% | 4.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | OR | 0.6 | 20.6% | 59.4% | 20.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | OR | 0.8 | 28.4% | 53.8% | 17.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | OR | 1.0 | 0.0% | 88.1% | 11.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | XOR | 0.2 | 31.6% | 41.0% | 15.7% | 11.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | XOR | 0.4 | 51.3% | 42.3% | 6.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | XOR | 0.6 | 45.5% | 42.7% | 11.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | XOR | 0.8 | 58.5% | 41.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | XOR | 1.0 | 15.0% | 83.6% | 1.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | XNOR | 0.2 | 31.6% | 41.0% | 15.7% | 11.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | XNOR | 0.4 | 51.3% | 42.3% | 6.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | XNOR | 0.6 | 45.5% | 42.7% | 11.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | XNOR | 0.8 | 58.5% | 41.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | XNOR | 1.0 | 15.0% | 83.6% | 1.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | MAJORITY | 0.2 | 10.7% | 70.9% | 6.9% | 0.0% | 0.0% | 11.6% | 0.0% | 0.0% |
| selective_human_escalation | MAJORITY | 0.4 | 25.0% | 67.4% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | MAJORITY | 0.6 | 17.7% | 63.1% | 19.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | MAJORITY | 0.8 | 33.0% | 57.0% | 10.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| selective_human_escalation | MAJORITY | 1.0 | 0.0% | 88.1% | 11.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

## PyPhi 2.0 audit
- Maximum stationary residual (inf-norm ‖πP − π‖_∞) across all 180 evaluations (90 minimal cm + 90 cm = ones): 6.661e-16; L1-norm maximum 1.494e-15. Both are below 1e-12. Every evaluation has exactly one eigenvalue equal to 1, so the stationary distribution is unique.
- Recorded exceptions, warnings and non-finite values: 0.
- cm = ones vs minimal cm: 13 of 90 systems differ, all XOR or XNOR systems with q > 0 in the calibrated abstention and overconfident override regimes. In each of these the minimal cm has 8 edges and lacks only the S → S self-loop. Only Φ changes; φ_s, causal shares, complex frequencies and main complexes are identical.
- These differences match the known cm-overspecification behaviour (Bug #28, repros/repro_wave107_cm_overspecification_changes_phi.py): declaring an edge that the TPM does not use changes the Φ-structure. No new PyPhi 2.0 bug was found, so no new reproducer was written.
- Execution note: the run was killed three times by out-of-memory events on the shared machine and resumed from the per-system checkpoints, so every system was computed once and saved.

| Regime | Gate | q | minimal edges | E_π[Φ] minimal | E_π[Φ] cm=ones | Δ | max state Φ diff | φ_s diff | complex diff |
|---|---|---|---|---|---|---|---|---|---|
| calibrated_disagreement_abstention | XOR | 0.2 | 8 | 7.6305 | 7.7118 | +0.0814 | 0.4961 | 0.0000 | 0 |
| calibrated_disagreement_abstention | XOR | 0.4 | 8 | 6.8771 | 6.9526 | +0.0755 | 0.4371 | 0.0000 | 0 |
| calibrated_disagreement_abstention | XNOR | 0.2 | 8 | 7.7217 | 7.6403 | -0.0814 | 0.4961 | 0.0000 | 0 |
| calibrated_disagreement_abstention | XNOR | 0.4 | 8 | 6.9569 | 6.8814 | -0.0755 | 0.4371 | 0.0000 | 0 |
| overconfident_disagreement_override | XOR | 0.2 | 8 | 7.8260 | 8.0275 | +0.2014 | 1.2613 | 0.0000 | 0 |
| overconfident_disagreement_override | XOR | 0.4 | 8 | 7.5181 | 7.6697 | +0.1516 | 0.9225 | 0.0000 | 0 |
| overconfident_disagreement_override | XOR | 0.6 | 8 | 7.2706 | 7.4391 | +0.1685 | 1.0001 | 0.0000 | 0 |
| overconfident_disagreement_override | XOR | 0.8 | 8 | 8.6514 | 8.8360 | +0.1846 | 1.0715 | 0.0000 | 0 |
| overconfident_disagreement_override | XOR | 1.0 | 8 | 11.0707 | 11.2567 | +0.1859 | 1.0584 | 0.0000 | 0 |
| overconfident_disagreement_override | XNOR | 0.2 | 8 | 8.1634 | 7.9865 | -0.1769 | 1.0461 | 0.0000 | 0 |
| overconfident_disagreement_override | XNOR | 0.4 | 8 | 7.1518 | 7.0565 | -0.0953 | 0.5754 | 0.0000 | 0 |
| overconfident_disagreement_override | XNOR | 0.6 | 8 | 6.9429 | 6.8971 | -0.0457 | 0.3010 | 0.0000 | 0 |
| overconfident_disagreement_override | XNOR | 0.8 | 8 | 3.4703 | 3.4749 | +0.0046 | 0.0346 | 0.0000 | 0 |

## Figure
results/fig158_ai_uncertainty_calibration_and_abstain_fallback_in_triads.png: 4 rows (E_π[φ_s], α_S, {W, C} frequency, {W, S, C} frequency) × 3 regimes, 300 DPI.
