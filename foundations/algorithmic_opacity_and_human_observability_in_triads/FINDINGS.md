# Findings: Algorithmic Opacity and Human Observability in Triads (Wave 195)

All 90 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $1.85 \times 10^{-15}$, below $10^{-12}$, and every system had a unique stationary distribution. Computation took 74.2 s with 4 worker processes.

At $o = 0$ the three regimes are identical for every gate (TPMs checked). All means below are over the 5 gates unless a gate is named.

**Short answers**
- **All three kinds of opacity move the main complex from the full triad toward the human dyad** $\{W, C\}$, and all three lower the AI's causal share $\alpha_S$. They differ in how far this goes and in whether it is symmetric.
- **Output noise on $S$:** mean $\alpha_S$ falls from 0.3521 to 0.2778 and mean $\alpha_H$ rises from 0.6479 to 0.7222. At $o = 1$, $\{W, C\}$ is the main complex in every state for every gate, and the full triad is never the main complex. Both humans gain equally.
- **Asymmetric transparency:** the effect is small and uneven. Mean $\alpha_S$ falls only to 0.3362. $W$, who still reads $S$ clearly, gains share (0.3239 to 0.3575) while $C$, whose view of $S$ is blurred, loses share (0.3239 to 0.3063). At $o = 1$ the full triad returns as the dominant complex for `AND`, `OR` and `MAJORITY`.
- **Mutual black box with human compensation:** the strongest shift. Mean $\alpha_S$ falls to 0.2171 and mean $\alpha_H$ rises to 0.7829. $\{W, C\}$ is the main complex in every state from $o = 0.4$ on, and $P(W = C)$ falls to 0.5000 at $o = 1$.

## Means over the 5 gates

| regime | o | alpha_W | alpha_C | alpha_S | alpha_H | E_pi_phi_s | E_pi_Phi | `TRUE_MACRO` strict | `FULL` | `PURE_AI` | `HUMAN_ONLY` | `MIXED` | `EMPTY` | P(W=C) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `output_noise_opacity` | 0.0 | 0.3239 | 0.3239 | 0.3521 | 0.6479 | 0.1074 | 9.6222 | 0.2917 | 0.5906 | 0.0000 | 0.3477 | 0.0617 | 0.0000 | 0.7521 |
| `output_noise_opacity` | 0.2 | 0.3271 | 0.3271 | 0.3457 | 0.6543 | 0.1035 | 7.5755 | 0.6677 | 0.1642 | 0.0503 | 0.6901 | 0.0954 | 0.0000 | 0.7072 |
| `output_noise_opacity` | 0.4 | 0.3315 | 0.3315 | 0.3369 | 0.6631 | 0.0836 | 5.6660 | 0.6086 | 0.1501 | 0.0583 | 0.6789 | 0.1126 | 0.0000 | 0.6761 |
| `output_noise_opacity` | 0.6 | 0.3383 | 0.3383 | 0.3235 | 0.6765 | 0.0547 | 3.9545 | 0.5865 | 0.1398 | 0.0000 | 0.8602 | 0.0000 | 0.0000 | 0.6540 |
| `output_noise_opacity` | 0.8 | 0.3481 | 0.3481 | 0.3038 | 0.6962 | 0.0243 | 2.1562 | 0.3618 | 0.0598 | 0.0000 | 0.9402 | 0.0000 | 0.0000 | 0.6382 |
| `output_noise_opacity` | 1.0 | 0.3611 | 0.3611 | 0.2778 | 0.7222 | 0.0000 | 0.8266 | 0.3730 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.6270 |
| `asymmetric_transparency` | 0.0 | 0.3239 | 0.3239 | 0.3521 | 0.6479 | 0.1074 | 9.6222 | 0.2917 | 0.5906 | 0.0000 | 0.3477 | 0.0617 | 0.0000 | 0.7521 |
| `asymmetric_transparency` | 0.2 | 0.3297 | 0.3207 | 0.3496 | 0.6504 | 0.1052 | 7.9894 | 0.8718 | 0.1545 | 0.0000 | 0.7334 | 0.1121 | 0.0000 | 0.6995 |
| `asymmetric_transparency` | 0.4 | 0.3360 | 0.3173 | 0.3468 | 0.6532 | 0.1061 | 6.5723 | 0.8329 | 0.1337 | 0.0000 | 0.7434 | 0.1229 | 0.0000 | 0.6531 |
| `asymmetric_transparency` | 0.6 | 0.3428 | 0.3137 | 0.3436 | 0.6564 | 0.0963 | 5.5847 | 0.9369 | 0.1182 | 0.0000 | 0.7606 | 0.1212 | 0.0000 | 0.6116 |
| `asymmetric_transparency` | 0.8 | 0.3500 | 0.3100 | 0.3401 | 0.6599 | 0.0866 | 4.3545 | 0.9181 | 0.1065 | 0.0000 | 0.7656 | 0.1279 | 0.0000 | 0.5741 |
| `asymmetric_transparency` | 1.0 | 0.3575 | 0.3063 | 0.3362 | 0.6638 | 0.1259 | 3.3628 | 0.9139 | 0.3338 | 0.0000 | 0.5323 | 0.1339 | 0.0000 | 0.5399 |
| `mutual_black_box_with_human_compensation` | 0.0 | 0.3239 | 0.3239 | 0.3521 | 0.6479 | 0.1074 | 9.6222 | 0.2917 | 0.5906 | 0.0000 | 0.3477 | 0.0617 | 0.0000 | 0.7521 |
| `mutual_black_box_with_human_compensation` | 0.2 | 0.3415 | 0.3415 | 0.3170 | 0.6830 | 0.0955 | 6.6668 | 0.3980 | 0.1384 | 0.0000 | 0.8616 | 0.0000 | 0.0000 | 0.6403 |
| `mutual_black_box_with_human_compensation` | 0.4 | 0.3586 | 0.3586 | 0.2828 | 0.7172 | 0.0510 | 4.9629 | 0.6454 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.5724 |
| `mutual_black_box_with_human_compensation` | 0.6 | 0.3733 | 0.3733 | 0.2533 | 0.7467 | 0.0200 | 3.7568 | 0.6162 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.5330 |
| `mutual_black_box_with_human_compensation` | 0.8 | 0.3844 | 0.3844 | 0.2313 | 0.7687 | 0.0047 | 3.2878 | 0.5973 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.5105 |
| `mutual_black_box_with_human_compensation` | 1.0 | 0.3914 | 0.3914 | 0.2171 | 0.7829 | 0.0000 | 3.8518 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.5000 |

## Named complex sets present (mean stationary mass over the 5 gates)

| regime | o | {W,S,C} | {W,C} | {W,S} | {S,C} | {W} | {S} | {C} |
|---|---|---|---|---|---|---|---|---|
| `output_noise_opacity` | 0.0 | 0.5906 | 0.3477 | 0.0309 | 0.0309 | 0.0000 | 0.0400 | 0.0000 |
| `output_noise_opacity` | 0.2 | 0.1642 | 0.7404 | 0.0477 | 0.0477 | 0.0000 | 0.0503 | 0.0000 |
| `output_noise_opacity` | 0.4 | 0.1501 | 0.7372 | 0.0563 | 0.0563 | 0.0000 | 0.0583 | 0.0000 |
| `output_noise_opacity` | 0.6 | 0.1398 | 0.8602 | 0.0000 | 0.0000 | 0.0000 | 0.0648 | 0.0000 |
| `output_noise_opacity` | 0.8 | 0.0598 | 0.9402 | 0.0000 | 0.0000 | 0.0000 | 0.0701 | 0.0000 |
| `output_noise_opacity` | 1.0 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| `asymmetric_transparency` | 0.0 | 0.5906 | 0.3477 | 0.0309 | 0.0309 | 0.0000 | 0.0400 | 0.0000 |
| `asymmetric_transparency` | 0.2 | 0.1545 | 0.7334 | 0.1043 | 0.0078 | 0.0000 | 0.0512 | 0.0000 |
| `asymmetric_transparency` | 0.4 | 0.1337 | 0.7434 | 0.1135 | 0.0094 | 0.0000 | 0.0614 | 0.0000 |
| `asymmetric_transparency` | 0.6 | 0.1182 | 0.7606 | 0.1212 | 0.0000 | 0.0000 | 0.0707 | 0.0000 |
| `asymmetric_transparency` | 0.8 | 0.1065 | 0.7656 | 0.1279 | 0.0000 | 0.0000 | 0.0792 | 0.0000 |
| `asymmetric_transparency` | 1.0 | 0.3338 | 0.5323 | 0.1339 | 0.0000 | 0.0000 | 0.0869 | 0.0000 |
| `mutual_black_box_with_human_compensation` | 0.0 | 0.5906 | 0.3477 | 0.0309 | 0.0309 | 0.0000 | 0.0400 | 0.0000 |
| `mutual_black_box_with_human_compensation` | 0.2 | 0.1384 | 0.8616 | 0.0000 | 0.0000 | 0.0000 | 0.0638 | 0.0000 |
| `mutual_black_box_with_human_compensation` | 0.4 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0798 | 0.0000 |
| `mutual_black_box_with_human_compensation` | 0.6 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0901 | 0.0000 |
| `mutual_black_box_with_human_compensation` | 0.8 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0966 | 0.0000 |
| `mutual_black_box_with_human_compensation` | 1.0 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.1000 | 0.0000 |

No state in any system is `EMPTY`, and neither human singleton $\{W\}$ or $\{C\}$ appears as a complex in any state. The AI singleton $\{S\}$ appears as a complex (not necessarily the main one) with growing mass in several regimes, reaching 0.1000 on average at $o = 1$ in the mutual black box.

## Per-gate values

| regime | gate | o | alpha_W | alpha_C | alpha_S | alpha_H | E_pi_phi_s | E_pi_Phi | `FULL` | `HUMAN_ONLY` | `MIXED` | {W,C} present | P(W=C) | dominant complex set |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `output_noise_opacity` | `AND` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.7328 | 0.7136 | 0.2864 | 0.0000 | 0.2864 | 0.7890 | `W+S+C` |
| `output_noise_opacity` | `AND` | 0.2 | 0.3406 | 0.3406 | 0.3188 | 0.6812 | 0.1035 | 5.0061 | 0.1048 | 0.8257 | 0.0695 | 0.8257 | 0.7317 | `W+C` |
| `output_noise_opacity` | `AND` | 0.4 | 0.3422 | 0.3422 | 0.3156 | 0.6844 | 0.0972 | 4.2959 | 0.1261 | 0.7702 | 0.1038 | 0.7702 | 0.6916 | `W+C` |
| `output_noise_opacity` | `AND` | 0.6 | 0.3459 | 0.3459 | 0.3082 | 0.6918 | 0.0742 | 3.2874 | 0.1399 | 0.8601 | 0.0000 | 0.8601 | 0.6628 | `W+C` |
| `output_noise_opacity` | `AND` | 0.8 | 0.3522 | 0.3522 | 0.2956 | 0.7044 | 0.0339 | 2.0136 | 0.1496 | 0.8504 | 0.0000 | 0.8504 | 0.6421 | `W+C` |
| `output_noise_opacity` | `AND` | 1.0 | 0.3611 | 0.3611 | 0.2778 | 0.7222 | 0.0000 | 0.8266 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.6270 | `W+C` |
| `output_noise_opacity` | `OR` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.6505 | 0.7136 | 0.2864 | 0.0000 | 0.2864 | 0.7890 | `W+S+C` |
| `output_noise_opacity` | `OR` | 0.2 | 0.3406 | 0.3406 | 0.3188 | 0.6812 | 0.1035 | 4.7875 | 0.1048 | 0.8257 | 0.0695 | 0.8257 | 0.7317 | `W+C` |
| `output_noise_opacity` | `OR` | 0.4 | 0.3422 | 0.3422 | 0.3156 | 0.6844 | 0.0972 | 4.1901 | 0.1261 | 0.7702 | 0.1038 | 0.7702 | 0.6916 | `W+C` |
| `output_noise_opacity` | `OR` | 0.6 | 0.3459 | 0.3459 | 0.3082 | 0.6918 | 0.0742 | 3.2550 | 0.1399 | 0.8601 | 0.0000 | 0.8601 | 0.6628 | `W+C` |
| `output_noise_opacity` | `OR` | 0.8 | 0.3522 | 0.3522 | 0.2956 | 0.7044 | 0.0339 | 1.9966 | 0.1496 | 0.8504 | 0.0000 | 0.8504 | 0.6421 | `W+C` |
| `output_noise_opacity` | `OR` | 1.0 | 0.3611 | 0.3611 | 0.2778 | 0.7222 | 0.0000 | 0.8266 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.6270 | `W+C` |
| `output_noise_opacity` | `XOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.4529 | 0.6914 | `W+C` |
| `output_noise_opacity` | `XOR` | 0.2 | 0.3221 | 0.3221 | 0.3557 | 0.6443 | 0.1118 | 6.2839 | 0.3057 | 0.5252 | 0.1691 | 0.5252 | 0.6618 | `W+C` |
| `output_noise_opacity` | `XOR` | 0.4 | 0.3278 | 0.3278 | 0.3443 | 0.6557 | 0.0823 | 4.4895 | 0.2493 | 0.5730 | 0.1778 | 0.5730 | 0.6445 | `W+C` |
| `output_noise_opacity` | `XOR` | 0.6 | 0.3359 | 0.3359 | 0.3282 | 0.6718 | 0.0447 | 3.0662 | 0.2096 | 0.7904 | 0.0000 | 0.7904 | 0.6342 | `W+C` |
| `output_noise_opacity` | `XOR` | 0.8 | 0.3473 | 0.3473 | 0.3054 | 0.6946 | 0.0185 | 1.7391 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.6287 | `W+C` |
| `output_noise_opacity` | `XOR` | 1.0 | 0.3611 | 0.3611 | 0.2778 | 0.7222 | 0.0000 | 0.8266 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.6270 | `W+C` |
| `output_noise_opacity` | `XNOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.1363 | 0.3928 | 0.4529 | 0.1543 | 0.4529 | 0.6914 | `W+C` |
| `output_noise_opacity` | `XNOR` | 0.2 | 0.3221 | 0.3221 | 0.3557 | 0.6443 | 0.1118 | 6.2079 | 0.3057 | 0.5252 | 0.1691 | 0.5252 | 0.6618 | `W+C` |
| `output_noise_opacity` | `XNOR` | 0.4 | 0.3278 | 0.3278 | 0.3443 | 0.6557 | 0.0823 | 4.4137 | 0.2493 | 0.5730 | 0.1778 | 0.5730 | 0.6445 | `W+C` |
| `output_noise_opacity` | `XNOR` | 0.6 | 0.3359 | 0.3359 | 0.3282 | 0.6718 | 0.0447 | 3.0237 | 0.2096 | 0.7904 | 0.0000 | 0.7904 | 0.6342 | `W+C` |
| `output_noise_opacity` | `XNOR` | 0.8 | 0.3473 | 0.3473 | 0.3054 | 0.6946 | 0.0185 | 1.7474 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.6287 | `W+C` |
| `output_noise_opacity` | `XNOR` | 1.0 | 0.3611 | 0.3611 | 0.2778 | 0.7222 | 0.0000 | 0.8266 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.6270 | `W+C` |
| `output_noise_opacity` | `MAJORITY` | 0.0 | 0.3044 | 0.3044 | 0.3912 | 0.6088 | 0.1230 | 20.3878 | 0.7402 | 0.2598 | 0.0000 | 0.2598 | 0.7998 | `W+S+C` |
| `output_noise_opacity` | `MAJORITY` | 0.2 | 0.3102 | 0.3102 | 0.3796 | 0.6204 | 0.0872 | 15.5923 | 0.0000 | 0.7487 | 0.0000 | 1.0000 | 0.7487 | `W+C` |
| `output_noise_opacity` | `MAJORITY` | 0.4 | 0.3176 | 0.3176 | 0.3648 | 0.6352 | 0.0589 | 10.9409 | 0.0000 | 0.7085 | 0.0000 | 1.0000 | 0.7085 | `W+C` |
| `output_noise_opacity` | `MAJORITY` | 0.6 | 0.3277 | 0.3277 | 0.3446 | 0.6554 | 0.0358 | 7.1401 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.6760 | `W+C` |
| `output_noise_opacity` | `MAJORITY` | 0.8 | 0.3414 | 0.3414 | 0.3172 | 0.6828 | 0.0165 | 3.2843 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.6493 | `W+C` |
| `output_noise_opacity` | `MAJORITY` | 1.0 | 0.3611 | 0.3611 | 0.2778 | 0.7222 | 0.0000 | 0.8266 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.6270 | `W+C` |
| `asymmetric_transparency` | `AND` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.7328 | 0.7136 | 0.2864 | 0.0000 | 0.2864 | 0.7890 | `W+S+C` |
| `asymmetric_transparency` | `AND` | 0.2 | 0.3474 | 0.3378 | 0.3147 | 0.6853 | 0.1130 | 4.9239 | 0.0658 | 0.9147 | 0.0195 | 0.9147 | 0.7337 | `W+C` |
| `asymmetric_transparency` | `AND` | 0.4 | 0.3553 | 0.3349 | 0.3098 | 0.6902 | 0.1119 | 4.2299 | 0.0680 | 0.9084 | 0.0235 | 0.9084 | 0.6831 | `W+C` |
| `asymmetric_transparency` | `AND` | 0.6 | 0.3639 | 0.3317 | 0.3044 | 0.6956 | 0.1094 | 3.6458 | 0.0715 | 0.9285 | 0.0000 | 0.9285 | 0.6370 | `W+C` |
| `asymmetric_transparency` | `AND` | 0.8 | 0.3732 | 0.3283 | 0.2985 | 0.7015 | 0.1027 | 3.0364 | 0.0755 | 0.9245 | 0.0000 | 0.9245 | 0.5951 | `W+C` |
| `asymmetric_transparency` | `AND` | 1.0 | 0.3831 | 0.3247 | 0.2922 | 0.7078 | 0.1739 | 2.5257 | 0.5937 | 0.4063 | 0.0000 | 0.4063 | 0.5571 | `W+S+C` |
| `asymmetric_transparency` | `OR` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.6505 | 0.7136 | 0.2864 | 0.0000 | 0.2864 | 0.7890 | `W+S+C` |
| `asymmetric_transparency` | `OR` | 0.2 | 0.3474 | 0.3378 | 0.3147 | 0.6853 | 0.1130 | 4.9239 | 0.0658 | 0.9147 | 0.0195 | 0.9147 | 0.7337 | `W+C` |
| `asymmetric_transparency` | `OR` | 0.4 | 0.3553 | 0.3349 | 0.3098 | 0.6902 | 0.1119 | 4.2299 | 0.0680 | 0.9084 | 0.0235 | 0.9084 | 0.6831 | `W+C` |
| `asymmetric_transparency` | `OR` | 0.6 | 0.3639 | 0.3317 | 0.3044 | 0.6956 | 0.1094 | 3.6458 | 0.0715 | 0.9285 | 0.0000 | 0.9285 | 0.6370 | `W+C` |
| `asymmetric_transparency` | `OR` | 0.8 | 0.3732 | 0.3283 | 0.2985 | 0.7015 | 0.1027 | 3.0364 | 0.0755 | 0.9245 | 0.0000 | 0.9245 | 0.5951 | `W+C` |
| `asymmetric_transparency` | `OR` | 1.0 | 0.3831 | 0.3247 | 0.2922 | 0.7078 | 0.1739 | 2.5257 | 0.5937 | 0.4063 | 0.0000 | 0.4063 | 0.5571 | `W+S+C` |
| `asymmetric_transparency` | `XOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.4529 | 0.6914 | `W+C` |
| `asymmetric_transparency` | `XOR` | 0.2 | 0.3226 | 0.3145 | 0.3629 | 0.6371 | 0.0936 | 6.0088 | 0.3205 | 0.4495 | 0.2300 | 0.4495 | 0.6430 | `W+C` |
| `asymmetric_transparency` | `XOR` | 0.4 | 0.3284 | 0.3118 | 0.3598 | 0.6402 | 0.1021 | 4.5567 | 0.2662 | 0.4828 | 0.2510 | 0.4828 | 0.6032 | `W+C` |
| `asymmetric_transparency` | `XOR` | 0.6 | 0.3346 | 0.3091 | 0.3563 | 0.6437 | 0.0847 | 4.0569 | 0.2241 | 0.5082 | 0.2677 | 0.5082 | 0.5689 | `W+C` |
| `asymmetric_transparency` | `XOR` | 0.8 | 0.3408 | 0.3065 | 0.3527 | 0.6473 | 0.0716 | 3.3249 | 0.1909 | 0.5279 | 0.2813 | 0.5279 | 0.5382 | `W+C` |
| `asymmetric_transparency` | `XOR` | 1.0 | 0.3471 | 0.3041 | 0.3488 | 0.6512 | 0.0644 | 2.8207 | 0.0000 | 0.7073 | 0.2927 | 0.7073 | 0.5099 | `W+C` |
| `asymmetric_transparency` | `XNOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.1363 | 0.3928 | 0.4529 | 0.1543 | 0.4529 | 0.6914 | `W+C` |
| `asymmetric_transparency` | `XNOR` | 0.2 | 0.3226 | 0.3145 | 0.3629 | 0.6371 | 0.0936 | 6.0088 | 0.3205 | 0.4495 | 0.2300 | 0.4495 | 0.6430 | `W+C` |
| `asymmetric_transparency` | `XNOR` | 0.4 | 0.3284 | 0.3118 | 0.3598 | 0.6402 | 0.1021 | 4.5567 | 0.2662 | 0.4828 | 0.2510 | 0.4828 | 0.6032 | `W+C` |
| `asymmetric_transparency` | `XNOR` | 0.6 | 0.3346 | 0.3091 | 0.3563 | 0.6437 | 0.0847 | 4.0569 | 0.2241 | 0.5082 | 0.2677 | 0.5082 | 0.5689 | `W+C` |
| `asymmetric_transparency` | `XNOR` | 0.8 | 0.3408 | 0.3065 | 0.3527 | 0.6473 | 0.0716 | 3.3249 | 0.1909 | 0.5279 | 0.2813 | 0.5279 | 0.5382 | `W+C` |
| `asymmetric_transparency` | `XNOR` | 1.0 | 0.3471 | 0.3041 | 0.3488 | 0.6512 | 0.0644 | 2.8207 | 0.0000 | 0.7073 | 0.2927 | 0.7073 | 0.5099 | `W+C` |
| `asymmetric_transparency` | `MAJORITY` | 0.0 | 0.3044 | 0.3044 | 0.3912 | 0.6088 | 0.1230 | 20.3878 | 0.7402 | 0.2598 | 0.0000 | 0.2598 | 0.7998 | `W+S+C` |
| `asymmetric_transparency` | `MAJORITY` | 0.2 | 0.3084 | 0.2987 | 0.3929 | 0.6071 | 0.1125 | 18.0814 | 0.0000 | 0.9384 | 0.0616 | 0.9384 | 0.7441 | `W+C` |
| `asymmetric_transparency` | `MAJORITY` | 0.4 | 0.3124 | 0.2929 | 0.3947 | 0.6053 | 0.1027 | 15.2882 | 0.0000 | 0.9347 | 0.0653 | 0.9347 | 0.6929 | `W+C` |
| `asymmetric_transparency` | `MAJORITY` | 0.6 | 0.3169 | 0.2867 | 0.3964 | 0.6036 | 0.0933 | 12.5182 | 0.0000 | 0.9295 | 0.0705 | 0.9295 | 0.6462 | `W+C` |
| `asymmetric_transparency` | `MAJORITY` | 0.8 | 0.3218 | 0.2803 | 0.3979 | 0.6021 | 0.0846 | 9.0498 | 0.0000 | 0.9232 | 0.0768 | 0.9232 | 0.6039 | `W+C` |
| `asymmetric_transparency` | `MAJORITY` | 1.0 | 0.3272 | 0.2737 | 0.3991 | 0.6009 | 0.1529 | 6.1215 | 0.4816 | 0.4343 | 0.0841 | 0.4343 | 0.5657 | `W+S+C` |
| `mutual_black_box_with_human_compensation` | `AND` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.7328 | 0.7136 | 0.2864 | 0.0000 | 0.2864 | 0.7890 | `W+S+C` |
| `mutual_black_box_with_human_compensation` | `AND` | 0.2 | 0.3626 | 0.3626 | 0.2748 | 0.7252 | 0.1100 | 4.0283 | 0.0845 | 0.9155 | 0.0000 | 0.9155 | 0.6736 | `W+C` |
| `mutual_black_box_with_human_compensation` | `AND` | 0.4 | 0.3837 | 0.3837 | 0.2327 | 0.7673 | 0.0636 | 2.9033 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5972 | `W+C` |
| `mutual_black_box_with_human_compensation` | `AND` | 0.6 | 0.4011 | 0.4011 | 0.1979 | 0.8021 | 0.0252 | 2.2548 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5487 | `W+C` |
| `mutual_black_box_with_human_compensation` | `AND` | 0.8 | 0.4134 | 0.4134 | 0.1732 | 0.8268 | 0.0059 | 1.9794 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5170 | `W+C` |
| `mutual_black_box_with_human_compensation` | `AND` | 1.0 | 0.4208 | 0.4208 | 0.1583 | 0.8417 | 0.0000 | 3.1283 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5000 | `W+C` |
| `mutual_black_box_with_human_compensation` | `OR` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.6505 | 0.7136 | 0.2864 | 0.0000 | 0.2864 | 0.7890 | `W+S+C` |
| `mutual_black_box_with_human_compensation` | `OR` | 0.2 | 0.3626 | 0.3626 | 0.2748 | 0.7252 | 0.1100 | 4.0283 | 0.0845 | 0.9155 | 0.0000 | 0.9155 | 0.6736 | `W+C` |
| `mutual_black_box_with_human_compensation` | `OR` | 0.4 | 0.3837 | 0.3837 | 0.2327 | 0.7673 | 0.0636 | 2.9033 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5972 | `W+C` |
| `mutual_black_box_with_human_compensation` | `OR` | 0.6 | 0.4011 | 0.4011 | 0.1979 | 0.8021 | 0.0252 | 2.2548 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5487 | `W+C` |
| `mutual_black_box_with_human_compensation` | `OR` | 0.8 | 0.4134 | 0.4134 | 0.1732 | 0.8268 | 0.0059 | 1.9794 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5170 | `W+C` |
| `mutual_black_box_with_human_compensation` | `OR` | 1.0 | 0.4208 | 0.4208 | 0.1583 | 0.8417 | 0.0000 | 3.1277 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5000 | `W+C` |
| `mutual_black_box_with_human_compensation` | `XOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.4529 | 0.6914 | `W+C` |
| `mutual_black_box_with_human_compensation` | `XOR` | 0.2 | 0.3331 | 0.3331 | 0.3338 | 0.6662 | 0.0763 | 4.6695 | 0.2615 | 0.7385 | 0.0000 | 0.7385 | 0.5867 | `W+C` |
| `mutual_black_box_with_human_compensation` | `XOR` | 0.4 | 0.3483 | 0.3483 | 0.3035 | 0.6965 | 0.0318 | 3.3572 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5335 | `W+C` |
| `mutual_black_box_with_human_compensation` | `XOR` | 0.6 | 0.3609 | 0.3609 | 0.2782 | 0.7218 | 0.0121 | 2.9152 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5089 | `W+C` |
| `mutual_black_box_with_human_compensation` | `XOR` | 0.8 | 0.3701 | 0.3701 | 0.2597 | 0.7403 | 0.0029 | 2.9258 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5009 | `W+C` |
| `mutual_black_box_with_human_compensation` | `XOR` | 1.0 | 0.3759 | 0.3759 | 0.2483 | 0.7517 | 0.0000 | 3.3400 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5000 | `W+C` |
| `mutual_black_box_with_human_compensation` | `XNOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.1363 | 0.3928 | 0.4529 | 0.1543 | 0.4529 | 0.6914 | `W+C` |
| `mutual_black_box_with_human_compensation` | `XNOR` | 0.2 | 0.3331 | 0.3331 | 0.3338 | 0.6662 | 0.0763 | 4.6695 | 0.2615 | 0.7385 | 0.0000 | 0.7385 | 0.5867 | `W+C` |
| `mutual_black_box_with_human_compensation` | `XNOR` | 0.4 | 0.3483 | 0.3483 | 0.3035 | 0.6965 | 0.0318 | 3.3572 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5335 | `W+C` |
| `mutual_black_box_with_human_compensation` | `XNOR` | 0.6 | 0.3609 | 0.3609 | 0.2782 | 0.7218 | 0.0121 | 2.9152 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5089 | `W+C` |
| `mutual_black_box_with_human_compensation` | `XNOR` | 0.8 | 0.3701 | 0.3701 | 0.2597 | 0.7403 | 0.0029 | 2.9258 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5009 | `W+C` |
| `mutual_black_box_with_human_compensation` | `XNOR` | 1.0 | 0.3759 | 0.3759 | 0.2483 | 0.7517 | 0.0000 | 3.3400 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5000 | `W+C` |
| `mutual_black_box_with_human_compensation` | `MAJORITY` | 0.0 | 0.3044 | 0.3044 | 0.3912 | 0.6088 | 0.1230 | 20.3878 | 0.7402 | 0.2598 | 0.0000 | 0.2598 | 0.7998 | `W+S+C` |
| `mutual_black_box_with_human_compensation` | `MAJORITY` | 0.2 | 0.3161 | 0.3161 | 0.3679 | 0.6321 | 0.1049 | 15.9386 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.6811 | `W+C` |
| `mutual_black_box_with_human_compensation` | `MAJORITY` | 0.4 | 0.3292 | 0.3292 | 0.3415 | 0.6585 | 0.0640 | 12.2936 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.6008 | `W+C` |
| `mutual_black_box_with_human_compensation` | `MAJORITY` | 0.6 | 0.3428 | 0.3428 | 0.3145 | 0.6855 | 0.0253 | 8.4442 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5497 | `W+C` |
| `mutual_black_box_with_human_compensation` | `MAJORITY` | 0.8 | 0.3547 | 0.3547 | 0.2906 | 0.7094 | 0.0059 | 6.6286 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5171 | `W+C` |
| `mutual_black_box_with_human_compensation` | `MAJORITY` | 1.0 | 0.3638 | 0.3638 | 0.2724 | 0.7276 | 0.0000 | 6.3231 | 0.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5000 | `W+C` |

`AND` and `OR` give identical causal shares, phi_s and complex supports at every o in every regime; `XOR` and `XNOR` likewise. Their E_pi[Phi] differs slightly at o = 0 (`AND` 5.7328 vs `OR` 5.6505; `XOR` 8.2036 vs `XNOR` 8.1363).

## 1. `output_noise_opacity`: a noisy AI hands the main complex to the humans

- Mean `FULL` support drops from 0.5906 at o = 0 to 0.1642 at o = 0.2, and mean `HUMAN_ONLY` rises from 0.3477 to 0.6901. By o = 1, `HUMAN_ONLY` is 1.0000 and {W, C} is present in every state.
- Mean alpha_S falls steadily: 0.3521, 0.3457, 0.3369, 0.3235, 0.3038, 0.2778. Each human's share rises from 0.3239 to 0.3611.
- At o = 1, S is pure noise (eps_S = 0.50), so S no longer depends on W, S or C, all 5 gates give the same TPM, and E_pi[phi_s] = 0.
- `MAJORITY` shows `PURE_AI` (S as main complex) at o = 0.2 (0.2513) and o = 0.4 (0.2915); the mean `PURE_AI` is 0.0503 and 0.0583 at those points and 0 elsewhere.
- Mean E_pi[Phi] falls from 9.6222 to 0.8266. P(W = C) falls from 0.7521 to 0.6270.

## 2. `asymmetric_transparency`: the human who still sees S gains share; the full triad returns at full opacity

- Shares split between the humans: mean alpha_W rises from 0.3239 to 0.3575, while mean alpha_C falls from 0.3239 to 0.3063. Mean alpha_S falls only slightly, from 0.3521 to 0.3362. Blurring C's view of S costs C share and gives it to W.
- Mean `HUMAN_ONLY` rises from 0.3477 to about 0.73-0.77 between o = 0.2 and o = 0.8, then drops to 0.5323 at o = 1, while mean `FULL` rises from 0.1065 at o = 0.8 to 0.3338 at o = 1.
- At o = 1, C's input from S is the constant 0.5, so C no longer depends on S. The dominant complex set is `W+S+C` for `AND` and `OR` (`FULL` 0.5937) and for `MAJORITY` (`FULL` 0.4816), but `W+C` for `XOR` and `XNOR` (`FULL` 0).
- Mean {W, S} present grows from 0.0309 to 0.1339, all of it from `XOR`, `XNOR` and `MAJORITY`. Mean E_pi[phi_s] stays between 0.0866 and 0.1259, ending at 0.1259, higher than at o = 0 (0.1074).
- `MAJORITY` is the only gate where alpha_S rises with o (0.3912 to 0.3991), and its {S} singleton present mass rises from 0.2002 to 0.4343.

## 3. `mutual_black_box_with_human_compensation`: humans compensating for an opaque S make the human dyad the main complex

- Mean alpha_S falls the most of the three regimes: 0.3521, 0.3170, 0.2828, 0.2533, 0.2313, 0.2171. Mean alpha_H rises from 0.6479 to 0.7829, split equally (0.3914 each at o = 1).
- {W, C} is the main complex in every state of every gate from o = 0.4 on (`HUMAN_ONLY` = 1.0000, {W, C} present = 1.0000).
- At o = 1 the humans ignore S entirely and copy each other, E_pi[phi_s] = 0, and P(W = C) = 0.5000. S still reads W and C, so it keeps a causal share: 0.1583 (`AND`, `OR`), 0.2483 (`XOR`, `XNOR`), 0.2724 (`MAJORITY`).
- Mean strict `TRUE_MACRO` is 0 at o = 1.

## 4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs or infinities. Largest stationary residual $1.85 \times 10^{-15}$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm` on all 90 systems: 0 differ. The minimal `cm` is not full in all 90 systems. No known Bug #28 / Wave 107 case appeared, and no new bug; no new reproducer.
