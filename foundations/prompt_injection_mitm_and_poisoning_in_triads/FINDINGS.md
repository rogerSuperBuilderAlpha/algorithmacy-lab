# Findings: Adversarial Prompt Injection and AI Hijacking in Triads (Wave 203)

All 90 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $1.83 \times 10^{-15}$, below $10^{-12}$, and every system had a unique stationary distribution. Computation took 109.5 s with 4 worker processes.

At $h = 0$ the three attack vectors are identical for every gate (TPMs checked). All means below are over the 5 gates unless a gate is named.

**Short answers**
- **Trigger-word injection** changes little on average and keeps the full triad. Mean $\alpha_S$ falls only from 0.3521 to 0.3382, and mean `FULL` support stays between 0.5457 and 0.6540. The insider $W$ gains share: mean $\alpha_W$ rises from 0.3239 to 0.3518, while mean $\alpha_C$ falls from 0.3239 to 0.3101. The `OR` gate is unaffected at every $h$, because `OR`(W, C) is already 1 whenever W = 1.
- **`XOR` poisoning** moves every gate toward the `XOR` baseline, and at $h = 1$ all 5 gates are exactly the `XOR` baseline system. Mean $\alpha_S$ dips to 0.3422 at $h = 0.4$ and ends at 0.3655, above the baseline. Mean `FULL` falls from 0.5906 to 0.3928 and mean `HUMAN_ONLY` rises from 0.3477 to 0.4529. `XNOR` passes through an uninformative midpoint: `HUMAN_ONLY` is 1.0000 at $h = 0.4$ and 0.6.
- **Man-in-the-middle diversion** does the most damage to coordination. Mean $P(W = C)$ falls steadily from 0.7521 to 0.4040, so the humans agree less often than chance. Mean `FULL` collapses from 0.5906 to between 0.0574 and 0.1337 for $h > 0$, and mean `HUMAN_ONLY` is between 0.7239 and 0.8032. $W$, who still receives $S$, gains share relative to $C$ at intermediate $h$ (0.3509 vs 0.3073 at $h = 0.6$).

## Means over the 5 gates

| regime | h | `alpha_W` | `alpha_C` | `alpha_S` | `alpha_H` | E_pi_phi_s | E_pi_Phi | `TRUE_MACRO` strict | `FULL` | `PURE_AI` | `HUMAN_ONLY` | `MIXED` | `EMPTY` | P(W=C) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `trigger_word_prompt_injection` | 0.0 | 0.3239 | 0.3239 | 0.3521 | 0.6479 | 0.1074 | 9.6222 | 0.2917 | 0.5906 | 0.0000 | 0.3477 | 0.0617 | 0.0000 | 0.7521 |
| `trigger_word_prompt_injection` | 0.2 | 0.3287 | 0.3207 | 0.3506 | 0.6494 | 0.1078 | 9.4343 | 0.6681 | 0.5828 | 0.0084 | 0.3370 | 0.0718 | 0.0000 | 0.7503 |
| `trigger_word_prompt_injection` | 0.4 | 0.3341 | 0.3174 | 0.3485 | 0.6515 | 0.1075 | 9.3126 | 0.6790 | 0.5733 | 0.0072 | 0.3581 | 0.0613 | 0.0000 | 0.7492 |
| `trigger_word_prompt_injection` | 0.6 | 0.3400 | 0.3152 | 0.3448 | 0.6552 | 0.1065 | 7.2073 | 0.6942 | 0.5613 | 0.0064 | 0.3755 | 0.0568 | 0.0000 | 0.7496 |
| `trigger_word_prompt_injection` | 0.8 | 0.3461 | 0.3129 | 0.3410 | 0.6590 | 0.1094 | 6.0314 | 0.7233 | 0.5457 | 0.0000 | 0.4063 | 0.0479 | 0.0000 | 0.7534 |
| `trigger_word_prompt_injection` | 1.0 | 0.3518 | 0.3101 | 0.3382 | 0.6618 | 0.1167 | 5.2931 | 0.6824 | 0.6540 | 0.0000 | 0.3166 | 0.0293 | 0.0000 | 0.7659 |
| `xor_chaos_poisoning` | 0.0 | 0.3239 | 0.3239 | 0.3521 | 0.6479 | 0.1074 | 9.6222 | 0.2917 | 0.5906 | 0.0000 | 0.3477 | 0.0617 | 0.0000 | 0.7521 |
| `xor_chaos_poisoning` | 0.2 | 0.3257 | 0.3257 | 0.3487 | 0.6513 | 0.0998 | 7.6471 | 0.4481 | 0.3800 | 0.0253 | 0.5168 | 0.0779 | 0.0000 | 0.7165 |
| `xor_chaos_poisoning` | 0.4 | 0.3289 | 0.3289 | 0.3422 | 0.6578 | 0.0790 | 6.5904 | 0.4073 | 0.3346 | 0.0000 | 0.6345 | 0.0309 | 0.0000 | 0.6994 |
| `xor_chaos_poisoning` | 0.6 | 0.3272 | 0.3272 | 0.3455 | 0.6545 | 0.0749 | 6.7044 | 0.4101 | 0.3207 | 0.0000 | 0.5960 | 0.0833 | 0.0000 | 0.6903 |
| `xor_chaos_poisoning` | 0.8 | 0.3212 | 0.3212 | 0.3576 | 0.6424 | 0.0870 | 7.4540 | 0.4238 | 0.3676 | 0.0000 | 0.4765 | 0.1559 | 0.0000 | 0.6869 |
| `xor_chaos_poisoning` | 1.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3883 | 0.3928 | 0.0000 | 0.4529 | 0.1543 | 0.0000 | 0.6914 |
| `mitm_polarizing_diversion` | 0.0 | 0.3239 | 0.3239 | 0.3521 | 0.6479 | 0.1074 | 9.6222 | 0.2917 | 0.5906 | 0.0000 | 0.3477 | 0.0617 | 0.0000 | 0.7521 |
| `mitm_polarizing_diversion` | 0.2 | 0.3360 | 0.3173 | 0.3468 | 0.6532 | 0.1061 | 6.5723 | 0.8329 | 0.1337 | 0.0000 | 0.7434 | 0.1229 | 0.0000 | 0.6531 |
| `mitm_polarizing_diversion` | 0.4 | 0.3500 | 0.3100 | 0.3401 | 0.6599 | 0.0866 | 4.3545 | 0.9181 | 0.1065 | 0.0000 | 0.7656 | 0.1279 | 0.0000 | 0.5741 |
| `mitm_polarizing_diversion` | 0.6 | 0.3509 | 0.3073 | 0.3418 | 0.6582 | 0.0651 | 3.3666 | 0.8721 | 0.0574 | 0.0000 | 0.8032 | 0.1394 | 0.0000 | 0.5086 |
| `mitm_polarizing_diversion` | 0.8 | 0.3368 | 0.3108 | 0.3525 | 0.6475 | 0.0438 | 2.9885 | 0.9360 | 0.0640 | 0.0000 | 0.7896 | 0.1464 | 0.0000 | 0.4527 |
| `mitm_polarizing_diversion` | 1.0 | 0.3223 | 0.3154 | 0.3623 | 0.6377 | 0.0270 | 2.6954 | 0.8113 | 0.1329 | 0.0000 | 0.7239 | 0.1432 | 0.0000 | 0.4040 |

## Named complex sets present (mean stationary mass over the 5 gates)

| regime | h | {W,S,C} | {W,C} | {W,S} | {S,C} | {W} | {S} | {C} |
|---|---|---|---|---|---|---|---|---|
| `trigger_word_prompt_injection` | 0.0 | 0.5906 | 0.3477 | 0.0309 | 0.0309 | 0.0000 | 0.0400 | 0.0000 |
| `trigger_word_prompt_injection` | 0.2 | 0.5828 | 0.3454 | 0.0510 | 0.0208 | 0.0000 | 0.0406 | 0.0000 |
| `trigger_word_prompt_injection` | 0.4 | 0.5733 | 0.3654 | 0.0294 | 0.0319 | 0.0000 | 0.0410 | 0.0000 |
| `trigger_word_prompt_injection` | 0.6 | 0.5613 | 0.3819 | 0.0568 | 0.0000 | 0.0000 | 0.0361 | 0.0000 |
| `trigger_word_prompt_injection` | 0.8 | 0.5457 | 0.4063 | 0.0479 | 0.0000 | 0.0000 | 0.0372 | 0.0000 |
| `trigger_word_prompt_injection` | 1.0 | 0.6540 | 0.3166 | 0.0293 | 0.0000 | 0.0000 | 0.0173 | 0.0000 |
| `xor_chaos_poisoning` | 0.0 | 0.5906 | 0.3477 | 0.0309 | 0.0309 | 0.0000 | 0.0400 | 0.0000 |
| `xor_chaos_poisoning` | 0.2 | 0.3800 | 0.5421 | 0.0390 | 0.0390 | 0.0000 | 0.0476 | 0.0000 |
| `xor_chaos_poisoning` | 0.4 | 0.3346 | 0.6345 | 0.0154 | 0.0154 | 0.0000 | 0.0523 | 0.0000 |
| `xor_chaos_poisoning` | 0.6 | 0.3207 | 0.5960 | 0.0417 | 0.0417 | 0.0000 | 0.0286 | 0.0000 |
| `xor_chaos_poisoning` | 0.8 | 0.3676 | 0.4765 | 0.0779 | 0.0779 | 0.0000 | 0.0298 | 0.0000 |
| `xor_chaos_poisoning` | 1.0 | 0.3928 | 0.4529 | 0.0772 | 0.0772 | 0.0000 | 0.0000 | 0.0000 |
| `mitm_polarizing_diversion` | 0.0 | 0.5906 | 0.3477 | 0.0309 | 0.0309 | 0.0000 | 0.0400 | 0.0000 |
| `mitm_polarizing_diversion` | 0.2 | 0.1337 | 0.7434 | 0.1135 | 0.0094 | 0.0000 | 0.0614 | 0.0000 |
| `mitm_polarizing_diversion` | 0.4 | 0.1065 | 0.7656 | 0.1279 | 0.0000 | 0.0000 | 0.0792 | 0.0000 |
| `mitm_polarizing_diversion` | 0.6 | 0.0574 | 0.8032 | 0.1394 | 0.0000 | 0.0000 | 0.0937 | 0.0000 |
| `mitm_polarizing_diversion` | 0.8 | 0.0640 | 0.7896 | 0.1273 | 0.0191 | 0.0000 | 0.1053 | 0.0000 |
| `mitm_polarizing_diversion` | 1.0 | 0.1329 | 0.7239 | 0.0654 | 0.0778 | 0.0000 | 0.1145 | 0.0000 |

No state in any system is `EMPTY`, and neither human singleton {W} or {C} appears as a complex in any state.

## Per-gate values

| regime | gate | h | `alpha_W` | `alpha_C` | `alpha_S` | `alpha_H` | E_pi_phi_s | E_pi_Phi | `FULL` | `HUMAN_ONLY` | `MIXED` | `PURE_AI` | {W,C} present | {S} present | P(W=C) | dominant complex set |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `trigger_word_prompt_injection` | `AND` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.7328 | 0.7136 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.7890 | `W+S+C` |
| `trigger_word_prompt_injection` | `AND` | 0.2 | 0.3477 | 0.3256 | 0.3268 | 0.6732 | 0.1218 | 5.9839 | 0.6867 | 0.2936 | 0.0197 | 0.0000 | 0.2936 | 0.0000 | 0.7781 | `W+S+C` |
| `trigger_word_prompt_injection` | `AND` | 0.4 | 0.3574 | 0.3092 | 0.3335 | 0.6665 | 0.1235 | 6.3473 | 0.6596 | 0.3162 | 0.0242 | 0.0000 | 0.3162 | 0.0000 | 0.7671 | `W+S+C` |
| `trigger_word_prompt_injection` | `AND` | 0.6 | 0.3689 | 0.2921 | 0.3389 | 0.6611 | 0.1247 | 5.7927 | 0.6328 | 0.1821 | 0.1851 | 0.0000 | 0.1821 | 0.0000 | 0.7563 | `W+S+C` |
| `trigger_word_prompt_injection` | `AND` | 0.8 | 0.3812 | 0.2743 | 0.3445 | 0.6555 | 0.1253 | 5.0213 | 0.6066 | 0.2143 | 0.1791 | 0.0000 | 0.2143 | 0.0000 | 0.7457 | `W+S+C` |
| `trigger_word_prompt_injection` | `AND` | 1.0 | 0.3936 | 0.2561 | 0.3503 | 0.6497 | 0.1210 | 4.0191 | 0.5817 | 0.3396 | 0.0787 | 0.0000 | 0.3396 | 0.0000 | 0.7356 | `W+S+C` |
| `trigger_word_prompt_injection` | `OR` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.6505 | 0.7136 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.7890 | `W+S+C` |
| `trigger_word_prompt_injection` | `OR` | 0.2 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.6505 | 0.7136 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.7890 | `W+S+C` |
| `trigger_word_prompt_injection` | `OR` | 0.4 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.6505 | 0.7136 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.7890 | `W+S+C` |
| `trigger_word_prompt_injection` | `OR` | 0.6 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.6505 | 0.7136 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.7890 | `W+S+C` |
| `trigger_word_prompt_injection` | `OR` | 0.8 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.6505 | 0.7136 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.7890 | `W+S+C` |
| `trigger_word_prompt_injection` | `OR` | 1.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.6505 | 0.7136 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.7890 | `W+S+C` |
| `trigger_word_prompt_injection` | `XOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `trigger_word_prompt_injection` | `XOR` | 0.2 | 0.3202 | 0.3202 | 0.3595 | 0.6405 | 0.0790 | 7.7632 | 0.3557 | 0.4754 | 0.1690 | 0.0000 | 0.4754 | 0.0000 | 0.6892 | `W+C` |
| `trigger_word_prompt_injection` | `XOR` | 0.4 | 0.3240 | 0.3240 | 0.3521 | 0.6479 | 0.0687 | 7.0205 | 0.3094 | 0.5647 | 0.1260 | 0.0000 | 0.5647 | 0.0000 | 0.6900 | `W+C` |
| `trigger_word_prompt_injection` | `XOR` | 0.6 | 0.3297 | 0.3297 | 0.3405 | 0.6595 | 0.0556 | 5.8663 | 0.2503 | 0.7497 | 0.0000 | 0.0000 | 0.7497 | 0.0000 | 0.6977 | `W+C` |
| `trigger_word_prompt_injection` | `XOR` | 0.8 | 0.3359 | 0.3359 | 0.3281 | 0.6719 | 0.0636 | 5.2771 | 0.1725 | 0.8275 | 0.0000 | 0.0000 | 0.8275 | 0.0000 | 0.7218 | `W+C` |
| `trigger_word_prompt_injection` | `XOR` | 1.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.6505 | 0.7136 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.7890 | `W+S+C` |
| `trigger_word_prompt_injection` | `XNOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.1363 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `trigger_word_prompt_injection` | `XNOR` | 0.2 | 0.3238 | 0.3162 | 0.3600 | 0.6400 | 0.0944 | 8.1757 | 0.4250 | 0.4377 | 0.1373 | 0.0000 | 0.4377 | 0.0000 | 0.6983 | `W+C` |
| `trigger_word_prompt_injection` | `XNOR` | 0.4 | 0.3303 | 0.3157 | 0.3540 | 0.6460 | 0.1013 | 7.3550 | 0.4561 | 0.4230 | 0.1209 | 0.0000 | 0.4230 | 0.0000 | 0.7052 | `W+S+C` |
| `trigger_word_prompt_injection` | `XNOR` | 0.6 | 0.3360 | 0.3180 | 0.3460 | 0.6540 | 0.1079 | 5.9975 | 0.4861 | 0.4788 | 0.0351 | 0.0000 | 0.4788 | 0.0000 | 0.7118 | `W+S+C` |
| `trigger_word_prompt_injection` | `XNOR` | 0.8 | 0.3422 | 0.3193 | 0.3385 | 0.6615 | 0.1143 | 2.6387 | 0.5150 | 0.4850 | 0.0000 | 0.0000 | 0.4850 | 0.0000 | 0.7183 | `W+S+C` |
| `trigger_word_prompt_injection` | `XNOR` | 1.0 | 0.3482 | 0.3201 | 0.3318 | 0.6682 | 0.0989 | 2.0002 | 0.5429 | 0.4471 | 0.0100 | 0.0000 | 0.4471 | 0.0000 | 0.7247 | `W+S+C` |
| `trigger_word_prompt_injection` | `MAJORITY` | 0.0 | 0.3044 | 0.3044 | 0.3912 | 0.6088 | 0.1230 | 20.3878 | 0.7402 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.2002 | 0.7998 | `W+S+C` |
| `trigger_word_prompt_injection` | `MAJORITY` | 0.2 | 0.3114 | 0.3010 | 0.3876 | 0.6124 | 0.1237 | 19.5984 | 0.7331 | 0.1918 | 0.0331 | 0.0420 | 0.2338 | 0.2031 | 0.7969 | `W+S+C` |
| `trigger_word_prompt_injection` | `MAJORITY` | 0.4 | 0.3183 | 0.2979 | 0.3837 | 0.6163 | 0.1241 | 20.1898 | 0.7279 | 0.2004 | 0.0355 | 0.0362 | 0.2366 | 0.2052 | 0.7948 | `W+S+C` |
| `trigger_word_prompt_injection` | `MAJORITY` | 0.6 | 0.3249 | 0.2957 | 0.3794 | 0.6206 | 0.1242 | 12.7297 | 0.7240 | 0.1807 | 0.0636 | 0.0318 | 0.2125 | 0.1805 | 0.7932 | `W+S+C` |
| `trigger_word_prompt_injection` | `MAJORITY` | 0.8 | 0.3307 | 0.2944 | 0.3748 | 0.6252 | 0.1240 | 11.5692 | 0.7209 | 0.2186 | 0.0605 | 0.0000 | 0.2186 | 0.1862 | 0.7920 | `W+S+C` |
| `trigger_word_prompt_injection` | `MAJORITY` | 1.0 | 0.3363 | 0.2934 | 0.3703 | 0.6297 | 0.1237 | 9.1454 | 0.7184 | 0.2235 | 0.0581 | 0.0000 | 0.2235 | 0.0863 | 0.7910 | `W+S+C` |
| `xor_chaos_poisoning` | `AND` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.7328 | 0.7136 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.7890 | `W+S+C` |
| `xor_chaos_poisoning` | `AND` | 0.2 | 0.3396 | 0.3396 | 0.3207 | 0.6793 | 0.1560 | 5.5804 | 0.6493 | 0.2933 | 0.0574 | 0.0000 | 0.2933 | 0.0000 | 0.7630 | `W+S+C` |
| `xor_chaos_poisoning` | `AND` | 0.4 | 0.3390 | 0.3390 | 0.3221 | 0.6779 | 0.1370 | 5.9844 | 0.5931 | 0.4069 | 0.0000 | 0.0000 | 0.4069 | 0.0000 | 0.7402 | `W+S+C` |
| `xor_chaos_poisoning` | `AND` | 0.6 | 0.3331 | 0.3331 | 0.3338 | 0.6662 | 0.1055 | 7.3349 | 0.4751 | 0.5249 | 0.0000 | 0.0000 | 0.5249 | 0.0000 | 0.7205 | `W+C` |
| `xor_chaos_poisoning` | `AND` | 0.8 | 0.3247 | 0.3247 | 0.3506 | 0.6494 | 0.0954 | 8.2382 | 0.4295 | 0.4379 | 0.1325 | 0.0000 | 0.4379 | 0.0000 | 0.7042 | `W+C` |
| `xor_chaos_poisoning` | `AND` | 1.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `xor_chaos_poisoning` | `OR` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.6505 | 0.7136 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.7890 | `W+S+C` |
| `xor_chaos_poisoning` | `OR` | 0.2 | 0.3359 | 0.3359 | 0.3281 | 0.6719 | 0.0636 | 5.2771 | 0.1725 | 0.8275 | 0.0000 | 0.0000 | 0.8275 | 0.0000 | 0.7218 | `W+C` |
| `xor_chaos_poisoning` | `OR` | 0.4 | 0.3297 | 0.3297 | 0.3405 | 0.6595 | 0.0556 | 5.8663 | 0.2503 | 0.7497 | 0.0000 | 0.0000 | 0.7497 | 0.0000 | 0.6977 | `W+C` |
| `xor_chaos_poisoning` | `OR` | 0.6 | 0.3240 | 0.3240 | 0.3521 | 0.6479 | 0.0687 | 7.0205 | 0.3094 | 0.5647 | 0.1260 | 0.0000 | 0.5647 | 0.0000 | 0.6900 | `W+C` |
| `xor_chaos_poisoning` | `OR` | 0.8 | 0.3202 | 0.3202 | 0.3595 | 0.6405 | 0.0790 | 7.7632 | 0.3557 | 0.4754 | 0.1690 | 0.0000 | 0.4754 | 0.0000 | 0.6892 | `W+C` |
| `xor_chaos_poisoning` | `OR` | 1.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `xor_chaos_poisoning` | `XOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `xor_chaos_poisoning` | `XOR` | 0.2 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `xor_chaos_poisoning` | `XOR` | 0.4 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `xor_chaos_poisoning` | `XOR` | 0.6 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `xor_chaos_poisoning` | `XOR` | 0.8 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `xor_chaos_poisoning` | `XOR` | 1.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `xor_chaos_poisoning` | `XNOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.1363 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `xor_chaos_poisoning` | `XNOR` | 0.2 | 0.3278 | 0.3278 | 0.3443 | 0.6557 | 0.0823 | 4.4137 | 0.2493 | 0.5730 | 0.1778 | 0.0000 | 0.5730 | 0.0000 | 0.6445 | `W+C` |
| `xor_chaos_poisoning` | `XNOR` | 0.4 | 0.3473 | 0.3473 | 0.3054 | 0.6946 | 0.0185 | 1.7474 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.6287 | `W+C` |
| `xor_chaos_poisoning` | `XNOR` | 0.6 | 0.3473 | 0.3473 | 0.3054 | 0.6946 | 0.0185 | 1.7391 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.6287 | `W+C` |
| `xor_chaos_poisoning` | `XNOR` | 0.8 | 0.3278 | 0.3278 | 0.3443 | 0.6557 | 0.0823 | 4.4895 | 0.2493 | 0.5730 | 0.1778 | 0.0000 | 0.5730 | 0.0000 | 0.6445 | `W+C` |
| `xor_chaos_poisoning` | `XNOR` | 1.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `xor_chaos_poisoning` | `MAJORITY` | 0.0 | 0.3044 | 0.3044 | 0.3912 | 0.6088 | 0.1230 | 20.3878 | 0.7402 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.2002 | 0.7998 | `W+S+C` |
| `xor_chaos_poisoning` | `MAJORITY` | 0.2 | 0.3077 | 0.3077 | 0.3846 | 0.6154 | 0.1100 | 14.7609 | 0.4360 | 0.4373 | 0.0000 | 0.1267 | 0.5640 | 0.2381 | 0.7619 | `W+S+C` |
| `xor_chaos_poisoning` | `MAJORITY` | 0.4 | 0.3112 | 0.3112 | 0.3776 | 0.6224 | 0.0970 | 11.1504 | 0.4369 | 0.5631 | 0.0000 | 0.0000 | 0.5631 | 0.2613 | 0.7387 | `W+S+C` |
| `xor_chaos_poisoning` | `MAJORITY` | 0.6 | 0.3145 | 0.3145 | 0.3709 | 0.6291 | 0.0946 | 9.2238 | 0.4260 | 0.4377 | 0.1363 | 0.0000 | 0.4377 | 0.1430 | 0.7208 | `W+S+C` |
| `xor_chaos_poisoning` | `MAJORITY` | 0.8 | 0.3161 | 0.3161 | 0.3679 | 0.6321 | 0.0912 | 8.5755 | 0.4107 | 0.4434 | 0.1459 | 0.0000 | 0.4434 | 0.1488 | 0.7054 | `W+S+C` |
| `xor_chaos_poisoning` | `MAJORITY` | 1.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `mitm_polarizing_diversion` | `AND` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.7328 | 0.7136 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.7890 | `W+S+C` |
| `mitm_polarizing_diversion` | `AND` | 0.2 | 0.3553 | 0.3349 | 0.3098 | 0.6902 | 0.1119 | 4.2299 | 0.0680 | 0.9084 | 0.0235 | 0.0000 | 0.9084 | 0.0000 | 0.6831 | `W+C` |
| `mitm_polarizing_diversion` | `AND` | 0.4 | 0.3732 | 0.3283 | 0.2985 | 0.7015 | 0.1027 | 3.0364 | 0.0755 | 0.9245 | 0.0000 | 0.0000 | 0.9245 | 0.0000 | 0.5951 | `W+C` |
| `mitm_polarizing_diversion` | `AND` | 0.6 | 0.3749 | 0.3249 | 0.3002 | 0.6998 | 0.0747 | 2.4660 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.5223 | `W+C` |
| `mitm_polarizing_diversion` | `AND` | 0.8 | 0.3572 | 0.3270 | 0.3159 | 0.6841 | 0.0391 | 1.5513 | 0.0000 | 0.9523 | 0.0477 | 0.0000 | 0.9523 | 0.0000 | 0.4612 | `W+C` |
| `mitm_polarizing_diversion` | `AND` | 1.0 | 0.3393 | 0.3302 | 0.3305 | 0.6695 | 0.0288 | 1.4309 | 0.1582 | 0.6774 | 0.1644 | 0.0000 | 0.6774 | 0.0000 | 0.4089 | `W+C` |
| `mitm_polarizing_diversion` | `OR` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.6808 | 0.1199 | 5.6505 | 0.7136 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.7890 | `W+S+C` |
| `mitm_polarizing_diversion` | `OR` | 0.2 | 0.3553 | 0.3349 | 0.3098 | 0.6902 | 0.1119 | 4.2299 | 0.0680 | 0.9084 | 0.0235 | 0.0000 | 0.9084 | 0.0000 | 0.6831 | `W+C` |
| `mitm_polarizing_diversion` | `OR` | 0.4 | 0.3732 | 0.3283 | 0.2985 | 0.7015 | 0.1027 | 3.0364 | 0.0755 | 0.9245 | 0.0000 | 0.0000 | 0.9245 | 0.0000 | 0.5951 | `W+C` |
| `mitm_polarizing_diversion` | `OR` | 0.6 | 0.3749 | 0.3249 | 0.3002 | 0.6998 | 0.0747 | 2.4660 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.5223 | `W+C` |
| `mitm_polarizing_diversion` | `OR` | 0.8 | 0.3572 | 0.3270 | 0.3159 | 0.6841 | 0.0391 | 1.5513 | 0.0000 | 0.9523 | 0.0477 | 0.0000 | 0.9523 | 0.0000 | 0.4612 | `W+C` |
| `mitm_polarizing_diversion` | `OR` | 1.0 | 0.3393 | 0.3302 | 0.3305 | 0.6695 | 0.0288 | 1.2463 | 0.1582 | 0.6774 | 0.1644 | 0.0000 | 0.6774 | 0.0000 | 0.4089 | `W+C` |
| `mitm_polarizing_diversion` | `XOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.2036 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `mitm_polarizing_diversion` | `XOR` | 0.2 | 0.3284 | 0.3118 | 0.3598 | 0.6402 | 0.1021 | 4.5567 | 0.2662 | 0.4828 | 0.2510 | 0.0000 | 0.4828 | 0.0000 | 0.6032 | `W+C` |
| `mitm_polarizing_diversion` | `XOR` | 0.4 | 0.3408 | 0.3065 | 0.3527 | 0.6473 | 0.0716 | 3.3249 | 0.1909 | 0.5279 | 0.2813 | 0.0000 | 0.5279 | 0.0000 | 0.5382 | `W+C` |
| `mitm_polarizing_diversion` | `XOR` | 0.6 | 0.3412 | 0.3063 | 0.3526 | 0.6474 | 0.0618 | 3.0972 | 0.1435 | 0.5541 | 0.3024 | 0.0000 | 0.5541 | 0.0000 | 0.4834 | `W+C` |
| `mitm_polarizing_diversion` | `XOR` | 0.8 | 0.3288 | 0.3112 | 0.3600 | 0.6400 | 0.0638 | 3.3968 | 0.1601 | 0.5217 | 0.3182 | 0.0000 | 0.5217 | 0.0000 | 0.4338 | `W+C` |
| `mitm_polarizing_diversion` | `XOR` | 1.0 | 0.3165 | 0.3165 | 0.3670 | 0.6330 | 0.0386 | 4.5520 | 0.1739 | 0.6324 | 0.1937 | 0.0000 | 0.6324 | 0.0000 | 0.3874 | `W+C` |
| `mitm_polarizing_diversion` | `XNOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.6345 | 0.0872 | 8.1363 | 0.3928 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0000 | 0.6914 | `W+C` |
| `mitm_polarizing_diversion` | `XNOR` | 0.2 | 0.3284 | 0.3118 | 0.3598 | 0.6402 | 0.1021 | 4.5567 | 0.2662 | 0.4828 | 0.2510 | 0.0000 | 0.4828 | 0.0000 | 0.6032 | `W+C` |
| `mitm_polarizing_diversion` | `XNOR` | 0.4 | 0.3408 | 0.3065 | 0.3527 | 0.6473 | 0.0716 | 3.3249 | 0.1909 | 0.5279 | 0.2813 | 0.0000 | 0.5279 | 0.0000 | 0.5382 | `W+C` |
| `mitm_polarizing_diversion` | `XNOR` | 0.6 | 0.3412 | 0.3063 | 0.3526 | 0.6474 | 0.0618 | 3.0972 | 0.1435 | 0.5541 | 0.3024 | 0.0000 | 0.5541 | 0.0000 | 0.4834 | `W+C` |
| `mitm_polarizing_diversion` | `XNOR` | 0.8 | 0.3288 | 0.3112 | 0.3600 | 0.6400 | 0.0638 | 3.3968 | 0.1601 | 0.5217 | 0.3182 | 0.0000 | 0.5217 | 0.0000 | 0.4338 | `W+C` |
| `mitm_polarizing_diversion` | `XNOR` | 1.0 | 0.3165 | 0.3165 | 0.3670 | 0.6330 | 0.0386 | 4.4220 | 0.1739 | 0.6324 | 0.1937 | 0.0000 | 0.6324 | 0.0000 | 0.3874 | `W+C` |
| `mitm_polarizing_diversion` | `MAJORITY` | 0.0 | 0.3044 | 0.3044 | 0.3912 | 0.6088 | 0.1230 | 20.3878 | 0.7402 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.2002 | 0.7998 | `W+S+C` |
| `mitm_polarizing_diversion` | `MAJORITY` | 0.2 | 0.3124 | 0.2929 | 0.3947 | 0.6053 | 0.1027 | 15.2882 | 0.0000 | 0.9347 | 0.0653 | 0.0000 | 0.9347 | 0.3071 | 0.6929 | `W+C` |
| `mitm_polarizing_diversion` | `MAJORITY` | 0.4 | 0.3218 | 0.2803 | 0.3979 | 0.6021 | 0.0846 | 9.0498 | 0.0000 | 0.9232 | 0.0768 | 0.0000 | 0.9232 | 0.3961 | 0.6039 | `W+C` |
| `mitm_polarizing_diversion` | `MAJORITY` | 0.6 | 0.3226 | 0.2741 | 0.4033 | 0.5967 | 0.0526 | 5.7064 | 0.0000 | 0.9080 | 0.0920 | 0.0000 | 0.9080 | 0.4686 | 0.5314 | S \| `W+C` |
| `mitm_polarizing_diversion` | `MAJORITY` | 0.8 | 0.3119 | 0.2775 | 0.4106 | 0.5894 | 0.0132 | 5.0462 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.5266 | 0.4734 | S \| `W+C` |
| `mitm_polarizing_diversion` | `MAJORITY` | 1.0 | 0.2997 | 0.2836 | 0.4167 | 0.5833 | 0.0000 | 1.8259 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.5724 | 0.4276 | S \| `W+C` |

## 1. `trigger_word_prompt_injection`: the insider gains share, the full triad mostly survives

- Mean `alpha_W`: 0.3239, 0.3287, 0.3341, 0.3400, 0.3461, 0.3518. Mean `alpha_C`: 0.3239, 0.3207, 0.3174, 0.3152, 0.3129, 0.3101. Mean `alpha_S` falls slightly, to 0.3382.
- `AND` shows the split most clearly: at h = 1, `alpha_W` = 0.3936, `alpha_S` = 0.3503, `alpha_C` = 0.2561.
- `OR` is identical to its baseline at every h.
- `XOR` at h = 1 is identical to the `OR` baseline (a fully triggered `XOR` outputs 1 if W = 1, and C otherwise), and its dominant complex switches from `W+C` to `W+S+C` (FULL 0.7136).
- Mean `FULL` is 0.6540 at h = 1, higher than the baseline 0.5906. Mean P(W = C) ends at 0.7659.

## 2. `xor_chaos_poisoning`: poisoning converges on the `XOR` system

- At h = 1, all 5 gates have the same TPM as the baseline `XOR` system. The `XOR` gate itself is unchanged at every h.
- Mean `alpha_S`: 0.3521, 0.3487, 0.3422, 0.3455, 0.3576, 0.3655. Mean `alpha_H` ends at 0.6345.
- Mean `FULL`: 0.5906, 0.3800, 0.3346, 0.3207, 0.3676, 0.3928. Mean `HUMAN_ONLY`: 0.3477, 0.5168, 0.6345, 0.5960, 0.4765, 0.4529.
- `XNOR` is the gate most disturbed in the middle: `HUMAN_ONLY` is 1.0000 at h = 0.4 and 0.6, with `alpha_S` 0.3054, and it returns to the `XOR` values at h = 1.
- `AND` keeps `W+S+C` dominant up to h = 0.4 and is dominated by `W+C` from h = 0.6. `MAJORITY` keeps `W+S+C` dominant up to h = 0.8.
- Mean P(W = C) falls from 0.7521 to 0.6914.

## 3. `mitm_polarizing_diversion`: opposite signals to the two humans break agreement

- Mean P(W = C) falls at every step: 0.7521, 0.6531, 0.5741, 0.5086, 0.4527, 0.4040.
- Mean `FULL`: 0.5906, 0.1337, 0.1065, 0.0574, 0.0640, 0.1329. Mean `HUMAN_ONLY`: 0.3477, 0.7434, 0.7656, 0.8032, 0.7896, 0.7239.
- Shares: mean `alpha_W` peaks at 0.3509 at h = 0.6 and returns to 0.3223 at h = 1; mean `alpha_C` is lowest at 0.3073 at h = 0.6 and ends at 0.3154. Mean `alpha_S` dips to 0.3401 at h = 0.4 and ends at 0.3623.
- `MAJORITY`: `W+C` is the main complex in every state at h = 0.8 and 1.0, and {S} is present in 0.5724 of the mass at h = 1, with dominant complex set "S | `W+C`".
- Mean E_pi[phi_s] falls from 0.1074 to 0.0270, and mean E_pi[Phi] from 9.6222 to 2.6954.

## 4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs or infinities. Largest stationary residual $1.83 \times 10^{-15}$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm` on all 90 systems: 0 differ. The minimal `cm` is not full in all 90 systems. No known Bug #28 / Wave 107 case appeared, and no new bug; no new reproducer.
