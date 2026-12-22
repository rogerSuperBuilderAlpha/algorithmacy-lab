# Findings: AI Explanation, Rationalization and Human Trust in Triads (Wave 207)

All 90 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $1.74e-15$, below $10^{-12}$, and every system had a unique stationary distribution. Computation took 174.1 s with 2 worker processes.

At $e = 0$ the three regimes are identical for every gate (TPMs checked). All means below are over the 5 gates unless a gate is named.

**Short answers**
- **Faithful explanations lower the AI share and human agreement.** Mean alpha_S: 0.3521, 0.3454, 0.3376, 0.3284, 0.3173, 0.3022. Mean alpha_W = mean alpha_C: 0.3239, 0.3273, 0.3312, 0.3358, 0.3414, 0.3489. Mean P(W = C): 0.7521, 0.7260, 0.6972, 0.6579, 0.5941, 0.5000, ending at chance (0.5000). Mean FULL falls from 0.5906 to 0.3732, and mean HUMAN_ONLY rises from 0.3477 to 0.6268. At $e = 1$, human singletons {W} and {C} appear as complexes (mean present mass 0.3610 each), and for AND and OR the dominant complex set is {W}.
- **Post-hoc rationalization raises the AI share and human agreement together.** Mean alpha_S: 0.3521, 0.3856, 0.4215, 0.4598, 0.5020, 0.5506. Mean P(W = C): 0.7521, 0.7831, 0.8149, 0.8468, 0.8772, 0.9050, ending at 0.9050, the value for two humans that both copy S. The full triad loses ground: mean FULL drops to 0.2100 at $e = 0.2$. Mean HUMAN_ONLY is 0.7314 at $e = 0.2$, and mean PURE_AI reaches 0.5570 at $e = 0.8$ and 0.4909 at $e = 1$. So more agreement comes with less integration of the humans with the AI.
- **Asymmetric explanation shifts causal share from the technical user W to the persuaded novice C.** Mean alpha_W: 0.3239, 0.3127, 0.3016, 0.2912, 0.2806, 0.2698. Mean alpha_C: 0.3239, 0.3352, 0.3480, 0.3628, 0.3796, 0.3985. Mean alpha_S: 0.3521, 0.3521, 0.3503, 0.3460, 0.3398, 0.3317. At $e = 1$ the mean EMPTY mass is 0.4893: for AND, OR and MAJORITY most states have no complex, while XOR and XNOR keep the full triad in every state (FULL = 1.0000).

## Means over the 5 gates

| regime | e | alpha_W | alpha_C | alpha_S | alpha_H | E_pi_phi_s | E_pi_Phi | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | P(W=C) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `faithful_mechanistic_explanation` | 0.0 | 0.3239 | 0.3239 | 0.3521 | 0.6479 | 0.1074 | 9.6222 | 0.5906 | 0.0000 | 0.3477 | 0.0617 | 0.0000 | 0.7521 |
| `faithful_mechanistic_explanation` | 0.2 | 0.3273 | 0.3273 | 0.3454 | 0.6546 | 0.1127 | 9.1386 | 0.5763 | 0.0000 | 0.3479 | 0.0758 | 0.0000 | 0.7260 |
| `faithful_mechanistic_explanation` | 0.4 | 0.3312 | 0.3312 | 0.3376 | 0.6624 | 0.1210 | 8.8836 | 0.6031 | 0.0000 | 0.3969 | 0.0000 | 0.0000 | 0.6972 |
| `faithful_mechanistic_explanation` | 0.6 | 0.3358 | 0.3358 | 0.3284 | 0.6716 | 0.1137 | 7.8220 | 0.5590 | 0.0000 | 0.4410 | 0.0000 | 0.0000 | 0.6579 |
| `faithful_mechanistic_explanation` | 0.8 | 0.3414 | 0.3414 | 0.3173 | 0.6827 | 0.0981 | 6.9480 | 0.4921 | 0.0000 | 0.5079 | 0.0000 | 0.0000 | 0.5941 |
| `faithful_mechanistic_explanation` | 1.0 | 0.3489 | 0.3489 | 0.3022 | 0.6978 | 0.0608 | 8.0801 | 0.3732 | 0.0000 | 0.6268 | 0.0000 | 0.0000 | 0.5000 |
| `post_hoc_persuasive_rationalization` | 0.0 | 0.3239 | 0.3239 | 0.3521 | 0.6479 | 0.1074 | 9.6222 | 0.5906 | 0.0000 | 0.3477 | 0.0617 | 0.0000 | 0.7521 |
| `post_hoc_persuasive_rationalization` | 0.2 | 0.3072 | 0.3072 | 0.3856 | 0.6144 | 0.1030 | 10.1630 | 0.2100 | 0.0000 | 0.7314 | 0.0587 | 0.0000 | 0.7831 |
| `post_hoc_persuasive_rationalization` | 0.4 | 0.2892 | 0.2892 | 0.4215 | 0.5785 | 0.1109 | 9.8121 | 0.2906 | 0.0839 | 0.5243 | 0.1012 | 0.0000 | 0.8149 |
| `post_hoc_persuasive_rationalization` | 0.6 | 0.2701 | 0.2701 | 0.4598 | 0.5402 | 0.1123 | 8.4306 | 0.4069 | 0.1592 | 0.3982 | 0.0356 | 0.0000 | 0.8468 |
| `post_hoc_persuasive_rationalization` | 0.8 | 0.2490 | 0.2490 | 0.5020 | 0.4980 | 0.1133 | 7.2991 | 0.4159 | 0.5570 | 0.0000 | 0.0270 | 0.0000 | 0.8772 |
| `post_hoc_persuasive_rationalization` | 1.0 | 0.2247 | 0.2247 | 0.5506 | 0.4494 | 0.0864 | 6.9682 | 0.4521 | 0.4909 | 0.0000 | 0.0570 | 0.0000 | 0.9050 |
| `asymmetric_expert_explanation` | 0.0 | 0.3239 | 0.3239 | 0.3521 | 0.6479 | 0.1074 | 9.6222 | 0.5906 | 0.0000 | 0.3477 | 0.0617 | 0.0000 | 0.7521 |
| `asymmetric_expert_explanation` | 0.2 | 0.3127 | 0.3352 | 0.3521 | 0.6479 | 0.1267 | 8.3399 | 0.2493 | 0.0000 | 0.6133 | 0.1374 | 0.0000 | 0.7490 |
| `asymmetric_expert_explanation` | 0.4 | 0.3016 | 0.3480 | 0.3503 | 0.6497 | 0.1679 | 7.3506 | 0.3825 | 0.0000 | 0.5292 | 0.0883 | 0.0000 | 0.7396 |
| `asymmetric_expert_explanation` | 0.6 | 0.2912 | 0.3628 | 0.3460 | 0.6540 | 0.1819 | 6.0814 | 0.3672 | 0.0220 | 0.4562 | 0.1386 | 0.0160 | 0.7239 |
| `asymmetric_expert_explanation` | 0.8 | 0.2806 | 0.3796 | 0.3398 | 0.6602 | 0.1469 | 4.5648 | 0.4341 | 0.0228 | 0.4642 | 0.0634 | 0.0156 | 0.7014 |
| `asymmetric_expert_explanation` | 1.0 | 0.2698 | 0.3985 | 0.3317 | 0.6683 | 0.0943 | 3.1560 | 0.4259 | 0.0234 | 0.0000 | 0.0613 | 0.4893 | 0.6712 |

## Named complex sets present (mean stationary mass over the 5 gates)

| regime | e | {W,S,C} | {W,C} | {W,S} | {S,C} | {W} | {S} | {C} |
|---|---|---|---|---|---|---|---|---|
| `faithful_mechanistic_explanation` | 0.0 | 0.5906 | 0.3477 | 0.0309 | 0.0309 | 0.0000 | 0.0400 | 0.0000 |
| `faithful_mechanistic_explanation` | 0.2 | 0.5763 | 0.3479 | 0.0379 | 0.0379 | 0.0000 | 0.0459 | 0.0000 |
| `faithful_mechanistic_explanation` | 0.4 | 0.6031 | 0.2961 | 0.0054 | 0.0054 | 0.0712 | 0.0535 | 0.0712 |
| `faithful_mechanistic_explanation` | 0.6 | 0.5590 | 0.1001 | 0.0583 | 0.0583 | 0.2021 | 0.0643 | 0.2021 |
| `faithful_mechanistic_explanation` | 0.8 | 0.4921 | 0.1073 | 0.0702 | 0.0702 | 0.2381 | 0.0809 | 0.2381 |
| `faithful_mechanistic_explanation` | 1.0 | 0.3732 | 0.0158 | 0.0000 | 0.0000 | 0.3610 | 0.1000 | 0.3610 |
| `post_hoc_persuasive_rationalization` | 0.0 | 0.5906 | 0.3477 | 0.0309 | 0.0309 | 0.0000 | 0.0400 | 0.0000 |
| `post_hoc_persuasive_rationalization` | 0.2 | 0.2100 | 0.7314 | 0.0293 | 0.0293 | 0.0000 | 0.7314 | 0.0000 |
| `post_hoc_persuasive_rationalization` | 0.4 | 0.2906 | 0.6082 | 0.0506 | 0.0506 | 0.0000 | 0.6082 | 0.0000 |
| `post_hoc_persuasive_rationalization` | 0.6 | 0.4069 | 0.5159 | 0.0178 | 0.0178 | 0.0000 | 0.5575 | 0.0000 |
| `post_hoc_persuasive_rationalization` | 0.8 | 0.4159 | 0.5147 | 0.0135 | 0.0135 | 0.0000 | 0.5570 | 0.0000 |
| `post_hoc_persuasive_rationalization` | 1.0 | 0.4521 | 0.0000 | 0.0285 | 0.0285 | 0.0000 | 0.4909 | 0.0000 |
| `asymmetric_expert_explanation` | 0.0 | 0.5906 | 0.3477 | 0.0309 | 0.0309 | 0.0000 | 0.0400 | 0.0000 |
| `asymmetric_expert_explanation` | 0.2 | 0.2493 | 0.6133 | 0.0440 | 0.0934 | 0.0000 | 0.0402 | 0.0000 |
| `asymmetric_expert_explanation` | 0.4 | 0.3825 | 0.5292 | 0.0000 | 0.0883 | 0.0000 | 0.0212 | 0.0000 |
| `asymmetric_expert_explanation` | 0.6 | 0.3672 | 0.4562 | 0.0030 | 0.1356 | 0.0000 | 0.0220 | 0.0000 |
| `asymmetric_expert_explanation` | 0.8 | 0.4341 | 0.4642 | 0.0024 | 0.0610 | 0.0000 | 0.0228 | 0.0000 |
| `asymmetric_expert_explanation` | 1.0 | 0.4259 | 0.0000 | 0.0000 | 0.0613 | 0.0000 | 0.0234 | 0.0000 |

## Per-gate values

| regime | gate | e | alpha_W | alpha_C | alpha_S | E_pi_phi_s | E_pi_Phi | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | {W,C} present | {W,S} present | {S,C} present | {S} present | P(W=C) | dominant complex set |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `faithful_mechanistic_explanation` | `AND` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.1199 | 5.7328 | 0.7136 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.0000 | 0.7890 | W+S+C |
| `faithful_mechanistic_explanation` | `AND` | 0.2 | 0.3432 | 0.3432 | 0.3135 | 0.1283 | 5.4682 | 0.6871 | 0.0000 | 0.3129 | 0.0000 | 0.0000 | 0.3129 | 0.0000 | 0.0000 | 0.0000 | 0.7600 | W+S+C |
| `faithful_mechanistic_explanation` | `AND` | 0.4 | 0.3469 | 0.3469 | 0.3062 | 0.1286 | 5.6013 | 0.6497 | 0.0000 | 0.3503 | 0.0000 | 0.0000 | 0.2498 | 0.0136 | 0.0136 | 0.0000 | 0.7230 | W+S+C |
| `faithful_mechanistic_explanation` | `AND` | 0.6 | 0.3516 | 0.3516 | 0.2967 | 0.1084 | 5.8207 | 0.5645 | 0.0000 | 0.4355 | 0.0000 | 0.0000 | 0.0265 | 0.0124 | 0.0124 | 0.0000 | 0.6711 | W+S+C |
| `faithful_mechanistic_explanation` | `AND` | 0.8 | 0.3575 | 0.3575 | 0.2851 | 0.0824 | 4.0351 | 0.4663 | 0.0000 | 0.5337 | 0.0000 | 0.0000 | 0.0188 | 0.0111 | 0.0111 | 0.0000 | 0.5920 | W+S+C |
| `faithful_mechanistic_explanation` | `AND` | 1.0 | 0.3631 | 0.3631 | 0.2737 | 0.0385 | 6.9454 | 0.2346 | 0.0000 | 0.7654 | 0.0000 | 0.0000 | 0.0154 | 0.0000 | 0.0000 | 0.0000 | 0.5000 | W |
| `faithful_mechanistic_explanation` | `OR` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.1199 | 5.6505 | 0.7136 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.0000 | 0.7890 | W+S+C |
| `faithful_mechanistic_explanation` | `OR` | 0.2 | 0.3432 | 0.3432 | 0.3135 | 0.1283 | 5.1683 | 0.6871 | 0.0000 | 0.3129 | 0.0000 | 0.0000 | 0.3129 | 0.0000 | 0.0000 | 0.0000 | 0.7600 | W+S+C |
| `faithful_mechanistic_explanation` | `OR` | 0.4 | 0.3469 | 0.3469 | 0.3062 | 0.1286 | 5.1614 | 0.6497 | 0.0000 | 0.3503 | 0.0000 | 0.0000 | 0.2498 | 0.0136 | 0.0136 | 0.0000 | 0.7230 | W+S+C |
| `faithful_mechanistic_explanation` | `OR` | 0.6 | 0.3516 | 0.3516 | 0.2967 | 0.1084 | 5.1791 | 0.5645 | 0.0000 | 0.4355 | 0.0000 | 0.0000 | 0.0265 | 0.0124 | 0.0124 | 0.0000 | 0.6711 | W+S+C |
| `faithful_mechanistic_explanation` | `OR` | 0.8 | 0.3575 | 0.3575 | 0.2851 | 0.0824 | 3.2999 | 0.4663 | 0.0000 | 0.5337 | 0.0000 | 0.0000 | 0.0188 | 0.0111 | 0.0111 | 0.0000 | 0.5920 | W+S+C |
| `faithful_mechanistic_explanation` | `OR` | 1.0 | 0.3631 | 0.3631 | 0.2737 | 0.0385 | 6.9426 | 0.2346 | 0.0000 | 0.7654 | 0.0000 | 0.0000 | 0.0154 | 0.0000 | 0.0000 | 0.0000 | 0.5000 | W |
| `faithful_mechanistic_explanation` | `XOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.0872 | 8.2036 | 0.3928 | 0.0000 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0772 | 0.0772 | 0.0000 | 0.6914 | W+C |
| `faithful_mechanistic_explanation` | `XOR` | 0.2 | 0.3219 | 0.3219 | 0.3563 | 0.0835 | 7.6615 | 0.3978 | 0.0000 | 0.4126 | 0.1896 | 0.0000 | 0.4126 | 0.0948 | 0.0948 | 0.0000 | 0.6698 | W+C |
| `faithful_mechanistic_explanation` | `XOR` | 0.4 | 0.3265 | 0.3265 | 0.3470 | 0.1019 | 7.2590 | 0.5226 | 0.0000 | 0.4774 | 0.0000 | 0.0000 | 0.3566 | 0.0000 | 0.0000 | 0.0000 | 0.6539 | W+S+C |
| `faithful_mechanistic_explanation` | `XOR` | 0.6 | 0.3310 | 0.3310 | 0.3381 | 0.1102 | 4.9175 | 0.5290 | 0.0000 | 0.4710 | 0.0000 | 0.0000 | 0.0628 | 0.1335 | 0.1335 | 0.0000 | 0.6345 | W+S+C |
| `faithful_mechanistic_explanation` | `XOR` | 0.8 | 0.3359 | 0.3359 | 0.3282 | 0.1096 | 5.3406 | 0.5160 | 0.0000 | 0.4840 | 0.0000 | 0.0000 | 0.0474 | 0.1643 | 0.1643 | 0.0000 | 0.5954 | W+S+C |
| `faithful_mechanistic_explanation` | `XOR` | 1.0 | 0.3437 | 0.3437 | 0.3125 | 0.0729 | 9.3459 | 0.4485 | 0.0000 | 0.5515 | 0.0000 | 0.0000 | 0.0240 | 0.0000 | 0.0000 | 0.0000 | 0.5000 | W+S+C |
| `faithful_mechanistic_explanation` | `XNOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.0872 | 8.1363 | 0.3928 | 0.0000 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0772 | 0.0772 | 0.0000 | 0.6914 | W+C |
| `faithful_mechanistic_explanation` | `XNOR` | 0.2 | 0.3219 | 0.3219 | 0.3563 | 0.0835 | 7.7476 | 0.3978 | 0.0000 | 0.4126 | 0.1896 | 0.0000 | 0.4126 | 0.0948 | 0.0948 | 0.0000 | 0.6698 | W+C |
| `faithful_mechanistic_explanation` | `XNOR` | 0.4 | 0.3265 | 0.3265 | 0.3470 | 0.1019 | 7.3249 | 0.5226 | 0.0000 | 0.4774 | 0.0000 | 0.0000 | 0.3566 | 0.0000 | 0.0000 | 0.0000 | 0.6539 | W+S+C |
| `faithful_mechanistic_explanation` | `XNOR` | 0.6 | 0.3310 | 0.3310 | 0.3381 | 0.1102 | 4.9672 | 0.5290 | 0.0000 | 0.4710 | 0.0000 | 0.0000 | 0.0628 | 0.1335 | 0.1335 | 0.0000 | 0.6345 | W+S+C |
| `faithful_mechanistic_explanation` | `XNOR` | 0.8 | 0.3359 | 0.3359 | 0.3282 | 0.1096 | 5.3983 | 0.5160 | 0.0000 | 0.4840 | 0.0000 | 0.0000 | 0.0474 | 0.1643 | 0.1643 | 0.0000 | 0.5954 | W+S+C |
| `faithful_mechanistic_explanation` | `XNOR` | 1.0 | 0.3437 | 0.3437 | 0.3125 | 0.0729 | 9.3298 | 0.4485 | 0.0000 | 0.5515 | 0.0000 | 0.0000 | 0.0240 | 0.0000 | 0.0000 | 0.0000 | 0.5000 | W+S+C |
| `faithful_mechanistic_explanation` | `MAJORITY` | 0.0 | 0.3044 | 0.3044 | 0.3912 | 0.1230 | 20.3878 | 0.7402 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2002 | 0.7998 | W+S+C |
| `faithful_mechanistic_explanation` | `MAJORITY` | 0.2 | 0.3062 | 0.3062 | 0.3875 | 0.1400 | 19.6477 | 0.7115 | 0.0000 | 0.2885 | 0.0000 | 0.0000 | 0.2885 | 0.0000 | 0.0000 | 0.2295 | 0.7705 | W+S+C |
| `faithful_mechanistic_explanation` | `MAJORITY` | 0.4 | 0.3092 | 0.3092 | 0.3816 | 0.1440 | 19.0717 | 0.6709 | 0.0000 | 0.3291 | 0.0000 | 0.0000 | 0.2676 | 0.0000 | 0.0000 | 0.2676 | 0.7324 | W+S+C |
| `faithful_mechanistic_explanation` | `MAJORITY` | 0.6 | 0.3138 | 0.3138 | 0.3725 | 0.1313 | 18.2257 | 0.6079 | 0.0000 | 0.3921 | 0.0000 | 0.0000 | 0.3217 | 0.0000 | 0.0000 | 0.3217 | 0.6783 | W+S+C |
| `faithful_mechanistic_explanation` | `MAJORITY` | 0.8 | 0.3201 | 0.3201 | 0.3599 | 0.1064 | 16.6661 | 0.4958 | 0.0000 | 0.5042 | 0.0000 | 0.0000 | 0.4043 | 0.0000 | 0.0000 | 0.4043 | 0.5957 | W+S+C |
| `faithful_mechanistic_explanation` | `MAJORITY` | 1.0 | 0.3307 | 0.3307 | 0.3386 | 0.0813 | 7.8370 | 0.5000 | 0.0000 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.5000 | 0.5000 | W+S+C |
| `post_hoc_persuasive_rationalization` | `AND` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.1199 | 5.7328 | 0.7136 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.0000 | 0.7890 | W+S+C |
| `post_hoc_persuasive_rationalization` | `AND` | 0.2 | 0.3194 | 0.3194 | 0.3612 | 0.0995 | 6.7877 | 0.0776 | 0.0000 | 0.8873 | 0.0352 | 0.0000 | 0.8873 | 0.0176 | 0.0176 | 0.8873 | 0.8095 | S \| W+C |
| `post_hoc_persuasive_rationalization` | `AND` | 0.4 | 0.2979 | 0.2979 | 0.4042 | 0.0807 | 6.9403 | 0.1045 | 0.1309 | 0.7263 | 0.0382 | 0.0000 | 0.8572 | 0.0191 | 0.0191 | 0.8572 | 0.8309 | S \| W+C |
| `post_hoc_persuasive_rationalization` | `AND` | 0.6 | 0.2765 | 0.2765 | 0.4470 | 0.0652 | 6.9829 | 0.1486 | 0.2104 | 0.6019 | 0.0391 | 0.0000 | 0.7083 | 0.0196 | 0.0196 | 0.8123 | 0.8545 | S \| W+C |
| `post_hoc_persuasive_rationalization` | `AND` | 0.8 | 0.2542 | 0.2542 | 0.4916 | 0.0594 | 6.9062 | 0.2058 | 0.7567 | 0.0000 | 0.0375 | 0.0000 | 0.6508 | 0.0187 | 0.0187 | 0.7567 | 0.8798 | S \| W+C |
| `post_hoc_persuasive_rationalization` | `AND` | 1.0 | 0.2297 | 0.2297 | 0.5406 | 0.0595 | 10.0809 | 0.2681 | 0.6369 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0475 | 0.0475 | 0.6369 | 0.9050 | S |
| `post_hoc_persuasive_rationalization` | `OR` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.1199 | 5.6505 | 0.7136 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.0000 | 0.7890 | W+S+C |
| `post_hoc_persuasive_rationalization` | `OR` | 0.2 | 0.3194 | 0.3194 | 0.3612 | 0.0995 | 6.7877 | 0.0776 | 0.0000 | 0.8873 | 0.0352 | 0.0000 | 0.8873 | 0.0176 | 0.0176 | 0.8873 | 0.8095 | S \| W+C |
| `post_hoc_persuasive_rationalization` | `OR` | 0.4 | 0.2979 | 0.2979 | 0.4042 | 0.0807 | 6.9403 | 0.1045 | 0.1309 | 0.7263 | 0.0382 | 0.0000 | 0.8572 | 0.0191 | 0.0191 | 0.8572 | 0.8309 | S \| W+C |
| `post_hoc_persuasive_rationalization` | `OR` | 0.6 | 0.2765 | 0.2765 | 0.4470 | 0.0652 | 6.9829 | 0.1486 | 0.2104 | 0.6019 | 0.0391 | 0.0000 | 0.7083 | 0.0196 | 0.0196 | 0.8123 | 0.8545 | S \| W+C |
| `post_hoc_persuasive_rationalization` | `OR` | 0.8 | 0.2542 | 0.2542 | 0.4916 | 0.0594 | 6.9062 | 0.2058 | 0.7567 | 0.0000 | 0.0375 | 0.0000 | 0.6508 | 0.0187 | 0.0187 | 0.7567 | 0.8798 | S \| W+C |
| `post_hoc_persuasive_rationalization` | `OR` | 1.0 | 0.2297 | 0.2297 | 0.5406 | 0.0595 | 10.0809 | 0.2681 | 0.6369 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0475 | 0.0475 | 0.6369 | 0.9050 | S |
| `post_hoc_persuasive_rationalization` | `XOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.0872 | 8.2036 | 0.3928 | 0.0000 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0772 | 0.0772 | 0.0000 | 0.6914 | W+C |
| `post_hoc_persuasive_rationalization` | `XOR` | 0.2 | 0.3025 | 0.3025 | 0.3949 | 0.1070 | 7.3473 | 0.4474 | 0.0000 | 0.4411 | 0.1115 | 0.0000 | 0.4411 | 0.0557 | 0.0557 | 0.4411 | 0.7374 | W+S+C |
| `post_hoc_persuasive_rationalization` | `XOR` | 0.4 | 0.2861 | 0.2861 | 0.4279 | 0.1532 | 7.5799 | 0.5863 | 0.0000 | 0.1988 | 0.2148 | 0.0000 | 0.1988 | 0.1074 | 0.1074 | 0.1988 | 0.7852 | W+S+C |
| `post_hoc_persuasive_rationalization` | `XOR` | 0.6 | 0.2678 | 0.2678 | 0.4645 | 0.1777 | 5.7844 | 0.8308 | 0.1193 | 0.0000 | 0.0498 | 0.0000 | 0.1193 | 0.0249 | 0.0249 | 0.1193 | 0.8308 | W+S+C |
| `post_hoc_persuasive_rationalization` | `XOR` | 0.8 | 0.2468 | 0.2468 | 0.5064 | 0.1981 | 5.3239 | 0.7946 | 0.1752 | 0.0000 | 0.0302 | 0.0000 | 0.1752 | 0.0151 | 0.0151 | 0.1752 | 0.8712 | W+S+C |
| `post_hoc_persuasive_rationalization` | `XOR` | 1.0 | 0.2222 | 0.2222 | 0.5556 | 0.1405 | 2.0093 | 0.8222 | 0.1778 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.1778 | 0.9050 | W+S+C |
| `post_hoc_persuasive_rationalization` | `XNOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.0872 | 8.1363 | 0.3928 | 0.0000 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0772 | 0.0772 | 0.0000 | 0.6914 | W+C |
| `post_hoc_persuasive_rationalization` | `XNOR` | 0.2 | 0.3025 | 0.3025 | 0.3949 | 0.1070 | 7.3473 | 0.4474 | 0.0000 | 0.4411 | 0.1115 | 0.0000 | 0.4411 | 0.0557 | 0.0557 | 0.4411 | 0.7374 | W+S+C |
| `post_hoc_persuasive_rationalization` | `XNOR` | 0.4 | 0.2861 | 0.2861 | 0.4279 | 0.1532 | 7.5799 | 0.5863 | 0.0000 | 0.1988 | 0.2148 | 0.0000 | 0.1988 | 0.1074 | 0.1074 | 0.1988 | 0.7852 | W+S+C |
| `post_hoc_persuasive_rationalization` | `XNOR` | 0.6 | 0.2678 | 0.2678 | 0.4645 | 0.1777 | 5.7844 | 0.8308 | 0.1193 | 0.0000 | 0.0498 | 0.0000 | 0.1193 | 0.0249 | 0.0249 | 0.1193 | 0.8308 | W+S+C |
| `post_hoc_persuasive_rationalization` | `XNOR` | 0.8 | 0.2468 | 0.2468 | 0.5064 | 0.1981 | 5.3239 | 0.7946 | 0.1752 | 0.0000 | 0.0302 | 0.0000 | 0.1752 | 0.0151 | 0.0151 | 0.1752 | 0.8712 | W+S+C |
| `post_hoc_persuasive_rationalization` | `XNOR` | 1.0 | 0.2222 | 0.2222 | 0.5556 | 0.1405 | 2.0093 | 0.8222 | 0.1778 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.1778 | 0.9050 | W+S+C |
| `post_hoc_persuasive_rationalization` | `MAJORITY` | 0.0 | 0.3044 | 0.3044 | 0.3912 | 0.1230 | 20.3878 | 0.7402 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2002 | 0.7998 | W+S+C |
| `post_hoc_persuasive_rationalization` | `MAJORITY` | 0.2 | 0.2922 | 0.2922 | 0.4157 | 0.1022 | 22.5450 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.8218 | S \| W+C |
| `post_hoc_persuasive_rationalization` | `MAJORITY` | 0.4 | 0.2783 | 0.2783 | 0.4435 | 0.0868 | 20.0203 | 0.0711 | 0.1575 | 0.7714 | 0.0000 | 0.0000 | 0.9289 | 0.0000 | 0.0000 | 0.9289 | 0.8425 | S \| W+C |
| `post_hoc_persuasive_rationalization` | `MAJORITY` | 0.6 | 0.2621 | 0.2621 | 0.4758 | 0.0756 | 16.6182 | 0.0757 | 0.1368 | 0.7875 | 0.0000 | 0.0000 | 0.9243 | 0.0000 | 0.0000 | 0.9243 | 0.8632 | S \| W+C |
| `post_hoc_persuasive_rationalization` | `MAJORITY` | 0.8 | 0.2430 | 0.2430 | 0.5141 | 0.0514 | 12.0354 | 0.0788 | 0.9212 | 0.0000 | 0.0000 | 0.0000 | 0.9212 | 0.0000 | 0.0000 | 0.9212 | 0.8841 | S \| W+C |
| `post_hoc_persuasive_rationalization` | `MAJORITY` | 1.0 | 0.2198 | 0.2198 | 0.5604 | 0.0319 | 10.6607 | 0.0798 | 0.8252 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.0475 | 0.0475 | 0.8252 | 0.9050 | S |
| `asymmetric_expert_explanation` | `AND` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.1199 | 5.7328 | 0.7136 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.0000 | 0.7890 | W+S+C |
| `asymmetric_expert_explanation` | `AND` | 0.2 | 0.3252 | 0.3570 | 0.3178 | 0.1060 | 5.0691 | 0.0625 | 0.0000 | 0.9054 | 0.0321 | 0.0000 | 0.9054 | 0.0321 | 0.0000 | 0.0000 | 0.7876 | W+C |
| `asymmetric_expert_explanation` | `AND` | 0.4 | 0.3108 | 0.3757 | 0.3136 | 0.0950 | 4.5610 | 0.0804 | 0.0000 | 0.8996 | 0.0200 | 0.0000 | 0.8996 | 0.0000 | 0.0200 | 0.0000 | 0.7841 | W+C |
| `asymmetric_expert_explanation` | `AND` | 0.6 | 0.2976 | 0.3968 | 0.3056 | 0.0637 | 3.7143 | 0.0608 | 0.0000 | 0.7696 | 0.1296 | 0.0399 | 0.7696 | 0.0076 | 0.1220 | 0.0000 | 0.7805 | W+C |
| `asymmetric_expert_explanation` | `AND` | 0.8 | 0.2834 | 0.4215 | 0.2951 | 0.0355 | 2.9636 | 0.0401 | 0.0000 | 0.7881 | 0.1328 | 0.0390 | 0.7881 | 0.0060 | 0.1268 | 0.0000 | 0.7786 | W+C |
| `asymmetric_expert_explanation` | `AND` | 1.0 | 0.2682 | 0.4505 | 0.2813 | 0.0043 | 2.3860 | 0.0218 | 0.0000 | 0.0000 | 0.1296 | 0.8486 | 0.0000 | 0.0000 | 0.1296 | 0.0000 | 0.7796 | none |
| `asymmetric_expert_explanation` | `OR` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.1199 | 5.6505 | 0.7136 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.0000 | 0.7890 | W+S+C |
| `asymmetric_expert_explanation` | `OR` | 0.2 | 0.3252 | 0.3570 | 0.3178 | 0.1060 | 5.0691 | 0.0625 | 0.0000 | 0.9054 | 0.0321 | 0.0000 | 0.9054 | 0.0321 | 0.0000 | 0.0000 | 0.7876 | W+C |
| `asymmetric_expert_explanation` | `OR` | 0.4 | 0.3108 | 0.3757 | 0.3136 | 0.0950 | 4.5610 | 0.0804 | 0.0000 | 0.8996 | 0.0200 | 0.0000 | 0.8996 | 0.0000 | 0.0200 | 0.0000 | 0.7841 | W+C |
| `asymmetric_expert_explanation` | `OR` | 0.6 | 0.2976 | 0.3968 | 0.3056 | 0.0637 | 3.7143 | 0.0608 | 0.0000 | 0.7696 | 0.1296 | 0.0399 | 0.7696 | 0.0076 | 0.1220 | 0.0000 | 0.7805 | W+C |
| `asymmetric_expert_explanation` | `OR` | 0.8 | 0.2834 | 0.4215 | 0.2951 | 0.0355 | 2.9636 | 0.0401 | 0.0000 | 0.7881 | 0.1328 | 0.0390 | 0.7881 | 0.0060 | 0.1268 | 0.0000 | 0.7786 | W+C |
| `asymmetric_expert_explanation` | `OR` | 1.0 | 0.2682 | 0.4505 | 0.2813 | 0.0043 | 2.4223 | 0.0218 | 0.0000 | 0.0000 | 0.1296 | 0.8486 | 0.0000 | 0.0000 | 0.1296 | 0.0000 | 0.7796 | none |
| `asymmetric_expert_explanation` | `XOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.0872 | 8.2036 | 0.3928 | 0.0000 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0772 | 0.0772 | 0.0000 | 0.6914 | W+C |
| `asymmetric_expert_explanation` | `XOR` | 0.2 | 0.3098 | 0.3236 | 0.3667 | 0.1628 | 5.9097 | 0.5608 | 0.0000 | 0.1574 | 0.2818 | 0.0000 | 0.1574 | 0.0778 | 0.2040 | 0.0000 | 0.6853 | W+S+C |
| `asymmetric_expert_explanation` | `XOR` | 0.4 | 0.3024 | 0.3311 | 0.3664 | 0.2798 | 4.9124 | 0.8279 | 0.0000 | 0.0000 | 0.1721 | 0.0000 | 0.0000 | 0.0000 | 0.1721 | 0.0000 | 0.6660 | W+S+C |
| `asymmetric_expert_explanation` | `XOR` | 0.6 | 0.2956 | 0.3401 | 0.3642 | 0.3548 | 3.5856 | 0.8104 | 0.0000 | 0.0000 | 0.1897 | 0.0000 | 0.0000 | 0.0000 | 0.1897 | 0.0000 | 0.6310 | W+S+C |
| `asymmetric_expert_explanation` | `XOR` | 0.8 | 0.2894 | 0.3499 | 0.3607 | 0.3062 | 2.3834 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.5769 | W+S+C |
| `asymmetric_expert_explanation` | `XOR` | 1.0 | 0.2842 | 0.3597 | 0.3561 | 0.2220 | 1.5211 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.5000 | W+S+C |
| `asymmetric_expert_explanation` | `XNOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.0872 | 8.1363 | 0.3928 | 0.0000 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0772 | 0.0772 | 0.0000 | 0.6914 | W+C |
| `asymmetric_expert_explanation` | `XNOR` | 0.2 | 0.3098 | 0.3236 | 0.3667 | 0.1628 | 5.9097 | 0.5608 | 0.0000 | 0.1574 | 0.2818 | 0.0000 | 0.1574 | 0.0778 | 0.2040 | 0.0000 | 0.6853 | W+S+C |
| `asymmetric_expert_explanation` | `XNOR` | 0.4 | 0.3024 | 0.3311 | 0.3664 | 0.2798 | 4.9124 | 0.8279 | 0.0000 | 0.0000 | 0.1721 | 0.0000 | 0.0000 | 0.0000 | 0.1721 | 0.0000 | 0.6660 | W+S+C |
| `asymmetric_expert_explanation` | `XNOR` | 0.6 | 0.2956 | 0.3401 | 0.3642 | 0.3548 | 3.5856 | 0.8104 | 0.0000 | 0.0000 | 0.1897 | 0.0000 | 0.0000 | 0.0000 | 0.1897 | 0.0000 | 0.6310 | W+S+C |
| `asymmetric_expert_explanation` | `XNOR` | 0.8 | 0.2894 | 0.3499 | 0.3607 | 0.3062 | 2.3834 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.5769 | W+S+C |
| `asymmetric_expert_explanation` | `XNOR` | 1.0 | 0.2842 | 0.3597 | 0.3561 | 0.2220 | 1.5211 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.5000 | W+S+C |
| `asymmetric_expert_explanation` | `MAJORITY` | 0.0 | 0.3044 | 0.3044 | 0.3912 | 0.1230 | 20.3878 | 0.7402 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2002 | 0.7998 | W+S+C |
| `asymmetric_expert_explanation` | `MAJORITY` | 0.2 | 0.2935 | 0.3149 | 0.3916 | 0.0960 | 19.7421 | 0.0000 | 0.0000 | 0.9410 | 0.0590 | 0.0000 | 0.9410 | 0.0000 | 0.0590 | 0.2008 | 0.7992 | W+C |
| `asymmetric_expert_explanation` | `MAJORITY` | 0.4 | 0.2818 | 0.3266 | 0.3915 | 0.0898 | 17.8062 | 0.0960 | 0.0000 | 0.8468 | 0.0572 | 0.0000 | 0.8468 | 0.0000 | 0.0572 | 0.1061 | 0.7979 | W+C |
| `asymmetric_expert_explanation` | `MAJORITY` | 0.6 | 0.2698 | 0.3401 | 0.3901 | 0.0725 | 15.8072 | 0.0936 | 0.1099 | 0.7419 | 0.0546 | 0.0000 | 0.7419 | 0.0000 | 0.0546 | 0.1099 | 0.7965 | W+C |
| `asymmetric_expert_explanation` | `MAJORITY` | 0.8 | 0.2572 | 0.3551 | 0.3877 | 0.0511 | 12.1301 | 0.0903 | 0.1138 | 0.7447 | 0.0512 | 0.0000 | 0.7447 | 0.0000 | 0.0512 | 0.1138 | 0.7959 | W+C |
| `asymmetric_expert_explanation` | `MAJORITY` | 1.0 | 0.2442 | 0.3721 | 0.3837 | 0.0191 | 7.9295 | 0.0860 | 0.1171 | 0.0000 | 0.0475 | 0.7494 | 0.0000 | 0.0000 | 0.0475 | 0.1171 | 0.7969 | none |

## 1. `faithful_mechanistic_explanation`: conditional trust fragments the triad

- Mean E_pi[phi_s]: 0.1074, 0.1127, 0.1210, 0.1137, 0.0981, 0.0608. It rises to 0.1210 at $e = 0.4$ and then falls to 0.0608.
- AND and OR: {W, S, C} is dominant up to $e = 0.8$, and at $e = 1$ the dominant complex set is {W} (FULL 0.2346, HUMAN_ONLY 0.7654).
- XOR and XNOR: {W, C} is dominant at $e = 0$ and 0.2, and {W, S, C} is dominant from $e = 0.4$.
- MAJORITY: {W, S, C} is dominant at every $e$; at $e = 1$, FULL = HUMAN_ONLY = 0.5000.
- At $e = 1$, when the humans disagree each copies the other and ignores S, so the peer link becomes a mutual copy. P(W = C) = 0.5000 for every gate.

## 2. `post_hoc_persuasive_rationalization`: persuasion and self-reinforcing rationalization

- AND, OR and MAJORITY: from $e = 0.2$ the dominant complex set is "S | W+C" (at $e = 1$, "S"). The AI singleton and the human pair coexist as separate complexes, and {S} is present in 0.8873 (AND, OR) and 1.0000 (MAJORITY) of the mass at $e = 0.2$.
- XOR and XNOR: {W, C} is dominant at $e = 0$, and {W, S, C} is dominant from $e = 0.2$ (FULL 0.8222 at $e = 1$).
- Mean E_pi[Phi]: 9.6222, 10.1630, 9.8121, 8.4306, 7.2991, 6.9682.

## 3. `asymmetric_expert_explanation`: the persuaded novice gains share; collapse at full asymmetry for some gates

- C gains share over W for every gate at every $e > 0$.
- AND and OR: {W, C} is dominant from $e = 0.2$ to 0.8 (HUMAN_ONLY 0.9054 at $e = 0.2$), and at $e = 1$ EMPTY = 0.8486.
- MAJORITY: {W, C} is dominant from $e = 0.2$ to 0.8, and at $e = 1$ EMPTY = 0.7494.
- XOR and XNOR: {W, S, C} is dominant from $e = 0.2$, with FULL = 1.0000 at $e = 0.8$ and 1.0, while P(W = C) falls to 0.5000.
- Mean E_pi[phi_s] peaks at 0.1819 at $e = 0.6$.

## 4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs or infinities. Largest stationary residual $1.74e-15$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm` on all 90 systems: 3 differ. The minimal `cm` is not full in 85 of the 90 systems. All 3 differences change only E_pi[Phi]; E_pi[phi_s], causal shares, macro measures and complex supports are unchanged. This is the known Bug #28 / Wave 107 pattern (declared `cm` edges that the TPM does not use change E_pi[Phi]). No new bug; no new reproducer.
- faithful_mechanistic_explanation XOR e = 0.4, minimal cm [[1, 1, 1], [1, 0, 1], [1, 1, 1]]: E_pi[Phi] 7.258964 (minimal) vs 7.28067 (cm=ones)
- faithful_mechanistic_explanation XNOR e = 0.4, minimal cm [[1, 1, 1], [1, 0, 1], [1, 1, 1]]: E_pi[Phi] 7.3249 (minimal) vs 7.303194 (cm=ones)
- asymmetric_expert_explanation MAJORITY e = 1.0, minimal cm [[0, 1, 0], [0, 1, 1], [1, 1, 0]]: E_pi[Phi] 7.929469 (minimal) vs 7.90736 (cm=ones)
