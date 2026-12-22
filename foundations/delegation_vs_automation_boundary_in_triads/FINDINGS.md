# Findings — Delegation vs Automation Boundary in Triads

PyPhi 2.0 main 929093f0, IIT_4_0_2026, ε = 0.05, nodes (W, S, C). 90 systems: 3 automation paradigms × a ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0} × 5 gates, each evaluated with the minimal cm and again with cm = ones.

## Definitions
- noise: (1 - eps) p + eps (1 - p) per node, eps = 0.05
- baseline: a = 0: p_W = 0.5 C + 0.5 S, p_C = 0.5 W + 0.5 S, p_S = g(W, S, C)
- human_in_the_loop_delegation: p_W = (0.5 - 0.25 a) C + (0.5 + 0.25 a) S; p_C = (0.5 - 0.5 a) W + (0.5 + 0.5 a) S; p_S = g(W, S, C)
- human_on_the_loop_supervision: humans unchanged; p_S = (1 - a) g + a (W if W == C else S)
- human_out_of_the_loop_automation: p_W = (0.5 - 0.5 a) C + (0.5 + 0.5 a) S; p_C = (0.5 - 0.5 a) W + (0.5 + 0.5 a) S; p_S = (1 - a) g + a S
- complex: highest-phi complex among Substrate.complexes(state, formalism=IIT_4_0_2026) with phi > 1e-12; EMPTY if none
- complex_frequencies: stationary mass of each main-complex node set
- actual_shares: stationary-weighted actual.account over full transitions, alpha split equally over mechanism nodes
- cm: exact minimal connectivity inferred from the TPM; audit repeats every system with cm = ones

## Baseline check
All three paradigms are identical at a = 0 for every gate: True.

## Headline findings
1. **Human-in-the-loop delegation shifts causal share toward S, but its effect on integration depends on the gate.** α_S rises with a for every gate: AND/OR 0.319 → 0.423, XOR/XNOR 0.366 → 0.459, MAJORITY 0.391 → 0.472. Because C delegates fully while W delegates only partly, the two humans become asymmetric: at a = 1, α_C > α_W for every gate (AND/OR 0.316 vs 0.261). E_π[φ_s] falls for AND/OR (0.1199 → 0.0141) and MAJORITY (0.1230 → 0.0346), but rises for XOR/XNOR (0.0872 → 0.2451) while E_π[Φ] falls for XOR/XNOR (8.204 → 2.341).
2. **Under full delegation the three-node complex survives only for XOR/XNOR.** At a = 1 the main complex is EMPTY 72.3% of the time for AND/OR and 74.5% for MAJORITY, while XOR/XNOR keep {W, S, C} at 84.0%. The human-only complex {W, C} spikes at a = 0.2 (86.8% for AND/OR, 93.5% for MAJORITY) and is 0% for every gate from a = 0.6 or 0.8 onward.
3. **Human-on-the-loop supervision keeps the triad intact and ends at the baseline MAJORITY system.** At a = 1 every gate has the same TPM as MAJORITY at a = 0 (the supervision override rule, W when W = C and S otherwise, is exactly MAJORITY(W, S, C)): φ_s = 0.1230, Φ = 20.388, α_W/α_S/α_C = 0.304/0.391/0.304, {W, C} 26.0%, {W, S, C} 74.0%. MAJORITY is unchanged at every a, because its gate already equals the override rule. Supervision is the only paradigm in which the human dyad {W, C} remains a main complex at a = 1.
4. **Human-out-of-the-loop automation ends with the AI alone.** At a = 1 every node copies S, so the minimal cm has only the three edges out of S. The main complex is {S} in 100% of states, E_π[φ_s] = 0.0000, E_π[Φ] = 1.117, and α_S = 0.655 (α_W = α_C = 0.173). P(W = C) rises to 0.905: the humans agree because both copy the AI, not because they coordinate with each other. Before that point, XOR/XNOR reach a peak φ_s of 0.1494 at a = 0.6, and the {S} complex already holds 100.0% for MAJORITY at a = 0.8.
5. **The boundary between delegation and automation shows up in who is the main complex, not in φ_s alone.** At a = 1, supervision leaves a three-node system with the human dyad as a frequent complex; delegation leaves S with both humans but with the three-node complex mostly dissolved for AND/OR/MAJORITY; full automation collapses the complex to {S}.

## Key results at a = 1
| Paradigm | Gate | φ_s | Φ | α_W | α_S | α_C | α_H | P(W=C) | {W,C} | {W,S,C} | {S} | EMPTY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| human_in_the_loop_delegation | AND | 0.0141 | 2.571 | 0.261 | 0.423 | 0.316 | 0.577 | 0.851 | 0.0% | 4.0% | 0.0% | 72.3% |
| human_in_the_loop_delegation | OR | 0.0141 | 2.571 | 0.261 | 0.423 | 0.316 | 0.577 | 0.851 | 0.0% | 4.0% | 0.0% | 72.3% |
| human_in_the_loop_delegation | XOR | 0.2451 | 2.341 | 0.248 | 0.459 | 0.293 | 0.541 | 0.840 | 0.0% | 84.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | XNOR | 0.2451 | 2.341 | 0.248 | 0.459 | 0.293 | 0.541 | 0.840 | 0.0% | 84.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | MAJORITY | 0.0346 | 13.516 | 0.241 | 0.472 | 0.287 | 0.528 | 0.866 | 0.0% | 0.0% | 13.4% | 74.5% |
| human_on_the_loop_supervision | AND | 0.1230 | 20.388 | 0.304 | 0.391 | 0.304 | 0.609 | 0.800 | 26.0% | 74.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | OR | 0.1230 | 20.388 | 0.304 | 0.391 | 0.304 | 0.609 | 0.800 | 26.0% | 74.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XOR | 0.1230 | 20.388 | 0.304 | 0.391 | 0.304 | 0.609 | 0.800 | 26.0% | 74.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XNOR | 0.1230 | 20.388 | 0.304 | 0.391 | 0.304 | 0.609 | 0.800 | 26.0% | 74.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | MAJORITY | 0.1230 | 20.388 | 0.304 | 0.391 | 0.304 | 0.609 | 0.800 | 26.0% | 74.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | AND | 0.0000 | 1.117 | 0.173 | 0.655 | 0.173 | 0.345 | 0.905 | 0.0% | 0.0% | 100.0% | 0.0% |
| human_out_of_the_loop_automation | OR | 0.0000 | 1.117 | 0.173 | 0.655 | 0.173 | 0.345 | 0.905 | 0.0% | 0.0% | 100.0% | 0.0% |
| human_out_of_the_loop_automation | XOR | 0.0000 | 1.117 | 0.173 | 0.655 | 0.173 | 0.345 | 0.905 | 0.0% | 0.0% | 100.0% | 0.0% |
| human_out_of_the_loop_automation | XNOR | 0.0000 | 1.117 | 0.173 | 0.655 | 0.173 | 0.345 | 0.905 | 0.0% | 0.0% | 100.0% | 0.0% |
| human_out_of_the_loop_automation | MAJORITY | 0.0000 | 1.117 | 0.173 | 0.655 | 0.173 | 0.345 | 0.905 | 0.0% | 0.0% | 100.0% | 0.0% |

## E_π[φ_s]
| Paradigm | Gate | a=0.0 | a=0.2 | a=0.4 | a=0.6 | a=0.8 | a=1.0 |
|---|---|---|---|---|---|---|---|
| human_in_the_loop_delegation | AND | 0.1199 | 0.0957 | 0.0774 | 0.0577 | 0.0326 | 0.0141 |
| human_in_the_loop_delegation | OR | 0.1199 | 0.0957 | 0.0774 | 0.0577 | 0.0326 | 0.0141 |
| human_in_the_loop_delegation | XOR | 0.0872 | 0.1015 | 0.1140 | 0.1689 | 0.2047 | 0.2451 |
| human_in_the_loop_delegation | XNOR | 0.0872 | 0.1015 | 0.1140 | 0.1689 | 0.2047 | 0.2451 |
| human_in_the_loop_delegation | MAJORITY | 0.1230 | 0.0964 | 0.0734 | 0.0551 | 0.0435 | 0.0346 |
| human_on_the_loop_supervision | AND | 0.1199 | 0.1220 | 0.1246 | 0.1283 | 0.1338 | 0.1230 |
| human_on_the_loop_supervision | OR | 0.1199 | 0.1220 | 0.1246 | 0.1283 | 0.1338 | 0.1230 |
| human_on_the_loop_supervision | XOR | 0.0872 | 0.0912 | 0.0946 | 0.0970 | 0.1100 | 0.1230 |
| human_on_the_loop_supervision | XNOR | 0.0872 | 0.0912 | 0.0946 | 0.0970 | 0.1100 | 0.1230 |
| human_on_the_loop_supervision | MAJORITY | 0.1230 | 0.1230 | 0.1230 | 0.1230 | 0.1230 | 0.1230 |
| human_out_of_the_loop_automation | AND | 0.1199 | 0.1012 | 0.0874 | 0.0811 | 0.0491 | 0.0000 |
| human_out_of_the_loop_automation | OR | 0.1199 | 0.1012 | 0.0874 | 0.0811 | 0.0491 | 0.0000 |
| human_out_of_the_loop_automation | XOR | 0.0872 | 0.1106 | 0.1418 | 0.1494 | 0.0527 | 0.0000 |
| human_out_of_the_loop_automation | XNOR | 0.0872 | 0.1106 | 0.1418 | 0.1494 | 0.0527 | 0.0000 |
| human_out_of_the_loop_automation | MAJORITY | 0.1230 | 0.1006 | 0.0790 | 0.0563 | 0.0273 | 0.0000 |

## E_π[Φ]
| Paradigm | Gate | a=0.0 | a=0.2 | a=0.4 | a=0.6 | a=0.8 | a=1.0 |
|---|---|---|---|---|---|---|---|
| human_in_the_loop_delegation | AND | 5.7328 | 5.3474 | 4.8645 | 3.9783 | 3.2676 | 2.5707 |
| human_in_the_loop_delegation | OR | 5.6505 | 5.3474 | 4.8645 | 3.9783 | 3.2676 | 2.5707 |
| human_in_the_loop_delegation | XOR | 8.2036 | 6.6419 | 5.6613 | 4.6224 | 3.5236 | 2.3407 |
| human_in_the_loop_delegation | XNOR | 8.1363 | 6.6419 | 5.6613 | 4.6224 | 3.5236 | 2.3407 |
| human_in_the_loop_delegation | MAJORITY | 20.3878 | 20.6351 | 16.5428 | 14.9621 | 13.2009 | 13.5162 |
| human_on_the_loop_supervision | AND | 5.7328 | 9.3901 | 11.8536 | 13.0393 | 17.1291 | 20.3878 |
| human_on_the_loop_supervision | OR | 5.6505 | 9.3901 | 11.8536 | 13.0393 | 17.1291 | 20.3878 |
| human_on_the_loop_supervision | XOR | 8.2036 | 8.5755 | 9.2238 | 11.1504 | 14.7609 | 20.3878 |
| human_on_the_loop_supervision | XNOR | 8.1363 | 8.5755 | 9.2238 | 11.1504 | 14.7609 | 20.3878 |
| human_on_the_loop_supervision | MAJORITY | 20.3878 | 20.3878 | 20.3878 | 20.3878 | 20.3878 | 20.3878 |
| human_out_of_the_loop_automation | AND | 5.7328 | 7.5153 | 9.1797 | 9.2910 | 5.4365 | 1.1172 |
| human_out_of_the_loop_automation | OR | 5.6505 | 7.5153 | 9.1797 | 9.2910 | 5.4365 | 1.1172 |
| human_out_of_the_loop_automation | XOR | 8.2036 | 7.2347 | 11.5560 | 8.5457 | 5.0730 | 1.1172 |
| human_out_of_the_loop_automation | XNOR | 8.1363 | 7.2347 | 11.5560 | 8.5457 | 5.0730 | 1.1172 |
| human_out_of_the_loop_automation | MAJORITY | 20.3878 | 22.9037 | 18.9290 | 12.5724 | 6.5199 | 1.1172 |

## Causal shares α_W/α_S/α_C
| Paradigm | Gate | a=0.0 | a=0.2 | a=0.4 | a=0.6 | a=0.8 | a=1.0 |
|---|---|---|---|---|---|---|---|
| human_in_the_loop_delegation | AND | 0.340/0.319/0.340 | 0.325/0.338/0.336 | 0.311/0.358/0.331 | 0.297/0.378/0.325 | 0.280/0.400/0.320 | 0.261/0.423/0.316 |
| human_in_the_loop_delegation | OR | 0.340/0.319/0.340 | 0.325/0.338/0.336 | 0.311/0.358/0.331 | 0.297/0.378/0.325 | 0.280/0.400/0.320 | 0.261/0.423/0.316 |
| human_in_the_loop_delegation | XOR | 0.317/0.366/0.317 | 0.306/0.382/0.312 | 0.294/0.399/0.307 | 0.280/0.418/0.302 | 0.265/0.438/0.297 | 0.248/0.459/0.293 |
| human_in_the_loop_delegation | XNOR | 0.317/0.366/0.317 | 0.306/0.382/0.312 | 0.294/0.399/0.307 | 0.280/0.418/0.302 | 0.265/0.438/0.297 | 0.248/0.459/0.293 |
| human_in_the_loop_delegation | MAJORITY | 0.304/0.391/0.304 | 0.294/0.405/0.301 | 0.283/0.420/0.297 | 0.271/0.436/0.293 | 0.257/0.454/0.290 | 0.241/0.472/0.287 |
| human_on_the_loop_supervision | AND | 0.340/0.319/0.340 | 0.332/0.336/0.332 | 0.324/0.352/0.324 | 0.317/0.366/0.317 | 0.310/0.379/0.310 | 0.304/0.391/0.304 |
| human_on_the_loop_supervision | OR | 0.340/0.319/0.340 | 0.332/0.336/0.332 | 0.324/0.352/0.324 | 0.317/0.366/0.317 | 0.310/0.379/0.310 | 0.304/0.391/0.304 |
| human_on_the_loop_supervision | XOR | 0.317/0.366/0.317 | 0.316/0.368/0.316 | 0.315/0.371/0.315 | 0.311/0.378/0.311 | 0.308/0.385/0.308 | 0.304/0.391/0.304 |
| human_on_the_loop_supervision | XNOR | 0.317/0.366/0.317 | 0.316/0.368/0.316 | 0.315/0.371/0.315 | 0.311/0.378/0.311 | 0.308/0.385/0.308 | 0.304/0.391/0.304 |
| human_on_the_loop_supervision | MAJORITY | 0.304/0.391/0.304 | 0.304/0.391/0.304 | 0.304/0.391/0.304 | 0.304/0.391/0.304 | 0.304/0.391/0.304 | 0.304/0.391/0.304 |
| human_out_of_the_loop_automation | AND | 0.340/0.319/0.340 | 0.310/0.379/0.310 | 0.282/0.436/0.282 | 0.253/0.494/0.253 | 0.219/0.563/0.219 | 0.173/0.655/0.173 |
| human_out_of_the_loop_automation | OR | 0.340/0.319/0.340 | 0.310/0.379/0.310 | 0.282/0.436/0.282 | 0.253/0.494/0.253 | 0.219/0.563/0.219 | 0.173/0.655/0.173 |
| human_out_of_the_loop_automation | XOR | 0.317/0.366/0.317 | 0.298/0.404/0.298 | 0.276/0.449/0.276 | 0.249/0.503/0.249 | 0.215/0.569/0.215 | 0.173/0.655/0.173 |
| human_out_of_the_loop_automation | XNOR | 0.317/0.366/0.317 | 0.298/0.404/0.298 | 0.276/0.449/0.276 | 0.249/0.503/0.249 | 0.215/0.569/0.215 | 0.173/0.655/0.173 |
| human_out_of_the_loop_automation | MAJORITY | 0.304/0.391/0.304 | 0.288/0.424/0.288 | 0.269/0.462/0.269 | 0.246/0.509/0.246 | 0.215/0.570/0.215 | 0.173/0.655/0.173 |

## α_H = α_W + α_C
| Paradigm | Gate | a=0.0 | a=0.2 | a=0.4 | a=0.6 | a=0.8 | a=1.0 |
|---|---|---|---|---|---|---|---|
| human_in_the_loop_delegation | AND | 0.6808 | 0.6618 | 0.6421 | 0.6217 | 0.6001 | 0.5773 |
| human_in_the_loop_delegation | OR | 0.6808 | 0.6618 | 0.6421 | 0.6217 | 0.6001 | 0.5773 |
| human_in_the_loop_delegation | XOR | 0.6345 | 0.6181 | 0.6006 | 0.5817 | 0.5617 | 0.5409 |
| human_in_the_loop_delegation | XNOR | 0.6345 | 0.6181 | 0.6006 | 0.5817 | 0.5617 | 0.5409 |
| human_in_the_loop_delegation | MAJORITY | 0.6088 | 0.5953 | 0.5805 | 0.5640 | 0.5463 | 0.5278 |
| human_on_the_loop_supervision | AND | 0.6808 | 0.6637 | 0.6480 | 0.6337 | 0.6206 | 0.6088 |
| human_on_the_loop_supervision | OR | 0.6808 | 0.6637 | 0.6480 | 0.6337 | 0.6206 | 0.6088 |
| human_on_the_loop_supervision | XOR | 0.6345 | 0.6321 | 0.6291 | 0.6224 | 0.6154 | 0.6088 |
| human_on_the_loop_supervision | XNOR | 0.6345 | 0.6321 | 0.6291 | 0.6224 | 0.6154 | 0.6088 |
| human_on_the_loop_supervision | MAJORITY | 0.6088 | 0.6088 | 0.6088 | 0.6088 | 0.6088 | 0.6088 |
| human_out_of_the_loop_automation | AND | 0.6808 | 0.6210 | 0.5640 | 0.5060 | 0.4370 | 0.3451 |
| human_out_of_the_loop_automation | OR | 0.6808 | 0.6210 | 0.5640 | 0.5060 | 0.4370 | 0.3451 |
| human_out_of_the_loop_automation | XOR | 0.6345 | 0.5957 | 0.5512 | 0.4974 | 0.4307 | 0.3451 |
| human_out_of_the_loop_automation | XNOR | 0.6345 | 0.5957 | 0.5512 | 0.4974 | 0.4307 | 0.3451 |
| human_out_of_the_loop_automation | MAJORITY | 0.6088 | 0.5762 | 0.5379 | 0.4911 | 0.4304 | 0.3451 |

## P(W = C)
| Paradigm | Gate | a=0.0 | a=0.2 | a=0.4 | a=0.6 | a=0.8 | a=1.0 |
|---|---|---|---|---|---|---|---|
| human_in_the_loop_delegation | AND | 0.7890 | 0.8035 | 0.8160 | 0.8275 | 0.8386 | 0.8509 |
| human_in_the_loop_delegation | OR | 0.7890 | 0.8035 | 0.8160 | 0.8275 | 0.8386 | 0.8509 |
| human_in_the_loop_delegation | XOR | 0.6914 | 0.7188 | 0.7468 | 0.7762 | 0.8073 | 0.8398 |
| human_in_the_loop_delegation | XNOR | 0.6914 | 0.7188 | 0.7468 | 0.7762 | 0.8073 | 0.8398 |
| human_in_the_loop_delegation | MAJORITY | 0.7998 | 0.8159 | 0.8300 | 0.8427 | 0.8544 | 0.8659 |
| human_on_the_loop_supervision | AND | 0.7890 | 0.7898 | 0.7909 | 0.7924 | 0.7950 | 0.7998 |
| human_on_the_loop_supervision | OR | 0.7890 | 0.7898 | 0.7909 | 0.7924 | 0.7950 | 0.7998 |
| human_on_the_loop_supervision | XOR | 0.6914 | 0.7054 | 0.7208 | 0.7387 | 0.7619 | 0.7998 |
| human_on_the_loop_supervision | XNOR | 0.6914 | 0.7054 | 0.7208 | 0.7387 | 0.7619 | 0.7998 |
| human_on_the_loop_supervision | MAJORITY | 0.7998 | 0.7998 | 0.7998 | 0.7998 | 0.7998 | 0.7998 |
| human_out_of_the_loop_automation | AND | 0.7890 | 0.8111 | 0.8363 | 0.8628 | 0.8866 | 0.9050 |
| human_out_of_the_loop_automation | OR | 0.7890 | 0.8111 | 0.8363 | 0.8628 | 0.8866 | 0.9050 |
| human_out_of_the_loop_automation | XOR | 0.6914 | 0.7459 | 0.8001 | 0.8463 | 0.8816 | 0.9050 |
| human_out_of_the_loop_automation | XNOR | 0.6914 | 0.7459 | 0.8001 | 0.8463 | 0.8816 | 0.9050 |
| human_out_of_the_loop_automation | MAJORITY | 0.7998 | 0.8226 | 0.8454 | 0.8676 | 0.8879 | 0.9050 |

## Main-complex frequencies
| Paradigm | Gate | a | {WC} | {WSC} | {WS} | {SC} | {W} | {S} | {C} | EMPTY |
|---|---|---|---|---|---|---|---|---|---|---|
| human_in_the_loop_delegation | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | AND | 0.2 | 86.8% | 6.1% | 5.4% | 1.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | AND | 0.4 | 20.3% | 76.4% | 1.5% | 1.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | AND | 0.6 | 13.8% | 76.7% | 1.4% | 2.1% | 0.0% | 0.0% | 0.0% | 6.1% |
| human_in_the_loop_delegation | AND | 0.8 | 0.0% | 69.7% | 14.6% | 8.4% | 0.0% | 0.0% | 0.0% | 7.2% |
| human_in_the_loop_delegation | AND | 1.0 | 0.0% | 4.0% | 15.8% | 7.8% | 0.0% | 0.0% | 0.0% | 72.3% |
| human_in_the_loop_delegation | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | OR | 0.2 | 86.8% | 6.1% | 5.4% | 1.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | OR | 0.4 | 20.3% | 76.4% | 1.5% | 1.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | OR | 0.6 | 13.8% | 76.7% | 1.4% | 2.1% | 0.0% | 0.0% | 0.0% | 6.1% |
| human_in_the_loop_delegation | OR | 0.8 | 0.0% | 69.7% | 14.6% | 8.4% | 0.0% | 0.0% | 0.0% | 7.2% |
| human_in_the_loop_delegation | OR | 1.0 | 0.0% | 4.0% | 15.8% | 7.8% | 0.0% | 0.0% | 0.0% | 72.3% |
| human_in_the_loop_delegation | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | XOR | 0.2 | 33.4% | 42.0% | 6.3% | 18.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | XOR | 0.4 | 11.4% | 51.5% | 20.5% | 16.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | XOR | 0.6 | 0.0% | 77.6% | 18.8% | 3.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | XOR | 0.8 | 0.0% | 80.7% | 10.0% | 9.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | XOR | 1.0 | 0.0% | 84.0% | 14.6% | 1.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | XNOR | 0.2 | 33.4% | 42.0% | 6.3% | 18.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | XNOR | 0.4 | 11.4% | 51.5% | 20.5% | 16.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | XNOR | 0.6 | 0.0% | 77.6% | 18.8% | 3.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | XNOR | 0.8 | 0.0% | 80.7% | 10.0% | 9.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | XNOR | 1.0 | 0.0% | 84.0% | 14.6% | 1.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | MAJORITY | 0.2 | 93.5% | 0.0% | 0.0% | 6.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | MAJORITY | 0.4 | 17.0% | 75.8% | 7.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_in_the_loop_delegation | MAJORITY | 0.6 | 0.0% | 76.1% | 8.2% | 0.0% | 0.0% | 15.7% | 0.0% | 0.0% |
| human_in_the_loop_delegation | MAJORITY | 0.8 | 0.0% | 75.7% | 9.7% | 0.0% | 0.0% | 14.6% | 0.0% | 0.0% |
| human_in_the_loop_delegation | MAJORITY | 1.0 | 0.0% | 0.0% | 12.1% | 0.0% | 0.0% | 13.4% | 0.0% | 74.5% |
| human_on_the_loop_supervision | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | AND | 0.2 | 24.8% | 71.6% | 1.8% | 1.8% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | AND | 0.4 | 23.9% | 71.8% | 2.2% | 2.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | AND | 0.6 | 22.5% | 72.2% | 0.0% | 0.0% | 0.0% | 5.3% | 0.0% | 0.0% |
| human_on_the_loop_supervision | AND | 0.8 | 20.2% | 72.8% | 0.0% | 0.0% | 0.0% | 6.9% | 0.0% | 0.0% |
| human_on_the_loop_supervision | AND | 1.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | OR | 0.2 | 24.8% | 71.6% | 1.8% | 1.8% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | OR | 0.4 | 23.9% | 71.8% | 2.2% | 2.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | OR | 0.6 | 22.5% | 72.2% | 0.0% | 0.0% | 0.0% | 5.3% | 0.0% | 0.0% |
| human_on_the_loop_supervision | OR | 0.8 | 20.2% | 72.8% | 0.0% | 0.0% | 0.0% | 6.9% | 0.0% | 0.0% |
| human_on_the_loop_supervision | OR | 1.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XOR | 0.2 | 44.3% | 41.1% | 7.3% | 7.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XOR | 0.4 | 43.8% | 42.6% | 6.8% | 6.8% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XOR | 0.6 | 56.3% | 43.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XOR | 0.8 | 43.7% | 43.6% | 0.0% | 0.0% | 0.0% | 12.7% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XOR | 1.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XNOR | 0.2 | 44.3% | 41.1% | 7.3% | 7.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XNOR | 0.4 | 43.8% | 42.6% | 6.8% | 6.8% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XNOR | 0.6 | 56.3% | 43.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XNOR | 0.8 | 43.7% | 43.6% | 0.0% | 0.0% | 0.0% | 12.7% | 0.0% | 0.0% |
| human_on_the_loop_supervision | XNOR | 1.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | MAJORITY | 0.2 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | MAJORITY | 0.4 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | MAJORITY | 0.6 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | MAJORITY | 0.8 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_on_the_loop_supervision | MAJORITY | 1.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | AND | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | AND | 0.2 | 86.5% | 9.7% | 1.9% | 1.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | AND | 0.4 | 59.3% | 15.8% | 0.0% | 0.0% | 0.0% | 24.9% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | AND | 0.6 | 54.3% | 24.3% | 0.0% | 0.0% | 0.0% | 21.4% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | AND | 0.8 | 0.0% | 33.6% | 0.0% | 0.0% | 0.0% | 66.4% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | AND | 1.0 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | OR | 0.0 | 28.6% | 71.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | OR | 0.2 | 86.5% | 9.7% | 1.9% | 1.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | OR | 0.4 | 59.3% | 15.8% | 0.0% | 0.0% | 0.0% | 24.9% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | OR | 0.6 | 54.3% | 24.3% | 0.0% | 0.0% | 0.0% | 21.4% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | OR | 0.8 | 0.0% | 33.6% | 0.0% | 0.0% | 0.0% | 66.4% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | OR | 1.0 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | XOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | XOR | 0.2 | 43.0% | 46.3% | 5.3% | 5.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | XOR | 0.4 | 8.6% | 53.9% | 3.5% | 3.5% | 0.0% | 30.5% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | XOR | 0.6 | 0.0% | 59.7% | 2.3% | 2.3% | 0.0% | 35.6% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | XOR | 0.8 | 0.0% | 61.3% | 1.7% | 1.7% | 0.0% | 35.3% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | XOR | 1.0 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | XNOR | 0.0 | 45.3% | 39.3% | 7.7% | 7.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | XNOR | 0.2 | 43.0% | 46.3% | 5.3% | 5.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | XNOR | 0.4 | 8.6% | 53.9% | 3.5% | 3.5% | 0.0% | 30.5% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | XNOR | 0.6 | 0.0% | 59.7% | 2.3% | 2.3% | 0.0% | 35.6% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | XNOR | 0.8 | 0.0% | 61.3% | 1.7% | 1.7% | 0.0% | 35.3% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | XNOR | 1.0 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | MAJORITY | 0.0 | 26.0% | 74.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | MAJORITY | 0.2 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | MAJORITY | 0.4 | 78.1% | 0.0% | 0.0% | 0.0% | 0.0% | 21.9% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | MAJORITY | 0.6 | 80.6% | 0.0% | 0.0% | 0.0% | 0.0% | 19.4% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | MAJORITY | 0.8 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| human_out_of_the_loop_automation | MAJORITY | 1.0 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |

## PyPhi 2.0 audit
- Maximum stationary residual across all 180 evaluations (90 minimal cm + 90 cm = ones), eigenvector and linear-solve methods: 2.456e-15, below 1e-12.
- Recorded exceptions, warnings and non-finite values: 0.
- cm = ones vs minimal cm: no differences in E_π[φ_s], E_π[Φ], causal shares, complex frequencies, or state-level φ_s, Φ and main complex, in any of the 90 systems. The known cm-overspecification behaviour (Bug #28, repro_wave107_cm_overspecification_changes_phi) did not appear here.
- Minimal cm edge counts: 6 at a = 0 for AND/OR/XOR/XNOR and 7 for MAJORITY; 7 for supervision and automation at 0 < a < 1; 5 (AND/OR/XOR/XNOR) or 6 (MAJORITY) for delegation at a = 1, where C no longer reads W; 3 for automation at a = 1, where only S has outgoing edges. These changes follow from the specified dynamics and are not PyPhi anomalies.
- No new PyPhi 2.0 bug was found, so no reproducer was written.

## Figure
results/fig148_delegation_vs_automation_boundary_in_triads.png: 4 rows (E_π[φ_s], α_S, {W, C} frequency, {W, S, C} frequency) × 3 paradigms, 300 DPI.
