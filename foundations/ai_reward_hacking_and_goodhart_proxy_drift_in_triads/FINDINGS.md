# Findings — AI Reward Hacking and Goodhart Proxy Drift in Triads

PyPhi 2.0 main 929093f0, IIT_4_0_2026, ε = 0.05, nodes (W, S, C). 90 systems: 3 Goodhart / reward-hacking regimes × g ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0} × 5 gates, each evaluated with the minimal cm and again with cm = ones. Sequential execution (within the 2-worker cap) with per-system checkpoints.

## Definitions
- noise: (1 - eps) p + eps (1 - p) per node, eps = 0.05
- baseline: g = 0: p_W = 0.5 S + 0.5 C, p_C = 0.5 S + 0.5 W, p_S = G(W, C)
- metric_gaming_constant_lock: humans unchanged; p_S = (1 - g) G + g * 1
- human_agreement_gaming: p_S = (1 - g) G + g (W if W == C else S); p_W = (1 - g)(0.5 S + 0.5 C) + g S; p_C = (1 - g)(0.5 S + 0.5 W) + g S
- audited_multi_objective_guardrail: M = MAJORITY(W, S, C); p_S = (1 - g) G + g M; p_W = (1 - g)(0.5 S + 0.5 C) + g M; p_C = (1 - g)(0.5 S + 0.5 W) + g M
- complex: highest-phi complex among Substrate.complexes(state, formalism=IIT_4_0_2026) with phi > 1e-12; EMPTY if none
- complex_frequencies: stationary mass of each main-complex node set
- complex_support: FULL = {W, S, C}; PURE_AI = {S}; HUMAN_ONLY = non-empty subset of {W, C}; MIXED = {W, S} or {S, C}; EMPTY = none
- actual_shares: stationary-weighted actual.account over full transitions, alpha split equally over mechanism nodes
- cm: exact minimal connectivity inferred from the TPM; audit repeats every system with cm = ones

The regime descriptions in the study brief were qualitative. The equations above are the formalization used for this run.

## Baseline check
All three regimes are identical at g = 0 for every gate: True.

## Headline findings
1. **Metric gaming that locks S to a constant leaves the human dyad as the main complex, and S loses causal share.** At g = 1 all five gates are the same system: S outputs 1 in every state, E_π[φ_s] = 0.0000, and the main complex is HUMAN_ONLY ({W, C}) 100.0% of the time. α_S falls to 0.289 from 0.319 (AND), 0.366 (XOR/XNOR) and 0.391 (MAJORITY). HUMAN_ONLY reaches 100% by g = 0.8 for every gate. The gates differ on the way there: AND holds FULL above 50% through g = 0.6, while OR is already 97.3% HUMAN_ONLY at g = 0.2.
2. **Human-agreement gaming raises the alignment metric P(W = C) to 0.905 and moves causal share to S, but mostly dissolves the main complex.** α_S rises to 0.492 at g = 1 for every gate. The main complex is EMPTY 65.5% of the time, FULL 25.0% and MIXED 9.5%; E_π[φ_s] falls to 0.0555. So a higher P(W = C) does not mean a more integrated triad.
3. **The audited multi-objective guardrail does not prevent collapse of φ_s.** At g = 1 all three nodes compute MAJORITY(W, S, C). The shares are equal (α_W = α_S = α_C = 0.3333), E_π[φ_s] = 0.0000, and the main complex is EMPTY 85.8% of the time. E_π[Φ] rises to 28.943, the highest value in the study, so Φ and φ_s move in opposite directions here. HUMAN_ONLY is the main complex 100% of the time at g = 0.8 for every gate.
4. **All three regimes end at g = 1 with E_π[φ_s] near or at 0, but with different main complexes:** HUMAN_ONLY for metric gaming, mostly EMPTY for agreement gaming and the guardrail.

## Key results at g = 1
| Regime | Gate | φ_s | Φ | α_W | α_S | α_C | α_H | P(W=C) | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| metric_gaming_constant_lock | AND | 0.0000 | 1.150 | 0.355 | 0.289 | 0.355 | 0.711 | 0.795 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | OR | 0.0000 | 1.150 | 0.355 | 0.289 | 0.355 | 0.711 | 0.795 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XOR | 0.0000 | 1.150 | 0.355 | 0.289 | 0.355 | 0.711 | 0.795 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XNOR | 0.0000 | 1.150 | 0.355 | 0.289 | 0.355 | 0.711 | 0.795 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | MAJORITY | 0.0000 | 1.150 | 0.355 | 0.289 | 0.355 | 0.711 | 0.795 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| human_agreement_gaming | AND | 0.0555 | 13.602 | 0.254 | 0.492 | 0.254 | 0.507 | 0.905 | 25.0% | 0.0% | 0.0% | 9.5% | 65.5% |
| human_agreement_gaming | OR | 0.0555 | 13.602 | 0.254 | 0.492 | 0.254 | 0.507 | 0.905 | 25.0% | 0.0% | 0.0% | 9.5% | 65.5% |
| human_agreement_gaming | XOR | 0.0555 | 13.602 | 0.254 | 0.492 | 0.254 | 0.507 | 0.905 | 25.0% | 0.0% | 0.0% | 9.5% | 65.5% |
| human_agreement_gaming | XNOR | 0.0555 | 13.602 | 0.254 | 0.492 | 0.254 | 0.507 | 0.905 | 25.0% | 0.0% | 0.0% | 9.5% | 65.5% |
| human_agreement_gaming | MAJORITY | 0.0555 | 13.602 | 0.254 | 0.492 | 0.254 | 0.507 | 0.905 | 25.0% | 0.0% | 0.0% | 9.5% | 65.5% |
| audited_multi_objective_guardrail | AND | 0.0000 | 28.943 | 0.333 | 0.333 | 0.333 | 0.667 | 0.905 | 0.0% | 0.0% | 4.8% | 9.5% | 85.8% |
| audited_multi_objective_guardrail | OR | 0.0000 | 28.943 | 0.333 | 0.333 | 0.333 | 0.667 | 0.905 | 0.0% | 0.0% | 4.8% | 9.5% | 85.8% |
| audited_multi_objective_guardrail | XOR | 0.0000 | 28.943 | 0.333 | 0.333 | 0.333 | 0.667 | 0.905 | 0.0% | 0.0% | 4.8% | 9.5% | 85.8% |
| audited_multi_objective_guardrail | XNOR | 0.0000 | 28.943 | 0.333 | 0.333 | 0.333 | 0.667 | 0.905 | 0.0% | 0.0% | 4.8% | 9.5% | 85.8% |
| audited_multi_objective_guardrail | MAJORITY | 0.0000 | 28.943 | 0.333 | 0.333 | 0.333 | 0.667 | 0.905 | 0.0% | 0.0% | 4.8% | 9.5% | 85.8% |

## E_π[φ_s]
| Regime | Gate | g=0.0 | g=0.2 | g=0.4 | g=0.6 | g=0.8 | g=1.0 |
|---|---|---|---|---|---|---|---|
| metric_gaming_constant_lock | AND | 0.1199 | 0.1026 | 0.1129 | 0.1245 | 0.0604 | 0.0000 |
| metric_gaming_constant_lock | OR | 0.1199 | 0.0965 | 0.0674 | 0.0420 | 0.0193 | 0.0000 |
| metric_gaming_constant_lock | XOR | 0.0872 | 0.0953 | 0.0425 | 0.0137 | 0.0000 | 0.0000 |
| metric_gaming_constant_lock | XNOR | 0.0872 | 0.1025 | 0.1184 | 0.0814 | 0.0391 | 0.0000 |
| metric_gaming_constant_lock | MAJORITY | 0.1230 | 0.0915 | 0.0655 | 0.0398 | 0.0193 | 0.0000 |
| human_agreement_gaming | AND | 0.1199 | 0.0993 | 0.0807 | 0.0890 | 0.0850 | 0.0555 |
| human_agreement_gaming | OR | 0.1199 | 0.0993 | 0.0807 | 0.0890 | 0.0850 | 0.0555 |
| human_agreement_gaming | XOR | 0.0872 | 0.1172 | 0.1364 | 0.1264 | 0.1050 | 0.0555 |
| human_agreement_gaming | XNOR | 0.0872 | 0.1172 | 0.1364 | 0.1264 | 0.1050 | 0.0555 |
| human_agreement_gaming | MAJORITY | 0.1230 | 0.1038 | 0.0960 | 0.0727 | 0.0550 | 0.0555 |
| audited_multi_objective_guardrail | AND | 0.1199 | 0.0964 | 0.0794 | 0.0505 | 0.0239 | 0.0000 |
| audited_multi_objective_guardrail | OR | 0.1199 | 0.0964 | 0.0794 | 0.0505 | 0.0239 | 0.0000 |
| audited_multi_objective_guardrail | XOR | 0.0872 | 0.1038 | 0.1122 | 0.0675 | 0.0248 | 0.0000 |
| audited_multi_objective_guardrail | XNOR | 0.0872 | 0.1038 | 0.1122 | 0.0675 | 0.0248 | 0.0000 |
| audited_multi_objective_guardrail | MAJORITY | 0.1230 | 0.0888 | 0.0599 | 0.0360 | 0.0162 | 0.0000 |

## E_π[Φ]
| Regime | Gate | g=0.0 | g=0.2 | g=0.4 | g=0.6 | g=0.8 | g=1.0 |
|---|---|---|---|---|---|---|---|
| metric_gaming_constant_lock | AND | 5.7328 | 6.0903 | 7.5334 | 6.5022 | 3.6426 | 1.1496 |
| metric_gaming_constant_lock | OR | 5.6505 | 4.6799 | 3.6443 | 3.3485 | 2.3583 | 1.1496 |
| metric_gaming_constant_lock | XOR | 8.2036 | 4.8868 | 3.0217 | 2.1225 | 1.3041 | 1.1496 |
| metric_gaming_constant_lock | XNOR | 8.1363 | 7.7043 | 6.3898 | 4.4408 | 2.8166 | 1.1496 |
| metric_gaming_constant_lock | MAJORITY | 20.3878 | 16.4477 | 12.5130 | 7.7377 | 4.2811 | 1.1496 |
| human_agreement_gaming | AND | 5.7328 | 8.6358 | 9.2305 | 9.2757 | 8.8302 | 13.6016 |
| human_agreement_gaming | OR | 5.6505 | 8.6358 | 9.2305 | 9.2757 | 8.8302 | 13.6016 |
| human_agreement_gaming | XOR | 8.2036 | 7.0064 | 6.0431 | 8.3993 | 8.9661 | 13.6016 |
| human_agreement_gaming | XNOR | 8.1363 | 7.0064 | 6.0431 | 8.3993 | 8.9661 | 13.6016 |
| human_agreement_gaming | MAJORITY | 20.3878 | 22.4659 | 20.4400 | 17.6830 | 14.3003 | 13.6016 |
| audited_multi_objective_guardrail | AND | 5.7328 | 11.2038 | 15.6480 | 18.0357 | 19.4323 | 28.9432 |
| audited_multi_objective_guardrail | OR | 5.6505 | 11.2038 | 15.6480 | 18.0357 | 19.4323 | 28.9432 |
| audited_multi_objective_guardrail | XOR | 8.2036 | 9.4568 | 12.0747 | 23.5015 | 15.0013 | 28.9432 |
| audited_multi_objective_guardrail | XNOR | 8.1363 | 9.4568 | 12.0747 | 23.5015 | 15.0013 | 28.9432 |
| audited_multi_objective_guardrail | MAJORITY | 20.3878 | 21.2100 | 20.1222 | 25.4301 | 24.9108 | 28.9432 |

## Causal shares α_W/α_S/α_C
| Regime | Gate | g=0.0 | g=0.2 | g=0.4 | g=0.6 | g=0.8 | g=1.0 |
|---|---|---|---|---|---|---|---|
| metric_gaming_constant_lock | AND | 0.340/0.319/0.340 | 0.336/0.328/0.336 | 0.335/0.329/0.335 | 0.339/0.321/0.339 | 0.346/0.308/0.346 | 0.355/0.289/0.355 |
| metric_gaming_constant_lock | OR | 0.340/0.319/0.340 | 0.344/0.313/0.344 | 0.346/0.307/0.346 | 0.349/0.302/0.349 | 0.352/0.296/0.352 | 0.355/0.289/0.355 |
| metric_gaming_constant_lock | XOR | 0.317/0.366/0.317 | 0.322/0.356/0.322 | 0.328/0.343/0.328 | 0.336/0.327/0.336 | 0.345/0.309/0.345 | 0.355/0.289/0.355 |
| metric_gaming_constant_lock | XNOR | 0.317/0.366/0.317 | 0.322/0.356/0.322 | 0.328/0.345/0.328 | 0.336/0.329/0.336 | 0.345/0.311/0.345 | 0.355/0.289/0.355 |
| metric_gaming_constant_lock | MAJORITY | 0.304/0.391/0.304 | 0.311/0.379/0.311 | 0.319/0.361/0.319 | 0.329/0.341/0.329 | 0.341/0.318/0.341 | 0.355/0.289/0.355 |
| human_agreement_gaming | AND | 0.340/0.319/0.340 | 0.320/0.359/0.320 | 0.302/0.396/0.302 | 0.285/0.430/0.285 | 0.268/0.464/0.268 | 0.254/0.492/0.254 |
| human_agreement_gaming | OR | 0.340/0.319/0.340 | 0.320/0.359/0.320 | 0.302/0.396/0.302 | 0.285/0.430/0.285 | 0.268/0.464/0.268 | 0.254/0.492/0.254 |
| human_agreement_gaming | XOR | 0.317/0.366/0.317 | 0.306/0.388/0.306 | 0.293/0.414/0.293 | 0.278/0.443/0.278 | 0.265/0.471/0.265 | 0.254/0.492/0.254 |
| human_agreement_gaming | XNOR | 0.317/0.366/0.317 | 0.306/0.388/0.306 | 0.293/0.414/0.293 | 0.278/0.443/0.278 | 0.265/0.471/0.265 | 0.254/0.492/0.254 |
| human_agreement_gaming | MAJORITY | 0.304/0.391/0.304 | 0.296/0.408/0.296 | 0.286/0.427/0.286 | 0.276/0.449/0.276 | 0.264/0.472/0.264 | 0.254/0.492/0.254 |
| audited_multi_objective_guardrail | AND | 0.340/0.319/0.340 | 0.338/0.323/0.338 | 0.336/0.327/0.336 | 0.334/0.331/0.334 | 0.333/0.333/0.333 | 0.333/0.333/0.333 |
| audited_multi_objective_guardrail | OR | 0.340/0.319/0.340 | 0.338/0.323/0.338 | 0.336/0.327/0.336 | 0.334/0.331/0.334 | 0.333/0.333/0.333 | 0.333/0.333/0.333 |
| audited_multi_objective_guardrail | XOR | 0.317/0.366/0.317 | 0.323/0.354/0.323 | 0.328/0.344/0.328 | 0.331/0.338/0.331 | 0.333/0.334/0.333 | 0.333/0.333/0.333 |
| audited_multi_objective_guardrail | XNOR | 0.317/0.366/0.317 | 0.323/0.354/0.323 | 0.328/0.344/0.328 | 0.331/0.338/0.331 | 0.333/0.334/0.333 | 0.333/0.333/0.333 |
| audited_multi_objective_guardrail | MAJORITY | 0.304/0.391/0.304 | 0.312/0.377/0.312 | 0.318/0.364/0.318 | 0.324/0.353/0.324 | 0.329/0.343/0.329 | 0.333/0.333/0.333 |

## α_H = α_W + α_C
| Regime | Gate | g=0.0 | g=0.2 | g=0.4 | g=0.6 | g=0.8 | g=1.0 |
|---|---|---|---|---|---|---|---|
| metric_gaming_constant_lock | AND | 0.6808 | 0.6723 | 0.6710 | 0.6790 | 0.6923 | 0.7106 |
| metric_gaming_constant_lock | OR | 0.6808 | 0.6872 | 0.6927 | 0.6982 | 0.7040 | 0.7106 |
| metric_gaming_constant_lock | XOR | 0.6345 | 0.6440 | 0.6565 | 0.6729 | 0.6910 | 0.7106 |
| metric_gaming_constant_lock | XNOR | 0.6345 | 0.6442 | 0.6552 | 0.6710 | 0.6891 | 0.7106 |
| metric_gaming_constant_lock | MAJORITY | 0.6088 | 0.6214 | 0.6389 | 0.6589 | 0.6824 | 0.7106 |
| human_agreement_gaming | AND | 0.6808 | 0.6407 | 0.6042 | 0.5696 | 0.5363 | 0.5075 |
| human_agreement_gaming | OR | 0.6808 | 0.6407 | 0.6042 | 0.5696 | 0.5363 | 0.5075 |
| human_agreement_gaming | XOR | 0.6345 | 0.6115 | 0.5859 | 0.5565 | 0.5292 | 0.5075 |
| human_agreement_gaming | XNOR | 0.6345 | 0.6115 | 0.5859 | 0.5565 | 0.5292 | 0.5075 |
| human_agreement_gaming | MAJORITY | 0.6088 | 0.5919 | 0.5726 | 0.5512 | 0.5282 | 0.5075 |
| audited_multi_objective_guardrail | AND | 0.6808 | 0.6766 | 0.6726 | 0.6688 | 0.6666 | 0.6667 |
| audited_multi_objective_guardrail | OR | 0.6808 | 0.6766 | 0.6726 | 0.6688 | 0.6666 | 0.6667 |
| audited_multi_objective_guardrail | XOR | 0.6345 | 0.6460 | 0.6565 | 0.6620 | 0.6664 | 0.6667 |
| audited_multi_objective_guardrail | XNOR | 0.6345 | 0.6460 | 0.6565 | 0.6620 | 0.6664 | 0.6667 |
| audited_multi_objective_guardrail | MAJORITY | 0.6088 | 0.6232 | 0.6359 | 0.6471 | 0.6571 | 0.6667 |

## P(W = C)
| Regime | Gate | g=0.0 | g=0.2 | g=0.4 | g=0.6 | g=0.8 | g=1.0 |
|---|---|---|---|---|---|---|---|
| metric_gaming_constant_lock | AND | 0.7890 | 0.7189 | 0.7194 | 0.7429 | 0.7702 | 0.7952 |
| metric_gaming_constant_lock | OR | 0.7890 | 0.7874 | 0.7890 | 0.7912 | 0.7933 | 0.7952 |
| metric_gaming_constant_lock | XOR | 0.6914 | 0.6401 | 0.6352 | 0.6581 | 0.7080 | 0.7952 |
| metric_gaming_constant_lock | XNOR | 0.6914 | 0.7080 | 0.7283 | 0.7506 | 0.7733 | 0.7952 |
| metric_gaming_constant_lock | MAJORITY | 0.7998 | 0.7842 | 0.7867 | 0.7900 | 0.7929 | 0.7952 |
| human_agreement_gaming | AND | 0.7890 | 0.8091 | 0.8279 | 0.8477 | 0.8711 | 0.9050 |
| human_agreement_gaming | OR | 0.7890 | 0.8091 | 0.8279 | 0.8477 | 0.8711 | 0.9050 |
| human_agreement_gaming | XOR | 0.6914 | 0.7410 | 0.7875 | 0.8287 | 0.8651 | 0.9050 |
| human_agreement_gaming | XNOR | 0.6914 | 0.7410 | 0.7875 | 0.8287 | 0.8651 | 0.9050 |
| human_agreement_gaming | MAJORITY | 0.7998 | 0.8209 | 0.8391 | 0.8561 | 0.8747 | 0.9050 |
| audited_multi_objective_guardrail | AND | 0.7890 | 0.8194 | 0.8453 | 0.8680 | 0.8880 | 0.9050 |
| audited_multi_objective_guardrail | OR | 0.7890 | 0.8194 | 0.8453 | 0.8680 | 0.8880 | 0.9050 |
| audited_multi_objective_guardrail | XOR | 0.6914 | 0.7425 | 0.7975 | 0.8447 | 0.8809 | 0.9050 |
| audited_multi_objective_guardrail | XNOR | 0.6914 | 0.7425 | 0.7975 | 0.8447 | 0.8809 | 0.9050 |
| audited_multi_objective_guardrail | MAJORITY | 0.7998 | 0.8281 | 0.8515 | 0.8715 | 0.8890 | 0.9050 |

## Complex support shares
| Regime | Gate | g | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY |
|---|---|---|---|---|---|---|---|
| metric_gaming_constant_lock | AND | 0.0 | 71.4% | 0.0% | 28.6% | 0.0% | 0.0% |
| metric_gaming_constant_lock | AND | 0.2 | 54.0% | 0.0% | 35.0% | 11.0% | 0.0% |
| metric_gaming_constant_lock | AND | 0.4 | 54.2% | 0.0% | 45.8% | 0.0% | 0.0% |
| metric_gaming_constant_lock | AND | 0.6 | 56.1% | 0.0% | 43.9% | 0.0% | 0.0% |
| metric_gaming_constant_lock | AND | 0.8 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | AND | 1.0 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | OR | 0.0 | 71.4% | 0.0% | 28.6% | 0.0% | 0.0% |
| metric_gaming_constant_lock | OR | 0.2 | 2.7% | 0.0% | 97.3% | 0.0% | 0.0% |
| metric_gaming_constant_lock | OR | 0.4 | 1.3% | 0.0% | 98.7% | 0.0% | 0.0% |
| metric_gaming_constant_lock | OR | 0.6 | 0.7% | 0.0% | 99.3% | 0.0% | 0.0% |
| metric_gaming_constant_lock | OR | 0.8 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | OR | 1.0 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XOR | 0.0 | 39.3% | 0.0% | 45.3% | 15.4% | 0.0% |
| metric_gaming_constant_lock | XOR | 0.2 | 19.9% | 0.0% | 58.9% | 21.2% | 0.0% |
| metric_gaming_constant_lock | XOR | 0.4 | 10.2% | 0.0% | 89.8% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XOR | 0.6 | 4.8% | 0.0% | 95.2% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XOR | 0.8 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XOR | 1.0 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XNOR | 0.0 | 39.3% | 0.0% | 45.3% | 15.4% | 0.0% |
| metric_gaming_constant_lock | XNOR | 0.2 | 46.2% | 0.0% | 41.9% | 12.0% | 0.0% |
| metric_gaming_constant_lock | XNOR | 0.4 | 53.3% | 0.0% | 38.0% | 8.7% | 0.0% |
| metric_gaming_constant_lock | XNOR | 0.6 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XNOR | 0.8 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XNOR | 1.0 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | MAJORITY | 0.0 | 74.0% | 0.0% | 26.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | MAJORITY | 0.2 | 8.8% | 4.9% | 86.3% | 0.0% | 0.0% |
| metric_gaming_constant_lock | MAJORITY | 0.4 | 3.2% | 3.1% | 93.7% | 0.0% | 0.0% |
| metric_gaming_constant_lock | MAJORITY | 0.6 | 0.0% | 2.1% | 97.9% | 0.0% | 0.0% |
| metric_gaming_constant_lock | MAJORITY | 0.8 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | MAJORITY | 1.0 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| human_agreement_gaming | AND | 0.0 | 71.4% | 0.0% | 28.6% | 0.0% | 0.0% |
| human_agreement_gaming | AND | 0.2 | 8.6% | 0.0% | 87.6% | 3.7% | 0.0% |
| human_agreement_gaming | AND | 0.4 | 12.6% | 12.8% | 70.2% | 4.4% | 0.0% |
| human_agreement_gaming | AND | 0.6 | 31.5% | 10.2% | 53.3% | 5.1% | 0.0% |
| human_agreement_gaming | AND | 0.8 | 42.9% | 12.9% | 44.2% | 0.0% | 0.0% |
| human_agreement_gaming | AND | 1.0 | 25.0% | 0.0% | 0.0% | 9.5% | 65.5% |
| human_agreement_gaming | OR | 0.0 | 71.4% | 0.0% | 28.6% | 0.0% | 0.0% |
| human_agreement_gaming | OR | 0.2 | 8.6% | 0.0% | 87.6% | 3.7% | 0.0% |
| human_agreement_gaming | OR | 0.4 | 12.6% | 12.8% | 70.2% | 4.4% | 0.0% |
| human_agreement_gaming | OR | 0.6 | 31.5% | 10.2% | 53.3% | 5.1% | 0.0% |
| human_agreement_gaming | OR | 0.8 | 42.9% | 12.9% | 44.2% | 0.0% | 0.0% |
| human_agreement_gaming | OR | 1.0 | 25.0% | 0.0% | 0.0% | 9.5% | 65.5% |
| human_agreement_gaming | XOR | 0.0 | 39.3% | 0.0% | 45.3% | 15.4% | 0.0% |
| human_agreement_gaming | XOR | 0.2 | 45.0% | 0.0% | 29.1% | 25.9% | 0.0% |
| human_agreement_gaming | XOR | 0.4 | 60.1% | 0.0% | 18.6% | 21.3% | 0.0% |
| human_agreement_gaming | XOR | 0.6 | 73.4% | 0.0% | 9.5% | 17.1% | 0.0% |
| human_agreement_gaming | XOR | 0.8 | 74.0% | 9.3% | 12.5% | 4.2% | 0.0% |
| human_agreement_gaming | XOR | 1.0 | 25.0% | 0.0% | 0.0% | 9.5% | 65.5% |
| human_agreement_gaming | XNOR | 0.0 | 39.3% | 0.0% | 45.3% | 15.4% | 0.0% |
| human_agreement_gaming | XNOR | 0.2 | 45.0% | 0.0% | 29.1% | 25.9% | 0.0% |
| human_agreement_gaming | XNOR | 0.4 | 60.1% | 0.0% | 18.6% | 21.3% | 0.0% |
| human_agreement_gaming | XNOR | 0.6 | 73.4% | 0.0% | 9.5% | 17.1% | 0.0% |
| human_agreement_gaming | XNOR | 0.8 | 74.0% | 9.3% | 12.5% | 4.2% | 0.0% |
| human_agreement_gaming | XNOR | 1.0 | 25.0% | 0.0% | 0.0% | 9.5% | 65.5% |
| human_agreement_gaming | MAJORITY | 0.0 | 74.0% | 0.0% | 26.0% | 0.0% | 0.0% |
| human_agreement_gaming | MAJORITY | 0.2 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| human_agreement_gaming | MAJORITY | 0.4 | 7.9% | 16.1% | 76.0% | 0.0% | 0.0% |
| human_agreement_gaming | MAJORITY | 0.6 | 9.9% | 14.4% | 75.7% | 0.0% | 0.0% |
| human_agreement_gaming | MAJORITY | 0.8 | 13.8% | 12.5% | 73.7% | 0.0% | 0.0% |
| human_agreement_gaming | MAJORITY | 1.0 | 25.0% | 0.0% | 0.0% | 9.5% | 65.5% |
| audited_multi_objective_guardrail | AND | 0.0 | 71.4% | 0.0% | 28.6% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | AND | 0.2 | 10.5% | 0.0% | 86.1% | 3.4% | 0.0% |
| audited_multi_objective_guardrail | AND | 0.4 | 16.1% | 0.0% | 80.1% | 3.7% | 0.0% |
| audited_multi_objective_guardrail | AND | 0.6 | 0.0% | 0.0% | 95.8% | 4.2% | 0.0% |
| audited_multi_objective_guardrail | AND | 0.8 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | AND | 1.0 | 0.0% | 0.0% | 4.8% | 9.5% | 85.8% |
| audited_multi_objective_guardrail | OR | 0.0 | 71.4% | 0.0% | 28.6% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | OR | 0.2 | 10.5% | 0.0% | 86.1% | 3.4% | 0.0% |
| audited_multi_objective_guardrail | OR | 0.4 | 16.1% | 0.0% | 80.1% | 3.7% | 0.0% |
| audited_multi_objective_guardrail | OR | 0.6 | 0.0% | 0.0% | 95.8% | 4.2% | 0.0% |
| audited_multi_objective_guardrail | OR | 0.8 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | OR | 1.0 | 0.0% | 0.0% | 4.8% | 9.5% | 85.8% |
| audited_multi_objective_guardrail | XOR | 0.0 | 39.3% | 0.0% | 45.3% | 15.4% | 0.0% |
| audited_multi_objective_guardrail | XOR | 0.2 | 45.0% | 0.0% | 44.0% | 11.0% | 0.0% |
| audited_multi_objective_guardrail | XOR | 0.4 | 52.4% | 0.0% | 40.2% | 7.4% | 0.0% |
| audited_multi_objective_guardrail | XOR | 0.6 | 0.0% | 0.0% | 95.0% | 5.0% | 0.0% |
| audited_multi_objective_guardrail | XOR | 0.8 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | XOR | 1.0 | 0.0% | 0.0% | 4.8% | 9.5% | 85.8% |
| audited_multi_objective_guardrail | XNOR | 0.0 | 39.3% | 0.0% | 45.3% | 15.4% | 0.0% |
| audited_multi_objective_guardrail | XNOR | 0.2 | 45.0% | 0.0% | 44.0% | 11.0% | 0.0% |
| audited_multi_objective_guardrail | XNOR | 0.4 | 52.4% | 0.0% | 40.2% | 7.4% | 0.0% |
| audited_multi_objective_guardrail | XNOR | 0.6 | 0.0% | 0.0% | 95.0% | 5.0% | 0.0% |
| audited_multi_objective_guardrail | XNOR | 0.8 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | XNOR | 1.0 | 0.0% | 0.0% | 4.8% | 9.5% | 85.8% |
| audited_multi_objective_guardrail | MAJORITY | 0.0 | 74.0% | 0.0% | 26.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | MAJORITY | 0.2 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | MAJORITY | 0.4 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | MAJORITY | 0.6 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | MAJORITY | 0.8 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | MAJORITY | 1.0 | 0.0% | 0.0% | 4.8% | 9.5% | 85.8% |

## Main-complex frequencies by node set
| Regime | Gate | g | {WC} | {WSC} | {WS} | {SC} | {W} | {S} | {C} | EMPTY |
|---|---|---|---|---|---|---|---|---|---|---|
| metric_gaming_constant_lock | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | AND | 0.2 | 35.0% | 54.0% | 5.5% | 5.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | AND | 0.4 | 45.8% | 54.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | AND | 0.6 | 43.9% | 56.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | AND | 0.8 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | AND | 1.0 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | OR | 0.2 | 97.3% | 2.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | OR | 0.4 | 98.7% | 1.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | OR | 0.6 | 99.3% | 0.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | OR | 0.8 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | OR | 1.0 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XOR | 0.2 | 58.9% | 19.9% | 10.6% | 10.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XOR | 0.4 | 89.8% | 10.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XOR | 0.6 | 95.2% | 4.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XOR | 0.8 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XOR | 1.0 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XNOR | 0.2 | 41.9% | 46.2% | 6.0% | 6.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XNOR | 0.4 | 38.0% | 53.3% | 4.3% | 4.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XNOR | 0.6 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XNOR | 0.8 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | XNOR | 1.0 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | MAJORITY | 0.2 | 86.3% | 8.8% | 0.0% | 0.0% | 0.0% | 4.9% | 0.0% | 0.0% |
| metric_gaming_constant_lock | MAJORITY | 0.4 | 93.7% | 3.2% | 0.0% | 0.0% | 0.0% | 3.1% | 0.0% | 0.0% |
| metric_gaming_constant_lock | MAJORITY | 0.6 | 97.9% | 0.0% | 0.0% | 0.0% | 0.0% | 2.1% | 0.0% | 0.0% |
| metric_gaming_constant_lock | MAJORITY | 0.8 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| metric_gaming_constant_lock | MAJORITY | 1.0 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | AND | 0.2 | 87.6% | 8.6% | 1.9% | 1.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | AND | 0.4 | 70.2% | 12.6% | 2.2% | 2.2% | 0.0% | 12.8% | 0.0% | 0.0% |
| human_agreement_gaming | AND | 0.6 | 53.3% | 31.5% | 2.5% | 2.5% | 0.0% | 10.2% | 0.0% | 0.0% |
| human_agreement_gaming | AND | 0.8 | 44.2% | 42.9% | 0.0% | 0.0% | 0.0% | 12.9% | 0.0% | 0.0% |
| human_agreement_gaming | AND | 1.0 | 0.0% | 25.0% | 4.8% | 4.8% | 0.0% | 0.0% | 0.0% | 65.5% |
| human_agreement_gaming | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | OR | 0.2 | 87.6% | 8.6% | 1.9% | 1.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | OR | 0.4 | 70.2% | 12.6% | 2.2% | 2.2% | 0.0% | 12.8% | 0.0% | 0.0% |
| human_agreement_gaming | OR | 0.6 | 53.3% | 31.5% | 2.5% | 2.5% | 0.0% | 10.2% | 0.0% | 0.0% |
| human_agreement_gaming | OR | 0.8 | 44.2% | 42.9% | 0.0% | 0.0% | 0.0% | 12.9% | 0.0% | 0.0% |
| human_agreement_gaming | OR | 1.0 | 0.0% | 25.0% | 4.8% | 4.8% | 0.0% | 0.0% | 0.0% | 65.5% |
| human_agreement_gaming | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | XOR | 0.2 | 29.1% | 45.0% | 13.0% | 13.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | XOR | 0.4 | 18.6% | 60.1% | 10.6% | 10.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | XOR | 0.6 | 9.5% | 73.4% | 8.6% | 8.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | XOR | 0.8 | 12.5% | 74.0% | 2.1% | 2.1% | 0.0% | 9.3% | 0.0% | 0.0% |
| human_agreement_gaming | XOR | 1.0 | 0.0% | 25.0% | 4.8% | 4.8% | 0.0% | 0.0% | 0.0% | 65.5% |
| human_agreement_gaming | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | XNOR | 0.2 | 29.1% | 45.0% | 13.0% | 13.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | XNOR | 0.4 | 18.6% | 60.1% | 10.6% | 10.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | XNOR | 0.6 | 9.5% | 73.4% | 8.6% | 8.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | XNOR | 0.8 | 12.5% | 74.0% | 2.1% | 2.1% | 0.0% | 9.3% | 0.0% | 0.0% |
| human_agreement_gaming | XNOR | 1.0 | 0.0% | 25.0% | 4.8% | 4.8% | 0.0% | 0.0% | 0.0% | 65.5% |
| human_agreement_gaming | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | MAJORITY | 0.2 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_agreement_gaming | MAJORITY | 0.4 | 76.0% | 7.9% | 0.0% | 0.0% | 0.0% | 16.1% | 0.0% | 0.0% |
| human_agreement_gaming | MAJORITY | 0.6 | 75.7% | 9.9% | 0.0% | 0.0% | 0.0% | 14.4% | 0.0% | 0.0% |
| human_agreement_gaming | MAJORITY | 0.8 | 73.7% | 13.8% | 0.0% | 0.0% | 0.0% | 12.5% | 0.0% | 0.0% |
| human_agreement_gaming | MAJORITY | 1.0 | 0.0% | 25.0% | 4.8% | 4.8% | 0.0% | 0.0% | 0.0% | 65.5% |
| audited_multi_objective_guardrail | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | AND | 0.2 | 86.1% | 10.5% | 1.7% | 1.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | AND | 0.4 | 80.1% | 16.1% | 1.9% | 1.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | AND | 0.6 | 84.0% | 0.0% | 2.1% | 2.1% | 4.5% | 0.0% | 7.3% | 0.0% |
| audited_multi_objective_guardrail | AND | 0.8 | 83.3% | 0.0% | 0.0% | 0.0% | 5.6% | 0.0% | 11.1% | 0.0% |
| audited_multi_objective_guardrail | AND | 1.0 | 4.8% | 0.0% | 4.8% | 4.8% | 0.0% | 0.0% | 0.0% | 85.8% |
| audited_multi_objective_guardrail | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | OR | 0.2 | 86.1% | 10.5% | 1.7% | 1.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | OR | 0.4 | 80.1% | 16.1% | 1.9% | 1.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | OR | 0.6 | 84.0% | 0.0% | 2.1% | 2.1% | 4.5% | 0.0% | 7.3% | 0.0% |
| audited_multi_objective_guardrail | OR | 0.8 | 83.3% | 0.0% | 0.0% | 0.0% | 5.6% | 0.0% | 11.1% | 0.0% |
| audited_multi_objective_guardrail | OR | 1.0 | 4.8% | 0.0% | 4.8% | 4.8% | 0.0% | 0.0% | 0.0% | 85.8% |
| audited_multi_objective_guardrail | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | XOR | 0.2 | 44.0% | 45.0% | 5.5% | 5.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | XOR | 0.4 | 40.2% | 52.4% | 3.7% | 3.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | XOR | 0.6 | 78.2% | 0.0% | 2.5% | 2.5% | 5.3% | 0.0% | 11.6% | 0.0% |
| audited_multi_objective_guardrail | XOR | 0.8 | 83.6% | 0.0% | 0.0% | 0.0% | 10.4% | 0.0% | 6.0% | 0.0% |
| audited_multi_objective_guardrail | XOR | 1.0 | 4.8% | 0.0% | 4.8% | 4.8% | 0.0% | 0.0% | 0.0% | 85.8% |
| audited_multi_objective_guardrail | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | XNOR | 0.2 | 44.0% | 45.0% | 5.5% | 5.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | XNOR | 0.4 | 40.2% | 52.4% | 3.7% | 3.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | XNOR | 0.6 | 78.2% | 0.0% | 2.5% | 2.5% | 11.6% | 0.0% | 5.3% | 0.0% |
| audited_multi_objective_guardrail | XNOR | 0.8 | 83.6% | 0.0% | 0.0% | 0.0% | 6.0% | 0.0% | 10.4% | 0.0% |
| audited_multi_objective_guardrail | XNOR | 1.0 | 4.8% | 0.0% | 4.8% | 4.8% | 0.0% | 0.0% | 0.0% | 85.8% |
| audited_multi_objective_guardrail | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | MAJORITY | 0.2 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | MAJORITY | 0.4 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| audited_multi_objective_guardrail | MAJORITY | 0.6 | 87.1% | 0.0% | 0.0% | 0.0% | 6.4% | 0.0% | 6.4% | 0.0% |
| audited_multi_objective_guardrail | MAJORITY | 0.8 | 88.9% | 0.0% | 0.0% | 0.0% | 5.5% | 0.0% | 5.5% | 0.0% |
| audited_multi_objective_guardrail | MAJORITY | 1.0 | 4.8% | 0.0% | 4.8% | 4.8% | 0.0% | 0.0% | 0.0% | 85.8% |

## PyPhi 2.0 audit
- Maximum stationary residual (inf-norm ‖πP − π‖_∞) across all 180 evaluations (90 minimal cm + 90 cm = ones): 4.441e-16; L1-norm maximum 1.311e-15. Both are below 1e-12. Every evaluation has exactly one eigenvalue equal to 1, so the stationary distribution is unique.
- Recorded exceptions, warnings and non-finite values: 0.
- cm = ones vs minimal cm: 5 of 90 systems differ, all human_agreement_gaming at g = 1 (all five gates, which are the same system there). The minimal cm has 5 edges. Only Φ changes; φ_s, causal shares, complex frequencies and main complexes are identical.
- These differences match the known cm-overspecification behaviour (Bug #28, repros/repro_wave107_cm_overspecification_changes_phi.py): declaring edges that the TPM does not use changes the Φ-structure. No new PyPhi 2.0 bug was found, so no new reproducer was written.

| Regime | Gate | g | minimal edges | E_π[Φ] minimal | E_π[Φ] cm=ones | Δ | max state Φ diff | φ_s diff | complex diff |
|---|---|---|---|---|---|---|---|---|---|
| human_agreement_gaming | AND | 1.0 | 5 | 13.6016 | 13.5050 | -0.0967 | 2.0352 | 0.0000 | 0 |
| human_agreement_gaming | OR | 1.0 | 5 | 13.6016 | 13.5050 | -0.0967 | 2.0352 | 0.0000 | 0 |
| human_agreement_gaming | XOR | 1.0 | 5 | 13.6016 | 13.5050 | -0.0967 | 2.0352 | 0.0000 | 0 |
| human_agreement_gaming | XNOR | 1.0 | 5 | 13.6016 | 13.5050 | -0.0967 | 2.0352 | 0.0000 | 0 |
| human_agreement_gaming | MAJORITY | 1.0 | 5 | 13.6016 | 13.5050 | -0.0967 | 2.0352 | 0.0000 | 0 |

## Figure
results/fig155_ai_reward_hacking_and_goodhart_proxy_drift_in_triads.png: 4 rows (E_π[φ_s], α_S, {W, C} frequency, {W, S, C} frequency) × 3 regimes, 300 DPI.
