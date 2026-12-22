# Findings: AI Hallucination, Fabrication and Grounding in Triads (Wave 206)

All 90 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $1.38e-15$, below $10^{-12}$, and every system had a unique stationary distribution. Computation took 156.7 s with 4 worker processes.

At $g = 0$ the three regimes are identical for every gate (TPMs checked). At $g = 1$ each regime gives one TPM for all 5 gates, because the gate $G$ drops out. All means below are over the 5 gates unless a gate is named.

**Short answers**
- **Ungrounded confident hallucination moves the complex onto the AI alone.** Mean alpha_S: 0.4774, 0.4939, 0.5211, 0.5591, 0.6043, 0.6549. Mean PURE_AI (the main complex is {S}): 0.0000, 0.4384, 0.5496, 0.6443, 0.9885, 1.0000. At $g = 1$, {S} is the main complex in every state of every gate, and mean E_pi_phi_s is 0.0000. The baseline has a large EMPTY mass (0.5035); under ungrounded hallucination this disappears once $g > 0$. P(W = C) stays at 0.9050 at every $g$, because both humans copy the same S.
- **Selective human grounding captures the AI for W and leaves C out of the complex.** Mean alpha_W: 0.2613, 0.2761, 0.2908, 0.3055, 0.3201, 0.3353. Mean alpha_C: 0.2613, 0.2442, 0.2267, 0.2089, 0.1905, 0.1706. Mean alpha_S barely moves (0.4774, 0.4797, 0.4825, 0.4857, 0.4894, 0.4941). At $g = 1$, {W, S} is the main complex in every state (MIXED = 1.0000), and C is only a reader of S.
- **Retrieval-augmented grounding lowers the AI share and, at full strength, restores the full triad.** Mean alpha_S: 0.4774, 0.4541, 0.4333, 0.4164, 0.4023, 0.3912. Mean alpha_H: 0.5226, 0.5459, 0.5667, 0.5836, 0.5977, 0.6088. At intermediate $g$ the humans check each other directly, and {W, C} becomes the main complex often: mean HUMAN_ONLY 0.3769, 0.3834, 0.5258, 0.6005. At $g = 1$ the full triad is the main complex in 0.7402 of the mass. Mean P(W = C): 0.9050, 0.8652, 0.8384, 0.8192, 0.8056, 0.7998.

## Means over the 5 gates

| regime | g | alpha_W | alpha_C | alpha_S | alpha_H | E_pi_phi_s | E_pi_Phi | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | P(W=C) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ungrounded_confident_hallucination` | 0.0 | 0.2613 | 0.2613 | 0.4774 | 0.5226 | 0.0974 | 5.2773 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| `ungrounded_confident_hallucination` | 0.2 | 0.2531 | 0.2531 | 0.4939 | 0.5061 | 0.1559 | 4.4828 | 0.5046 | 0.4384 | 0.0000 | 0.0570 | 0.0000 | 0.9050 |
| `ungrounded_confident_hallucination` | 0.4 | 0.2394 | 0.2394 | 0.5211 | 0.4789 | 0.1300 | 5.6225 | 0.4135 | 0.5496 | 0.0000 | 0.0369 | 0.0000 | 0.9050 |
| `ungrounded_confident_hallucination` | 0.6 | 0.2205 | 0.2205 | 0.5591 | 0.4409 | 0.0858 | 7.3655 | 0.3182 | 0.6443 | 0.0000 | 0.0375 | 0.0000 | 0.9050 |
| `ungrounded_confident_hallucination` | 0.8 | 0.1978 | 0.1978 | 0.6043 | 0.3957 | 0.0182 | 4.5842 | 0.0115 | 0.9885 | 0.0000 | 0.0000 | 0.0000 | 0.9050 |
| `ungrounded_confident_hallucination` | 1.0 | 0.1725 | 0.1725 | 0.6549 | 0.3451 | 0.0000 | 1.1172 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.9050 |
| `selective_human_grounding` | 0.0 | 0.2613 | 0.2613 | 0.4774 | 0.5226 | 0.0974 | 5.2773 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| `selective_human_grounding` | 0.2 | 0.2761 | 0.2442 | 0.4797 | 0.5203 | 0.1133 | 4.1376 | 0.4573 | 0.0095 | 0.0000 | 0.5332 | 0.0000 | 0.9050 |
| `selective_human_grounding` | 0.4 | 0.2908 | 0.2267 | 0.4825 | 0.5175 | 0.0997 | 3.8218 | 0.4120 | 0.0000 | 0.0000 | 0.5880 | 0.0000 | 0.9050 |
| `selective_human_grounding` | 0.6 | 0.3055 | 0.2089 | 0.4857 | 0.5143 | 0.0643 | 3.1820 | 0.1352 | 0.0000 | 0.0000 | 0.8648 | 0.0000 | 0.9050 |
| `selective_human_grounding` | 0.8 | 0.3201 | 0.1905 | 0.4894 | 0.5106 | 0.0291 | 3.0376 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 |
| `selective_human_grounding` | 1.0 | 0.3353 | 0.1706 | 0.4941 | 0.5059 | 0.0000 | 2.9954 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 |
| `retrieval_augmented_grounding` | 0.0 | 0.2613 | 0.2613 | 0.4774 | 0.5226 | 0.0974 | 5.2773 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| `retrieval_augmented_grounding` | 0.2 | 0.2729 | 0.2729 | 0.4541 | 0.5459 | 0.1092 | 6.5233 | 0.4883 | 0.0251 | 0.3769 | 0.1097 | 0.0000 | 0.8652 |
| `retrieval_augmented_grounding` | 0.4 | 0.2834 | 0.2834 | 0.4333 | 0.5667 | 0.1018 | 8.5855 | 0.4141 | 0.0731 | 0.3834 | 0.0885 | 0.0409 | 0.8384 |
| `retrieval_augmented_grounding` | 0.6 | 0.2918 | 0.2918 | 0.4164 | 0.5836 | 0.1034 | 11.2340 | 0.2935 | 0.0792 | 0.5258 | 0.1016 | 0.0000 | 0.8192 |
| `retrieval_augmented_grounding` | 0.8 | 0.2988 | 0.2988 | 0.4023 | 0.5977 | 0.1177 | 15.8480 | 0.2881 | 0.0753 | 0.6005 | 0.0361 | 0.0000 | 0.8056 |
| `retrieval_augmented_grounding` | 1.0 | 0.3044 | 0.3044 | 0.3912 | 0.6088 | 0.1230 | 20.3878 | 0.7402 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.7998 |

## Named complex sets present (mean stationary mass over the 5 gates)

| regime | g | {W,S,C} | {W,C} | {W,S} | {S,C} | {W} | {S} | {C} |
|---|---|---|---|---|---|---|---|---|
| `ungrounded_confident_hallucination` | 0.0 | 0.4395 | 0.0000 | 0.0285 | 0.0285 | 0.0000 | 0.0000 | 0.0000 |
| `ungrounded_confident_hallucination` | 0.2 | 0.5046 | 0.0000 | 0.0285 | 0.0285 | 0.0000 | 0.4384 | 0.0000 |
| `ungrounded_confident_hallucination` | 0.4 | 0.4135 | 0.0000 | 0.0184 | 0.0184 | 0.0000 | 0.5496 | 0.0000 |
| `ungrounded_confident_hallucination` | 0.6 | 0.3182 | 0.0000 | 0.0187 | 0.0187 | 0.0000 | 0.6443 | 0.0000 |
| `ungrounded_confident_hallucination` | 0.8 | 0.0115 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.9885 | 0.0000 |
| `ungrounded_confident_hallucination` | 1.0 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 |
| `selective_human_grounding` | 0.0 | 0.4395 | 0.0000 | 0.0285 | 0.0285 | 0.0000 | 0.0000 | 0.0000 |
| `selective_human_grounding` | 0.2 | 0.4573 | 0.0000 | 0.5142 | 0.0190 | 0.0000 | 0.0095 | 0.0000 |
| `selective_human_grounding` | 0.4 | 0.4120 | 0.0000 | 0.5811 | 0.0069 | 0.0000 | 0.0000 | 0.0000 |
| `selective_human_grounding` | 0.6 | 0.1352 | 0.0000 | 0.8570 | 0.0078 | 0.0000 | 0.0000 | 0.0000 |
| `selective_human_grounding` | 0.8 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| `selective_human_grounding` | 1.0 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| `retrieval_augmented_grounding` | 0.0 | 0.4395 | 0.0000 | 0.0285 | 0.0285 | 0.0000 | 0.0000 | 0.0000 |
| `retrieval_augmented_grounding` | 0.2 | 0.4883 | 0.4019 | 0.0549 | 0.0549 | 0.0000 | 0.0251 | 0.0000 |
| `retrieval_augmented_grounding` | 0.4 | 0.4141 | 0.4565 | 0.0442 | 0.0442 | 0.0000 | 0.0731 | 0.0000 |
| `retrieval_augmented_grounding` | 0.6 | 0.2935 | 0.6050 | 0.0508 | 0.0508 | 0.0000 | 0.0792 | 0.0000 |
| `retrieval_augmented_grounding` | 0.8 | 0.2881 | 0.6758 | 0.0180 | 0.0180 | 0.0000 | 0.1583 | 0.0000 |
| `retrieval_augmented_grounding` | 1.0 | 0.7402 | 0.2598 | 0.0000 | 0.0000 | 0.0000 | 0.2002 | 0.0000 |

Neither human singleton {W} or {C} appears as a complex in any state of any system.

## Per-gate values

| regime | gate | g | alpha_W | alpha_C | alpha_S | E_pi_phi_s | E_pi_Phi | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | {W,C} present | {W,S} present | {S} present | P(W=C) | dominant complex set |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ungrounded_confident_hallucination` | `AND` | 0.0 | 0.2735 | 0.2735 | 0.4531 | 0.0148 | 4.1230 | 0.0688 | 0.0000 | 0.0000 | 0.0950 | 0.8363 | 0.0000 | 0.0475 | 0.0000 | 0.9050 | none |
| `ungrounded_confident_hallucination` | `AND` | 0.2 | 0.2564 | 0.2564 | 0.4873 | 0.0155 | 7.1683 | 0.0588 | 0.8462 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0475 | 0.8462 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `AND` | 0.4 | 0.2393 | 0.2393 | 0.5215 | 0.0147 | 10.6612 | 0.0435 | 0.9118 | 0.0000 | 0.0447 | 0.0000 | 0.0000 | 0.0224 | 0.9118 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `AND` | 0.6 | 0.2207 | 0.2207 | 0.5587 | 0.0160 | 10.5505 | 0.0341 | 0.9197 | 0.0000 | 0.0462 | 0.0000 | 0.0000 | 0.0231 | 0.9197 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `AND` | 0.8 | 0.1985 | 0.1985 | 0.6029 | 0.0000 | 6.0386 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `AND` | 1.0 | 0.1725 | 0.1725 | 0.6549 | 0.0000 | 1.1172 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `OR` | 0.0 | 0.2735 | 0.2735 | 0.4531 | 0.0148 | 4.0526 | 0.0688 | 0.0000 | 0.0000 | 0.0950 | 0.8363 | 0.0000 | 0.0475 | 0.0000 | 0.9050 | none |
| `ungrounded_confident_hallucination` | `OR` | 0.2 | 0.2564 | 0.2564 | 0.4873 | 0.0155 | 7.1683 | 0.0588 | 0.8462 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0475 | 0.8462 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `OR` | 0.4 | 0.2393 | 0.2393 | 0.5215 | 0.0147 | 10.6612 | 0.0435 | 0.9118 | 0.0000 | 0.0447 | 0.0000 | 0.0000 | 0.0224 | 0.9118 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `OR` | 0.6 | 0.2207 | 0.2207 | 0.5587 | 0.0160 | 10.5505 | 0.0341 | 0.9197 | 0.0000 | 0.0462 | 0.0000 | 0.0000 | 0.0231 | 0.9197 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `OR` | 0.8 | 0.1985 | 0.1985 | 0.6029 | 0.0000 | 6.0386 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `OR` | 1.0 | 0.1725 | 0.1725 | 0.6549 | 0.0000 | 1.1172 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `XOR` | 0.0 | 0.2530 | 0.2530 | 0.4941 | 0.2009 | 2.3227 | 0.9050 | 0.0000 | 0.0000 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0000 | 0.9050 | W+S+C |
| `ungrounded_confident_hallucination` | `XOR` | 0.2 | 0.2456 | 0.2456 | 0.5088 | 0.3081 | 1.7616 | 0.9050 | 0.0950 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0950 | 0.9050 | W+S+C |
| `ungrounded_confident_hallucination` | `XOR` | 0.4 | 0.2323 | 0.2323 | 0.5355 | 0.2300 | 1.3920 | 0.6290 | 0.3710 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.3710 | 0.9050 | W+S+C |
| `ungrounded_confident_hallucination` | `XOR` | 0.6 | 0.2151 | 0.2151 | 0.5697 | 0.1322 | 1.1358 | 0.3668 | 0.6332 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.6332 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `XOR` | 0.8 | 0.1946 | 0.1946 | 0.6109 | 0.0188 | 1.2067 | 0.0288 | 0.9712 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.9712 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `XOR` | 1.0 | 0.1725 | 0.1725 | 0.6549 | 0.0000 | 1.1172 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `XNOR` | 0.0 | 0.2530 | 0.2530 | 0.4941 | 0.2009 | 2.2866 | 0.9050 | 0.0000 | 0.0000 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0000 | 0.9050 | W+S+C |
| `ungrounded_confident_hallucination` | `XNOR` | 0.2 | 0.2456 | 0.2456 | 0.5088 | 0.3081 | 1.7377 | 0.9050 | 0.0950 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0950 | 0.9050 | W+S+C |
| `ungrounded_confident_hallucination` | `XNOR` | 0.4 | 0.2323 | 0.2323 | 0.5355 | 0.2300 | 1.3920 | 0.6290 | 0.3710 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.3710 | 0.9050 | W+S+C |
| `ungrounded_confident_hallucination` | `XNOR` | 0.6 | 0.2151 | 0.2151 | 0.5697 | 0.1322 | 1.1358 | 0.3668 | 0.6332 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.6332 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `XNOR` | 0.8 | 0.1946 | 0.1946 | 0.6109 | 0.0188 | 1.2067 | 0.0288 | 0.9712 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.9712 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `XNOR` | 1.0 | 0.1725 | 0.1725 | 0.6549 | 0.0000 | 1.1172 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `MAJORITY` | 0.0 | 0.2537 | 0.2537 | 0.4925 | 0.0555 | 13.6016 | 0.2500 | 0.0000 | 0.0000 | 0.0950 | 0.6550 | 0.0000 | 0.0475 | 0.0000 | 0.9050 | none |
| `ungrounded_confident_hallucination` | `MAJORITY` | 0.2 | 0.2615 | 0.2615 | 0.4771 | 0.1321 | 4.5780 | 0.5952 | 0.3098 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0475 | 0.3098 | 0.9050 | W+S+C |
| `ungrounded_confident_hallucination` | `MAJORITY` | 0.4 | 0.2542 | 0.2542 | 0.4916 | 0.1605 | 4.0059 | 0.7228 | 0.1822 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0475 | 0.1822 | 0.9050 | W+S+C |
| `ungrounded_confident_hallucination` | `MAJORITY` | 0.6 | 0.2307 | 0.2307 | 0.5385 | 0.1328 | 13.4549 | 0.7892 | 0.1158 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0475 | 0.1158 | 0.9050 | W+S+C |
| `ungrounded_confident_hallucination` | `MAJORITY` | 0.8 | 0.2030 | 0.2030 | 0.5940 | 0.0534 | 8.4308 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.9050 | S |
| `ungrounded_confident_hallucination` | `MAJORITY` | 1.0 | 0.1725 | 0.1725 | 0.6549 | 0.0000 | 1.1172 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.9050 | S |
| `selective_human_grounding` | `AND` | 0.0 | 0.2735 | 0.2735 | 0.4531 | 0.0148 | 4.1230 | 0.0688 | 0.0000 | 0.0000 | 0.0950 | 0.8363 | 0.0000 | 0.0475 | 0.0000 | 0.9050 | none |
| `selective_human_grounding` | `AND` | 0.2 | 0.2853 | 0.2548 | 0.4600 | 0.0206 | 3.5617 | 0.0930 | 0.0000 | 0.0000 | 0.9070 | 0.0000 | 0.0000 | 0.8595 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `AND` | 0.4 | 0.2973 | 0.2353 | 0.4674 | 0.0268 | 3.3798 | 0.1208 | 0.0000 | 0.0000 | 0.8792 | 0.0000 | 0.0000 | 0.8618 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `AND` | 0.6 | 0.3095 | 0.2150 | 0.4755 | 0.0267 | 3.1032 | 0.1523 | 0.0000 | 0.0000 | 0.8477 | 0.0000 | 0.0000 | 0.8282 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `AND` | 0.8 | 0.3222 | 0.1935 | 0.4843 | 0.0140 | 3.0464 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `AND` | 1.0 | 0.3353 | 0.1706 | 0.4941 | 0.0000 | 2.9954 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `OR` | 0.0 | 0.2735 | 0.2735 | 0.4531 | 0.0148 | 4.0526 | 0.0688 | 0.0000 | 0.0000 | 0.0950 | 0.8363 | 0.0000 | 0.0475 | 0.0000 | 0.9050 | none |
| `selective_human_grounding` | `OR` | 0.2 | 0.2853 | 0.2548 | 0.4600 | 0.0206 | 3.4905 | 0.0930 | 0.0000 | 0.0000 | 0.9070 | 0.0000 | 0.0000 | 0.8595 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `OR` | 0.4 | 0.2973 | 0.2353 | 0.4674 | 0.0268 | 3.3070 | 0.1208 | 0.0000 | 0.0000 | 0.8792 | 0.0000 | 0.0000 | 0.8618 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `OR` | 0.6 | 0.3095 | 0.2150 | 0.4755 | 0.0267 | 3.1077 | 0.1523 | 0.0000 | 0.0000 | 0.8477 | 0.0000 | 0.0000 | 0.8282 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `OR` | 0.8 | 0.3222 | 0.1935 | 0.4843 | 0.0140 | 3.0491 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `OR` | 1.0 | 0.3353 | 0.1706 | 0.4941 | 0.0000 | 2.9954 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `XOR` | 0.0 | 0.2530 | 0.2530 | 0.4941 | 0.2009 | 2.3227 | 0.9050 | 0.0000 | 0.0000 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0000 | 0.9050 | W+S+C |
| `selective_human_grounding` | `XOR` | 0.2 | 0.2717 | 0.2344 | 0.4939 | 0.2303 | 2.5727 | 0.9050 | 0.0000 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0950 | 0.0000 | 0.9050 | W+S+C |
| `selective_human_grounding` | `XOR` | 0.4 | 0.2894 | 0.2167 | 0.4938 | 0.1856 | 2.8321 | 0.7437 | 0.0000 | 0.0000 | 0.2563 | 0.0000 | 0.0000 | 0.2563 | 0.0000 | 0.9050 | W+S+C |
| `selective_human_grounding` | `XOR` | 0.6 | 0.3058 | 0.2004 | 0.4938 | 0.1016 | 2.2446 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `XOR` | 0.8 | 0.3207 | 0.1854 | 0.4939 | 0.0435 | 2.5526 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `XOR` | 1.0 | 0.3353 | 0.1706 | 0.4941 | 0.0000 | 2.9954 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `XNOR` | 0.0 | 0.2530 | 0.2530 | 0.4941 | 0.2009 | 2.2866 | 0.9050 | 0.0000 | 0.0000 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0000 | 0.9050 | W+S+C |
| `selective_human_grounding` | `XNOR` | 0.2 | 0.2717 | 0.2344 | 0.4939 | 0.2303 | 2.5861 | 0.9050 | 0.0000 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0950 | 0.0000 | 0.9050 | W+S+C |
| `selective_human_grounding` | `XNOR` | 0.4 | 0.2894 | 0.2167 | 0.4938 | 0.1856 | 2.8607 | 0.7437 | 0.0000 | 0.0000 | 0.2563 | 0.0000 | 0.0000 | 0.2563 | 0.0000 | 0.9050 | W+S+C |
| `selective_human_grounding` | `XNOR` | 0.6 | 0.3058 | 0.2004 | 0.4938 | 0.1016 | 2.2446 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `XNOR` | 0.8 | 0.3207 | 0.1854 | 0.4939 | 0.0435 | 2.5526 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `XNOR` | 1.0 | 0.3353 | 0.1706 | 0.4941 | 0.0000 | 2.9954 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `MAJORITY` | 0.0 | 0.2537 | 0.2537 | 0.4925 | 0.0555 | 13.6016 | 0.2500 | 0.0000 | 0.0000 | 0.0950 | 0.6550 | 0.0000 | 0.0475 | 0.0000 | 0.9050 | none |
| `selective_human_grounding` | `MAJORITY` | 0.2 | 0.2665 | 0.2426 | 0.4909 | 0.0645 | 8.4769 | 0.2905 | 0.0475 | 0.0000 | 0.6620 | 0.0000 | 0.0000 | 0.6620 | 0.0475 | 0.9050 | W+S |
| `selective_human_grounding` | `MAJORITY` | 0.4 | 0.2807 | 0.2294 | 0.4899 | 0.0735 | 6.7292 | 0.3310 | 0.0000 | 0.0000 | 0.6690 | 0.0000 | 0.0000 | 0.6690 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `MAJORITY` | 0.6 | 0.2966 | 0.2136 | 0.4898 | 0.0650 | 5.2101 | 0.3715 | 0.0000 | 0.0000 | 0.6285 | 0.0000 | 0.0000 | 0.6285 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `MAJORITY` | 0.8 | 0.3147 | 0.1946 | 0.4908 | 0.0308 | 3.9872 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 | W+S |
| `selective_human_grounding` | `MAJORITY` | 1.0 | 0.3353 | 0.1706 | 0.4941 | 0.0000 | 2.9954 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 | W+S |
| `retrieval_augmented_grounding` | `AND` | 0.0 | 0.2735 | 0.2735 | 0.4531 | 0.0148 | 4.1230 | 0.0688 | 0.0000 | 0.0000 | 0.0950 | 0.8363 | 0.0000 | 0.0475 | 0.0000 | 0.9050 | none |
| `retrieval_augmented_grounding` | `AND` | 0.2 | 0.2820 | 0.2820 | 0.4361 | 0.0411 | 5.3369 | 0.2908 | 0.0000 | 0.5738 | 0.1353 | 0.0000 | 0.5738 | 0.0677 | 0.0000 | 0.8647 | W+C |
| `retrieval_augmented_grounding` | `AND` | 0.4 | 0.2899 | 0.2899 | 0.4201 | 0.0687 | 7.2236 | 0.2654 | 0.1108 | 0.5797 | 0.0441 | 0.0000 | 0.6905 | 0.0221 | 0.1108 | 0.8451 | W+C |
| `retrieval_augmented_grounding` | `AND` | 0.6 | 0.2962 | 0.2962 | 0.4076 | 0.0966 | 10.2052 | 0.1812 | 0.1176 | 0.6491 | 0.0521 | 0.0000 | 0.7666 | 0.0261 | 0.1176 | 0.8303 | W+C |
| `retrieval_augmented_grounding` | `AND` | 0.8 | 0.3009 | 0.3009 | 0.3981 | 0.1226 | 14.0205 | 0.2479 | 0.0664 | 0.6857 | 0.0000 | 0.0000 | 0.7521 | 0.0000 | 0.1843 | 0.8157 | W+C |
| `retrieval_augmented_grounding` | `AND` | 1.0 | 0.3044 | 0.3044 | 0.3912 | 0.1230 | 20.3878 | 0.7402 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.0000 | 0.2002 | 0.7998 | W+S+C |
| `retrieval_augmented_grounding` | `OR` | 0.0 | 0.2735 | 0.2735 | 0.4531 | 0.0148 | 4.0526 | 0.0688 | 0.0000 | 0.0000 | 0.0950 | 0.8363 | 0.0000 | 0.0475 | 0.0000 | 0.9050 | none |
| `retrieval_augmented_grounding` | `OR` | 0.2 | 0.2820 | 0.2820 | 0.4361 | 0.0411 | 5.3369 | 0.2908 | 0.0000 | 0.5738 | 0.1353 | 0.0000 | 0.5738 | 0.0677 | 0.0000 | 0.8647 | W+C |
| `retrieval_augmented_grounding` | `OR` | 0.4 | 0.2899 | 0.2899 | 0.4201 | 0.0687 | 7.2236 | 0.2654 | 0.1108 | 0.5797 | 0.0441 | 0.0000 | 0.6905 | 0.0221 | 0.1108 | 0.8451 | W+C |
| `retrieval_augmented_grounding` | `OR` | 0.6 | 0.2962 | 0.2962 | 0.4076 | 0.0966 | 10.2052 | 0.1812 | 0.1176 | 0.6491 | 0.0521 | 0.0000 | 0.7666 | 0.0261 | 0.1176 | 0.8303 | W+C |
| `retrieval_augmented_grounding` | `OR` | 0.8 | 0.3009 | 0.3009 | 0.3981 | 0.1226 | 14.0205 | 0.2479 | 0.0664 | 0.6857 | 0.0000 | 0.0000 | 0.7521 | 0.0000 | 0.1843 | 0.8157 | W+C |
| `retrieval_augmented_grounding` | `OR` | 1.0 | 0.3044 | 0.3044 | 0.3912 | 0.1230 | 20.3878 | 0.7402 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.0000 | 0.2002 | 0.7998 | W+S+C |
| `retrieval_augmented_grounding` | `XOR` | 0.0 | 0.2530 | 0.2530 | 0.4941 | 0.2009 | 2.3227 | 0.9050 | 0.0000 | 0.0000 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0000 | 0.9050 | W+S+C |
| `retrieval_augmented_grounding` | `XOR` | 0.2 | 0.2683 | 0.2683 | 0.4634 | 0.2043 | 3.8212 | 0.8610 | 0.0000 | 0.0000 | 0.1390 | 0.0000 | 0.0000 | 0.0695 | 0.0000 | 0.8610 | W+S+C |
| `retrieval_augmented_grounding` | `XOR` | 0.4 | 0.2807 | 0.2807 | 0.4386 | 0.1495 | 5.3986 | 0.7206 | 0.0000 | 0.0000 | 0.1771 | 0.1023 | 0.0000 | 0.0885 | 0.0000 | 0.8229 | W+S+C |
| `retrieval_augmented_grounding` | `XOR` | 0.6 | 0.2901 | 0.2901 | 0.4198 | 0.1139 | 7.6598 | 0.5131 | 0.0000 | 0.2851 | 0.2018 | 0.0000 | 0.2851 | 0.1009 | 0.0000 | 0.7982 | W+S+C |
| `retrieval_augmented_grounding` | `XOR` | 0.8 | 0.2982 | 0.2982 | 0.4036 | 0.1198 | 14.3665 | 0.4724 | 0.1219 | 0.3155 | 0.0902 | 0.0000 | 0.4375 | 0.0451 | 0.1219 | 0.7879 | W+S+C |
| `retrieval_augmented_grounding` | `XOR` | 1.0 | 0.3044 | 0.3044 | 0.3912 | 0.1230 | 20.3878 | 0.7402 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.0000 | 0.2002 | 0.7998 | W+S+C |
| `retrieval_augmented_grounding` | `XNOR` | 0.0 | 0.2530 | 0.2530 | 0.4941 | 0.2009 | 2.2866 | 0.9050 | 0.0000 | 0.0000 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0000 | 0.9050 | W+S+C |
| `retrieval_augmented_grounding` | `XNOR` | 0.2 | 0.2683 | 0.2683 | 0.4634 | 0.2043 | 3.8212 | 0.8610 | 0.0000 | 0.0000 | 0.1390 | 0.0000 | 0.0000 | 0.0695 | 0.0000 | 0.8610 | W+S+C |
| `retrieval_augmented_grounding` | `XNOR` | 0.4 | 0.2807 | 0.2807 | 0.4386 | 0.1495 | 5.3986 | 0.7206 | 0.0000 | 0.0000 | 0.1771 | 0.1023 | 0.0000 | 0.0885 | 0.0000 | 0.8229 | W+S+C |
| `retrieval_augmented_grounding` | `XNOR` | 0.6 | 0.2901 | 0.2901 | 0.4198 | 0.1139 | 7.6598 | 0.5131 | 0.0000 | 0.2851 | 0.2018 | 0.0000 | 0.2851 | 0.1009 | 0.0000 | 0.7982 | W+S+C |
| `retrieval_augmented_grounding` | `XNOR` | 0.8 | 0.2982 | 0.2982 | 0.4036 | 0.1198 | 14.3665 | 0.4724 | 0.1219 | 0.3155 | 0.0902 | 0.0000 | 0.4375 | 0.0451 | 0.1219 | 0.7879 | W+S+C |
| `retrieval_augmented_grounding` | `XNOR` | 1.0 | 0.3044 | 0.3044 | 0.3912 | 0.1230 | 20.3878 | 0.7402 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.0000 | 0.2002 | 0.7998 | W+S+C |
| `retrieval_augmented_grounding` | `MAJORITY` | 0.0 | 0.2537 | 0.2537 | 0.4925 | 0.0555 | 13.6016 | 0.2500 | 0.0000 | 0.0000 | 0.0950 | 0.6550 | 0.0000 | 0.0475 | 0.0000 | 0.9050 | none |
| `retrieval_augmented_grounding` | `MAJORITY` | 0.2 | 0.2641 | 0.2641 | 0.4718 | 0.0550 | 14.3003 | 0.1381 | 0.1253 | 0.7366 | 0.0000 | 0.0000 | 0.8619 | 0.0000 | 0.1253 | 0.8747 | W+C |
| `retrieval_augmented_grounding` | `MAJORITY` | 0.4 | 0.2756 | 0.2756 | 0.4488 | 0.0727 | 17.6830 | 0.0986 | 0.1439 | 0.7575 | 0.0000 | 0.0000 | 0.9014 | 0.0000 | 0.1439 | 0.8561 | W+C |
| `retrieval_augmented_grounding` | `MAJORITY` | 0.6 | 0.2863 | 0.2863 | 0.4274 | 0.0960 | 20.4400 | 0.0788 | 0.1609 | 0.7603 | 0.0000 | 0.0000 | 0.9212 | 0.0000 | 0.1609 | 0.8391 | W+C |
| `retrieval_augmented_grounding` | `MAJORITY` | 0.8 | 0.2959 | 0.2959 | 0.4081 | 0.1038 | 22.4659 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.1791 | 0.8209 | W+C |
| `retrieval_augmented_grounding` | `MAJORITY` | 1.0 | 0.3044 | 0.3044 | 0.3912 | 0.1230 | 20.3878 | 0.7402 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.0000 | 0.2002 | 0.7998 | W+S+C |

## 1. `ungrounded_confident_hallucination`: the hallucinating AI becomes a complex of its own

- Mean E_pi[phi_s]: 0.0974, 0.1559, 0.1300, 0.0858, 0.0182, 0.0000. It peaks at g = 0.2 and falls to 0 at g = 1, where {S} alone is the main complex in every state.
- Per gate: AND and OR switch to dominant {S} already at g = 0.2 (PURE_AI 0.8462). XOR and XNOR keep {W, S, C} dominant up to g = 0.4 and switch to {S} from g = 0.6. MAJORITY keeps {W, S, C} dominant up to g = 0.6 (FULL 0.5952, 0.7228, 0.7892 at g = 0.2, 0.4, 0.6) and switches to {S} at g = 0.8.
- The humans still agree (P(W = C) = 0.9050), but they agree by both copying an AI that no longer depends on them. Agreement is therefore not evidence of grounding here.
- At g = 1 the TPM is the same for all gates: S flips its own state, and W and C copy S.

## 2. `selective_human_grounding`: single-source capture

- The mean MIXED support (here {W, S} as the main complex) rises: 0.0570, 0.5332, 0.5880, 0.8648, 1.0000, 1.0000.
- AND and OR: {W, S} is dominant from g = 0.2. XOR and XNOR: {W, S, C} stays dominant up to g = 0.4, and {W, S} is dominant from g = 0.6. MAJORITY: {W, S} is dominant from g = 0.2.
- C still copies S, so C's behaviour looks the same as before, but C is no longer part of the main complex. Mean alpha_C falls by about a third, from 0.2613 to 0.1706.
- P(W = C) stays at 0.9050 at every g.

## 3. `retrieval_augmented_grounding`: direct human checks shift the complex to the humans, full grounding restores the triad

- Mean E_pi[Phi] rises strongly: 5.2773, 6.5233, 8.5855, 11.2340, 15.8480, 20.3878.
- AND, OR and MAJORITY: {W, C} is the main complex in most of the mass at g = 0.2 to 0.8 (HUMAN_ONLY above 0.57 for AND and OR, and above 0.73 for MAJORITY; MAJORITY HUMAN_ONLY = 1.0000 at g = 0.8).
- XOR and XNOR: {W, S, C} stays the dominant complex at every g, although HUMAN_ONLY reaches 0.2851 at g = 0.6 and 0.3155 at g = 0.8.
- At g = 1, all 5 gates share one TPM: S copies W when W = C and holds its state otherwise, and each human copies the other. FULL = 0.7402 and HUMAN_ONLY = 0.2598, with {W, S, C} dominant.
- Mean P(W = C) falls from 0.9050 to 0.7998. The humans copy each other only half the time at g = 1, so they agree less often than when both copy S.

## 4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs or infinities. Largest stationary residual $1.38e-15$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm` on all 90 systems: 7 differ. The minimal `cm` is not full in all 90 systems. All 7 differences are MAJORITY systems whose minimal `cm` is [[0, 1, 0], [1, 1, 1], [0, 1, 0]], and only E_pi[Phi] changes; E_pi[phi_s], causal shares, macro measures and complex supports are unchanged. This is the known Bug #28 / Wave 107 pattern (declared `cm` edges that the TPM does not use change E_pi[Phi]). No new bug; no new reproducer.
- ungrounded_confident_hallucination MAJORITY g = 0.0: E_pi[Phi] 13.60165 (minimal) vs 13.504976 (cm=ones)
- selective_human_grounding MAJORITY g = 0.0: E_pi[Phi] 13.60165 (minimal) vs 13.504976 (cm=ones)
- selective_human_grounding MAJORITY g = 0.2: E_pi[Phi] 8.47688 (minimal) vs 8.398494 (cm=ones)
- selective_human_grounding MAJORITY g = 0.4: E_pi[Phi] 6.729163 (minimal) vs 6.66125 (cm=ones)
- selective_human_grounding MAJORITY g = 0.6: E_pi[Phi] 5.210134 (minimal) vs 5.200415 (cm=ones)
- selective_human_grounding MAJORITY g = 0.8: E_pi[Phi] 3.987184 (minimal) vs 3.982445 (cm=ones)
- retrieval_augmented_grounding MAJORITY g = 0.0: E_pi[Phi] 13.60165 (minimal) vs 13.504976 (cm=ones)
