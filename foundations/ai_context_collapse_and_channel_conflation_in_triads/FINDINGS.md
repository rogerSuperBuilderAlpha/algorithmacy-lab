# Findings: AI Context Collapse and Channel Conflation in Triads (Wave 209)

All 90 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $1.70e-15$, below $10^{-12}$, and every system had a unique stationary distribution. Computation took 163.3 s with 2 worker processes.

At $k = 0$ the three regimes are identical for every gate (TPMs checked). All means below are over the 5 gates unless a gate is named.

**Short answers**
- **Broadcast context collapse raises the AI share and human agreement, but the full triad loses ground and at $k = 1$ most states have no complex.** Mean alpha_S: 0.3521, 0.3808, 0.4094, 0.4393, 0.4681, 0.4925. Mean P(W = C): 0.7521, 0.7842, 0.8139, 0.8418, 0.8694, 0.9050. Mean FULL drops from 0.5906 to 0.2147 at $k = 0.2$ and is 0.2500 at $k = 1$. Mean EMPTY is 0.6550 at $k = 1$. At $k = 1$ all 5 gates share one TPM: both humans copy S and S is MAJORITY(W, S, C).
- **Self-censorship destroys integration.** Mean E_pi[phi_s]: 0.1074, 0.0849, 0.0702, 0.0464, 0.0210, 0.0000, and mean E_pi[Phi]: 9.6222, 6.9687, 5.5478, 3.9118, 1.8590, 0.1103. At $k = 1$ the mean EMPTY mass is 0.9810 and every gate is EMPTY in more than 0.90 of the mass. Before that, the main complex is usually {W, C}: mean HUMAN_ONLY is 0.7233 at $k = 0.2$ and 0.7511 at $k = 0.8$. Mean alpha_S rises from 0.3521 to 0.4519, not because S gains integration but because the humans stop responding.
- **Role compartmentalization shifts causal share to W, the human who reads S.** Mean alpha_W: 0.3239, 0.3350, 0.3475, 0.3617, 0.3781, 0.3966. Mean alpha_C: 0.3239, 0.3126, 0.3016, 0.2914, 0.2808, 0.2702. Mean alpha_S: 0.3521, 0.3524, 0.3509, 0.3469, 0.3411, 0.3332. The gates split at $k = 1$: AND, OR and MAJORITY are mostly EMPTY, while XOR and XNOR keep the full triad in every state (FULL = 1.0000). Mean EMPTY at $k = 1$ is 0.5097.

## Means over the 5 gates

| regime | k | alpha_W | alpha_C | alpha_S | alpha_H | E_pi_phi_s | E_pi_Phi | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | P(W=C) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `broadcast_context_collapse` | 0.0 | 0.3239 | 0.3239 | 0.3521 | 0.6479 | 0.1074 | 9.6222 | 0.5906 | 0.0000 | 0.3477 | 0.0617 | 0.0000 | 0.7521 |
| `broadcast_context_collapse` | 0.2 | 0.3096 | 0.3096 | 0.3808 | 0.6192 | 0.1074 | 10.7501 | 0.2147 | 0.0000 | 0.6667 | 0.1186 | 0.0000 | 0.7842 |
| `broadcast_context_collapse` | 0.4 | 0.2953 | 0.2953 | 0.4094 | 0.5906 | 0.1061 | 10.1974 | 0.3067 | 0.0833 | 0.5072 | 0.1028 | 0.0000 | 0.8139 |
| `broadcast_context_collapse` | 0.6 | 0.2804 | 0.2804 | 0.4393 | 0.5607 | 0.1007 | 10.6066 | 0.4392 | 0.0694 | 0.4026 | 0.0888 | 0.0000 | 0.8418 |
| `broadcast_context_collapse` | 0.8 | 0.2659 | 0.2659 | 0.4681 | 0.5319 | 0.0870 | 9.9786 | 0.4953 | 0.1137 | 0.3741 | 0.0169 | 0.0000 | 0.8694 |
| `broadcast_context_collapse` | 1.0 | 0.2537 | 0.2537 | 0.4925 | 0.5075 | 0.0555 | 13.6016 | 0.2500 | 0.0000 | 0.0000 | 0.0950 | 0.6550 | 0.9050 |
| `self_censorship_under_surveillance` | 0.0 | 0.3239 | 0.3239 | 0.3521 | 0.6479 | 0.1074 | 9.6222 | 0.5906 | 0.0000 | 0.3477 | 0.0617 | 0.0000 | 0.7521 |
| `self_censorship_under_surveillance` | 0.2 | 0.3188 | 0.3188 | 0.3624 | 0.6376 | 0.0849 | 6.9687 | 0.1852 | 0.0000 | 0.7233 | 0.0915 | 0.0000 | 0.7105 |
| `self_censorship_under_surveillance` | 0.4 | 0.3139 | 0.3139 | 0.3722 | 0.6278 | 0.0702 | 5.5478 | 0.2188 | 0.0271 | 0.6042 | 0.1498 | 0.0000 | 0.7587 |
| `self_censorship_under_surveillance` | 0.6 | 0.3068 | 0.3068 | 0.3864 | 0.6136 | 0.0464 | 3.9118 | 0.2609 | 0.0274 | 0.5534 | 0.1477 | 0.0106 | 0.8105 |
| `self_censorship_under_surveillance` | 0.8 | 0.2953 | 0.2953 | 0.4094 | 0.5906 | 0.0210 | 1.8590 | 0.1446 | 0.0227 | 0.7511 | 0.0737 | 0.0078 | 0.8580 |
| `self_censorship_under_surveillance` | 1.0 | 0.2740 | 0.2740 | 0.4519 | 0.5481 | 0.0000 | 0.1103 | 0.0000 | 0.0190 | 0.0000 | 0.0000 | 0.9810 | 0.9050 |
| `role_compartmentalized_mediation` | 0.0 | 0.3239 | 0.3239 | 0.3521 | 0.6479 | 0.1074 | 9.6222 | 0.5906 | 0.0000 | 0.3477 | 0.0617 | 0.0000 | 0.7521 |
| `role_compartmentalized_mediation` | 0.2 | 0.3350 | 0.3126 | 0.3524 | 0.6476 | 0.1262 | 8.4507 | 0.2496 | 0.0000 | 0.6157 | 0.1346 | 0.0000 | 0.7522 |
| `role_compartmentalized_mediation` | 0.4 | 0.3475 | 0.3016 | 0.3509 | 0.6491 | 0.1564 | 7.5521 | 0.3856 | 0.0000 | 0.5368 | 0.0776 | 0.0000 | 0.7468 |
| `role_compartmentalized_mediation` | 0.6 | 0.3617 | 0.2914 | 0.3469 | 0.6531 | 0.1737 | 6.3374 | 0.3622 | 0.0209 | 0.4743 | 0.1308 | 0.0118 | 0.7361 |
| `role_compartmentalized_mediation` | 0.8 | 0.3781 | 0.2808 | 0.3411 | 0.6589 | 0.1331 | 4.8022 | 0.3838 | 0.0210 | 0.4877 | 0.0975 | 0.0099 | 0.7191 |
| `role_compartmentalized_mediation` | 1.0 | 0.3966 | 0.2702 | 0.3332 | 0.6668 | 0.0772 | 3.3455 | 0.4192 | 0.0208 | 0.0000 | 0.0503 | 0.5097 | 0.6925 |

## Named complex sets present (mean stationary mass over the 5 gates)

| regime | k | {W,S,C} | {W,C} | {W,S} | {S,C} | {W} | {S} | {C} |
|---|---|---|---|---|---|---|---|---|
| `broadcast_context_collapse` | 0.0 | 0.5906 | 0.3477 | 0.0309 | 0.0309 | 0.0000 | 0.0400 | 0.0000 |
| `broadcast_context_collapse` | 0.2 | 0.2147 | 0.6667 | 0.0593 | 0.0593 | 0.0000 | 0.0972 | 0.0000 |
| `broadcast_context_collapse` | 0.4 | 0.3067 | 0.5905 | 0.0514 | 0.0514 | 0.0000 | 0.0833 | 0.0000 |
| `broadcast_context_collapse` | 0.6 | 0.4392 | 0.4720 | 0.0444 | 0.0444 | 0.0000 | 0.0694 | 0.0000 |
| `broadcast_context_collapse` | 0.8 | 0.4953 | 0.4878 | 0.0084 | 0.0084 | 0.0000 | 0.1137 | 0.0000 |
| `broadcast_context_collapse` | 1.0 | 0.2500 | 0.0000 | 0.0475 | 0.0475 | 0.0000 | 0.0000 | 0.0000 |
| `self_censorship_under_surveillance` | 0.0 | 0.5906 | 0.3477 | 0.0309 | 0.0309 | 0.0000 | 0.0400 | 0.0000 |
| `self_censorship_under_surveillance` | 0.2 | 0.1852 | 0.7233 | 0.0458 | 0.0458 | 0.0000 | 0.0426 | 0.0000 |
| `self_censorship_under_surveillance` | 0.4 | 0.2188 | 0.6314 | 0.0749 | 0.0749 | 0.0000 | 0.0336 | 0.0000 |
| `self_censorship_under_surveillance` | 0.6 | 0.2609 | 0.5808 | 0.0738 | 0.0738 | 0.0000 | 0.0274 | 0.0000 |
| `self_censorship_under_surveillance` | 0.8 | 0.1446 | 0.7738 | 0.0369 | 0.0369 | 0.0000 | 0.0227 | 0.0000 |
| `self_censorship_under_surveillance` | 1.0 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0190 | 0.0000 |
| `role_compartmentalized_mediation` | 0.0 | 0.5906 | 0.3477 | 0.0309 | 0.0309 | 0.0000 | 0.0400 | 0.0000 |
| `role_compartmentalized_mediation` | 0.2 | 0.2496 | 0.6157 | 0.0917 | 0.0429 | 0.0000 | 0.0395 | 0.0000 |
| `role_compartmentalized_mediation` | 0.4 | 0.3856 | 0.5368 | 0.0776 | 0.0000 | 0.0000 | 0.0206 | 0.0000 |
| `role_compartmentalized_mediation` | 0.6 | 0.3622 | 0.4743 | 0.1286 | 0.0022 | 0.0000 | 0.0209 | 0.0000 |
| `role_compartmentalized_mediation` | 0.8 | 0.3838 | 0.4877 | 0.0961 | 0.0013 | 0.0000 | 0.0210 | 0.0000 |
| `role_compartmentalized_mediation` | 1.0 | 0.4192 | 0.0000 | 0.0503 | 0.0000 | 0.0000 | 0.0208 | 0.0000 |

Neither human singleton {W} or {C} appears as a complex in any state of any system.

## Per-gate values

| regime | gate | k | alpha_W | alpha_C | alpha_S | E_pi_phi_s | E_pi_Phi | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | {W,C} present | {W,S} present | {S,C} present | {S} present | P(W=C) | dominant complex set |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `broadcast_context_collapse` | `AND` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.1199 | 5.7328 | 0.7136 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.0000 | 0.7890 | W+S+C |
| `broadcast_context_collapse` | `AND` | 0.2 | 0.3203 | 0.3203 | 0.3593 | 0.0993 | 8.6358 | 0.0865 | 0.0000 | 0.8762 | 0.0374 | 0.0000 | 0.8762 | 0.0187 | 0.0187 | 0.1535 | 0.8091 | W+C |
| `broadcast_context_collapse` | `AND` | 0.4 | 0.3021 | 0.3021 | 0.3958 | 0.0807 | 9.2305 | 0.1264 | 0.1278 | 0.7015 | 0.0443 | 0.0000 | 0.8293 | 0.0222 | 0.0222 | 0.1278 | 0.8279 | W+C |
| `broadcast_context_collapse` | `AND` | 0.6 | 0.2848 | 0.2848 | 0.4304 | 0.0890 | 9.2757 | 0.3151 | 0.1017 | 0.5325 | 0.0506 | 0.0000 | 0.6342 | 0.0253 | 0.0253 | 0.1017 | 0.8477 | W+C |
| `broadcast_context_collapse` | `AND` | 0.8 | 0.2682 | 0.2682 | 0.4637 | 0.0850 | 8.8302 | 0.4292 | 0.1289 | 0.4420 | 0.0000 | 0.0000 | 0.5708 | 0.0000 | 0.0000 | 0.1289 | 0.8711 | W+C |
| `broadcast_context_collapse` | `AND` | 1.0 | 0.2537 | 0.2537 | 0.4925 | 0.0555 | 13.6016 | 0.2500 | 0.0000 | 0.0000 | 0.0950 | 0.6550 | 0.0000 | 0.0475 | 0.0475 | 0.0000 | 0.9050 | none |
| `broadcast_context_collapse` | `OR` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.1199 | 5.6505 | 0.7136 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.0000 | 0.7890 | W+S+C |
| `broadcast_context_collapse` | `OR` | 0.2 | 0.3203 | 0.3203 | 0.3593 | 0.0993 | 8.6358 | 0.0865 | 0.0000 | 0.8762 | 0.0374 | 0.0000 | 0.8762 | 0.0187 | 0.0187 | 0.1535 | 0.8091 | W+C |
| `broadcast_context_collapse` | `OR` | 0.4 | 0.3021 | 0.3021 | 0.3958 | 0.0807 | 9.2305 | 0.1264 | 0.1278 | 0.7015 | 0.0443 | 0.0000 | 0.8293 | 0.0222 | 0.0222 | 0.1278 | 0.8279 | W+C |
| `broadcast_context_collapse` | `OR` | 0.6 | 0.2848 | 0.2848 | 0.4304 | 0.0890 | 9.2757 | 0.3151 | 0.1017 | 0.5325 | 0.0506 | 0.0000 | 0.6342 | 0.0253 | 0.0253 | 0.1017 | 0.8477 | W+C |
| `broadcast_context_collapse` | `OR` | 0.8 | 0.2682 | 0.2682 | 0.4637 | 0.0850 | 8.8302 | 0.4292 | 0.1289 | 0.4420 | 0.0000 | 0.0000 | 0.5708 | 0.0000 | 0.0000 | 0.1289 | 0.8711 | W+C |
| `broadcast_context_collapse` | `OR` | 1.0 | 0.2537 | 0.2537 | 0.4925 | 0.0555 | 13.6016 | 0.2500 | 0.0000 | 0.0000 | 0.0950 | 0.6550 | 0.0000 | 0.0475 | 0.0475 | 0.0000 | 0.9050 | none |
| `broadcast_context_collapse` | `XOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.0872 | 8.2036 | 0.3928 | 0.0000 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0772 | 0.0772 | 0.0000 | 0.6914 | W+C |
| `broadcast_context_collapse` | `XOR` | 0.2 | 0.3058 | 0.3058 | 0.3885 | 0.1172 | 7.0064 | 0.4503 | 0.0000 | 0.2907 | 0.2590 | 0.0000 | 0.2907 | 0.1295 | 0.1295 | 0.0000 | 0.7410 | W+S+C |
| `broadcast_context_collapse` | `XOR` | 0.4 | 0.2929 | 0.2929 | 0.4141 | 0.1364 | 6.0431 | 0.6011 | 0.0000 | 0.1863 | 0.2125 | 0.0000 | 0.1863 | 0.1063 | 0.1063 | 0.0000 | 0.7875 | W+S+C |
| `broadcast_context_collapse` | `XOR` | 0.6 | 0.2783 | 0.2783 | 0.4435 | 0.1264 | 8.3993 | 0.7336 | 0.0000 | 0.0951 | 0.1713 | 0.0000 | 0.0951 | 0.0857 | 0.0857 | 0.0000 | 0.8287 | W+S+C |
| `broadcast_context_collapse` | `XOR` | 0.8 | 0.2646 | 0.2646 | 0.4708 | 0.1050 | 8.9661 | 0.7401 | 0.0927 | 0.1250 | 0.0422 | 0.0000 | 0.2177 | 0.0211 | 0.0211 | 0.0927 | 0.8651 | W+S+C |
| `broadcast_context_collapse` | `XOR` | 1.0 | 0.2537 | 0.2537 | 0.4925 | 0.0555 | 13.6016 | 0.2500 | 0.0000 | 0.0000 | 0.0950 | 0.6550 | 0.0000 | 0.0475 | 0.0475 | 0.0000 | 0.9050 | none |
| `broadcast_context_collapse` | `XNOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.0872 | 8.1363 | 0.3928 | 0.0000 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0772 | 0.0772 | 0.0000 | 0.6914 | W+C |
| `broadcast_context_collapse` | `XNOR` | 0.2 | 0.3058 | 0.3058 | 0.3885 | 0.1172 | 7.0064 | 0.4503 | 0.0000 | 0.2907 | 0.2590 | 0.0000 | 0.2907 | 0.1295 | 0.1295 | 0.0000 | 0.7410 | W+S+C |
| `broadcast_context_collapse` | `XNOR` | 0.4 | 0.2929 | 0.2929 | 0.4141 | 0.1364 | 6.0431 | 0.6011 | 0.0000 | 0.1863 | 0.2125 | 0.0000 | 0.1863 | 0.1063 | 0.1063 | 0.0000 | 0.7875 | W+S+C |
| `broadcast_context_collapse` | `XNOR` | 0.6 | 0.2783 | 0.2783 | 0.4435 | 0.1264 | 8.3993 | 0.7336 | 0.0000 | 0.0951 | 0.1713 | 0.0000 | 0.0951 | 0.0857 | 0.0857 | 0.0000 | 0.8287 | W+S+C |
| `broadcast_context_collapse` | `XNOR` | 0.8 | 0.2646 | 0.2646 | 0.4708 | 0.1050 | 8.9661 | 0.7401 | 0.0927 | 0.1250 | 0.0422 | 0.0000 | 0.2177 | 0.0211 | 0.0211 | 0.0927 | 0.8651 | W+S+C |
| `broadcast_context_collapse` | `XNOR` | 1.0 | 0.2537 | 0.2537 | 0.4925 | 0.0555 | 13.6016 | 0.2500 | 0.0000 | 0.0000 | 0.0950 | 0.6550 | 0.0000 | 0.0475 | 0.0475 | 0.0000 | 0.9050 | none |
| `broadcast_context_collapse` | `MAJORITY` | 0.0 | 0.3044 | 0.3044 | 0.3912 | 0.1230 | 20.3878 | 0.7402 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2002 | 0.7998 | W+S+C |
| `broadcast_context_collapse` | `MAJORITY` | 0.2 | 0.2959 | 0.2959 | 0.4081 | 0.1038 | 22.4659 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.1791 | 0.8209 | W+C |
| `broadcast_context_collapse` | `MAJORITY` | 0.4 | 0.2863 | 0.2863 | 0.4274 | 0.0960 | 20.4400 | 0.0788 | 0.1609 | 0.7603 | 0.0000 | 0.0000 | 0.9212 | 0.0000 | 0.0000 | 0.1609 | 0.8391 | W+C |
| `broadcast_context_collapse` | `MAJORITY` | 0.6 | 0.2756 | 0.2756 | 0.4488 | 0.0727 | 17.6830 | 0.0986 | 0.1439 | 0.7575 | 0.0000 | 0.0000 | 0.9014 | 0.0000 | 0.0000 | 0.1439 | 0.8561 | W+C |
| `broadcast_context_collapse` | `MAJORITY` | 0.8 | 0.2641 | 0.2641 | 0.4718 | 0.0550 | 14.3003 | 0.1381 | 0.1253 | 0.7366 | 0.0000 | 0.0000 | 0.8619 | 0.0000 | 0.0000 | 0.1253 | 0.8747 | W+C |
| `broadcast_context_collapse` | `MAJORITY` | 1.0 | 0.2537 | 0.2537 | 0.4925 | 0.0555 | 13.6016 | 0.2500 | 0.0000 | 0.0000 | 0.0950 | 0.6550 | 0.0000 | 0.0475 | 0.0475 | 0.0000 | 0.9050 | none |
| `self_censorship_under_surveillance` | `AND` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.1199 | 5.7328 | 0.7136 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.0000 | 0.7890 | W+S+C |
| `self_censorship_under_surveillance` | `AND` | 0.2 | 0.3399 | 0.3399 | 0.3202 | 0.0801 | 4.0117 | 0.0091 | 0.0000 | 0.9706 | 0.0203 | 0.0000 | 0.9706 | 0.0102 | 0.0102 | 0.0000 | 0.8150 | W+C |
| `self_censorship_under_surveillance` | `AND` | 0.4 | 0.3404 | 0.3404 | 0.3192 | 0.0488 | 2.9111 | 0.0000 | 0.0000 | 0.9868 | 0.0132 | 0.0000 | 0.9868 | 0.0066 | 0.0066 | 0.0000 | 0.8440 | W+C |
| `self_censorship_under_surveillance` | `AND` | 0.6 | 0.3395 | 0.3395 | 0.3209 | 0.0269 | 1.8715 | 0.0000 | 0.0000 | 0.8613 | 0.1323 | 0.0065 | 0.8613 | 0.0661 | 0.0661 | 0.0000 | 0.8677 | W+C |
| `self_censorship_under_surveillance` | `AND` | 0.8 | 0.3365 | 0.3365 | 0.3271 | 0.0113 | 0.8493 | 0.0000 | 0.0000 | 0.8901 | 0.1059 | 0.0040 | 0.8901 | 0.0529 | 0.0529 | 0.0000 | 0.8876 | W+C |
| `self_censorship_under_surveillance` | `AND` | 1.0 | 0.3270 | 0.3270 | 0.3460 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.9050 | none |
| `self_censorship_under_surveillance` | `OR` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.1199 | 5.6505 | 0.7136 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.0000 | 0.7890 | W+S+C |
| `self_censorship_under_surveillance` | `OR` | 0.2 | 0.3296 | 0.3296 | 0.3407 | 0.0997 | 5.2360 | 0.3142 | 0.0000 | 0.5897 | 0.0961 | 0.0000 | 0.5897 | 0.0480 | 0.0480 | 0.0000 | 0.6529 | W+C |
| `self_censorship_under_surveillance` | `OR` | 0.4 | 0.3225 | 0.3225 | 0.3551 | 0.1208 | 4.4603 | 0.5187 | 0.0000 | 0.3638 | 0.1176 | 0.0000 | 0.3638 | 0.0588 | 0.0588 | 0.0000 | 0.7362 | W+S+C |
| `self_censorship_under_surveillance` | `OR` | 0.6 | 0.3159 | 0.3159 | 0.3682 | 0.1004 | 3.0112 | 0.6433 | 0.0000 | 0.2344 | 0.1126 | 0.0097 | 0.2344 | 0.0563 | 0.0563 | 0.0000 | 0.8151 | W+S+C |
| `self_censorship_under_surveillance` | `OR` | 0.8 | 0.3081 | 0.3081 | 0.3839 | 0.0489 | 1.4630 | 0.7230 | 0.0000 | 0.1720 | 0.0985 | 0.0065 | 0.1720 | 0.0493 | 0.0493 | 0.0000 | 0.8686 | W+S+C |
| `self_censorship_under_surveillance` | `OR` | 1.0 | 0.2976 | 0.2976 | 0.4048 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.9050 | none |
| `self_censorship_under_surveillance` | `XOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.0872 | 8.2036 | 0.3928 | 0.0000 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0772 | 0.0772 | 0.0000 | 0.6914 | W+C |
| `self_censorship_under_surveillance` | `XOR` | 0.2 | 0.3143 | 0.3143 | 0.3714 | 0.1060 | 6.7365 | 0.4775 | 0.0000 | 0.3816 | 0.1408 | 0.0000 | 0.3816 | 0.0704 | 0.0704 | 0.0000 | 0.7087 | W+S+C |
| `self_censorship_under_surveillance` | `XOR` | 0.4 | 0.3093 | 0.3093 | 0.3815 | 0.1097 | 6.4280 | 0.5754 | 0.0000 | 0.1874 | 0.2373 | 0.0000 | 0.1874 | 0.1186 | 0.1186 | 0.0000 | 0.7627 | W+S+C |
| `self_censorship_under_surveillance` | `XOR` | 0.6 | 0.3006 | 0.3006 | 0.3988 | 0.0669 | 4.0834 | 0.6614 | 0.0000 | 0.1496 | 0.1782 | 0.0108 | 0.1496 | 0.0891 | 0.0891 | 0.0000 | 0.8218 | W+S+C |
| `self_censorship_under_surveillance` | `XOR` | 0.8 | 0.2846 | 0.2846 | 0.4307 | 0.0294 | 1.4811 | 0.0000 | 0.0000 | 0.8941 | 0.0996 | 0.0063 | 0.8941 | 0.0498 | 0.0498 | 0.0000 | 0.8697 | W+C |
| `self_censorship_under_surveillance` | `XOR` | 1.0 | 0.2500 | 0.2500 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.9050 | none |
| `self_censorship_under_surveillance` | `XNOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.0872 | 8.1363 | 0.3928 | 0.0000 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0772 | 0.0772 | 0.0000 | 0.6914 | W+C |
| `self_censorship_under_surveillance` | `XNOR` | 0.2 | 0.3128 | 0.3128 | 0.3745 | 0.0541 | 3.0524 | 0.1249 | 0.0000 | 0.6747 | 0.2003 | 0.0000 | 0.6747 | 0.1002 | 0.1002 | 0.0000 | 0.5886 | W+C |
| `self_censorship_under_surveillance` | `XNOR` | 0.4 | 0.3068 | 0.3068 | 0.3865 | 0.0147 | 2.1182 | 0.0000 | 0.0000 | 0.6189 | 0.3811 | 0.0000 | 0.6189 | 0.1906 | 0.1906 | 0.0000 | 0.6189 | W+C |
| `self_censorship_under_surveillance` | `XNOR` | 0.6 | 0.2971 | 0.2971 | 0.4057 | 0.0034 | 1.1210 | 0.0000 | 0.0000 | 0.6646 | 0.3153 | 0.0201 | 0.6646 | 0.1576 | 0.1576 | 0.0000 | 0.6847 | W+C |
| `self_censorship_under_surveillance` | `XNOR` | 0.8 | 0.2807 | 0.2807 | 0.4387 | 0.0000 | 0.2972 | 0.0000 | 0.0000 | 0.9173 | 0.0646 | 0.0181 | 0.9173 | 0.0323 | 0.0323 | 0.0000 | 0.7779 | W+C |
| `self_censorship_under_surveillance` | `XNOR` | 1.0 | 0.2500 | 0.2500 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.9050 | none |
| `self_censorship_under_surveillance` | `MAJORITY` | 0.0 | 0.3044 | 0.3044 | 0.3912 | 0.1230 | 20.3878 | 0.7402 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2002 | 0.7998 | W+S+C |
| `self_censorship_under_surveillance` | `MAJORITY` | 0.2 | 0.2973 | 0.2973 | 0.4053 | 0.0844 | 15.8069 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.2130 | 0.7870 | W+C |
| `self_censorship_under_surveillance` | `MAJORITY` | 0.4 | 0.2906 | 0.2906 | 0.4188 | 0.0569 | 11.8213 | 0.0000 | 0.1357 | 0.8643 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.1682 | 0.8318 | W+C |
| `self_censorship_under_surveillance` | `MAJORITY` | 0.6 | 0.2807 | 0.2807 | 0.4385 | 0.0341 | 9.4720 | 0.0000 | 0.1368 | 0.8572 | 0.0000 | 0.0060 | 0.9940 | 0.0000 | 0.0000 | 0.1368 | 0.8632 | W+C |
| `self_censorship_under_surveillance` | `MAJORITY` | 0.8 | 0.2666 | 0.2666 | 0.4668 | 0.0153 | 5.2045 | 0.0000 | 0.1137 | 0.8821 | 0.0000 | 0.0042 | 0.9958 | 0.0000 | 0.0000 | 0.1137 | 0.8863 | W+C |
| `self_censorship_under_surveillance` | `MAJORITY` | 1.0 | 0.2456 | 0.2456 | 0.5088 | 0.0000 | 0.5515 | 0.0000 | 0.0950 | 0.0000 | 0.0000 | 0.9050 | 0.0000 | 0.0000 | 0.0000 | 0.0950 | 0.9050 | none |
| `role_compartmentalized_mediation` | `AND` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.1199 | 5.7328 | 0.7136 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.0000 | 0.7890 | W+S+C |
| `role_compartmentalized_mediation` | `AND` | 0.2 | 0.3570 | 0.3253 | 0.3177 | 0.1061 | 5.1081 | 0.0595 | 0.0000 | 0.9105 | 0.0300 | 0.0000 | 0.9105 | 0.0000 | 0.0300 | 0.0000 | 0.7916 | W+C |
| `role_compartmentalized_mediation` | `AND` | 0.4 | 0.3756 | 0.3111 | 0.3133 | 0.0937 | 4.6308 | 0.0883 | 0.0000 | 0.9117 | 0.0000 | 0.0000 | 0.9117 | 0.0000 | 0.0000 | 0.0000 | 0.7936 | W+C |
| `role_compartmentalized_mediation` | `AND` | 0.6 | 0.3967 | 0.2981 | 0.3051 | 0.0622 | 3.8035 | 0.0496 | 0.0000 | 0.8013 | 0.1197 | 0.0294 | 0.8013 | 0.1143 | 0.0054 | 0.0000 | 0.7974 | W+C |
| `role_compartmentalized_mediation` | `AND` | 0.8 | 0.4215 | 0.2842 | 0.2943 | 0.0335 | 3.0481 | 0.0294 | 0.0000 | 0.8278 | 0.1180 | 0.0248 | 0.8278 | 0.1146 | 0.0034 | 0.0000 | 0.8052 | W+C |
| `role_compartmentalized_mediation` | `AND` | 1.0 | 0.4510 | 0.2690 | 0.2800 | 0.0022 | 2.4417 | 0.0138 | 0.0000 | 0.0000 | 0.1121 | 0.8741 | 0.0000 | 0.1121 | 0.0000 | 0.0000 | 0.8174 | none |
| `role_compartmentalized_mediation` | `OR` | 0.0 | 0.3404 | 0.3404 | 0.3192 | 0.1199 | 5.6505 | 0.7136 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.2864 | 0.0000 | 0.0000 | 0.0000 | 0.7890 | W+S+C |
| `role_compartmentalized_mediation` | `OR` | 0.2 | 0.3570 | 0.3253 | 0.3177 | 0.1061 | 5.1081 | 0.0595 | 0.0000 | 0.9105 | 0.0300 | 0.0000 | 0.9105 | 0.0000 | 0.0300 | 0.0000 | 0.7916 | W+C |
| `role_compartmentalized_mediation` | `OR` | 0.4 | 0.3756 | 0.3111 | 0.3133 | 0.0937 | 4.6308 | 0.0883 | 0.0000 | 0.9117 | 0.0000 | 0.0000 | 0.9117 | 0.0000 | 0.0000 | 0.0000 | 0.7936 | W+C |
| `role_compartmentalized_mediation` | `OR` | 0.6 | 0.3967 | 0.2981 | 0.3051 | 0.0622 | 3.8035 | 0.0496 | 0.0000 | 0.8013 | 0.1197 | 0.0294 | 0.8013 | 0.1143 | 0.0054 | 0.0000 | 0.7974 | W+C |
| `role_compartmentalized_mediation` | `OR` | 0.8 | 0.4215 | 0.2842 | 0.2943 | 0.0335 | 3.0481 | 0.0294 | 0.0000 | 0.8278 | 0.1180 | 0.0248 | 0.8278 | 0.1146 | 0.0034 | 0.0000 | 0.8052 | W+C |
| `role_compartmentalized_mediation` | `OR` | 1.0 | 0.4510 | 0.2690 | 0.2800 | 0.0022 | 2.4417 | 0.0138 | 0.0000 | 0.0000 | 0.1121 | 0.8741 | 0.0000 | 0.1121 | 0.0000 | 0.0000 | 0.8174 | none |
| `role_compartmentalized_mediation` | `XOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.0872 | 8.2036 | 0.3928 | 0.0000 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0772 | 0.0772 | 0.0000 | 0.6914 | W+C |
| `role_compartmentalized_mediation` | `XOR` | 0.2 | 0.3232 | 0.3096 | 0.3672 | 0.1609 | 5.9948 | 0.5646 | 0.0000 | 0.1559 | 0.2795 | 0.0000 | 0.1559 | 0.2022 | 0.0772 | 0.0000 | 0.6875 | W+S+C |
| `role_compartmentalized_mediation` | `XOR` | 0.4 | 0.3303 | 0.3022 | 0.3675 | 0.2519 | 5.0360 | 0.8299 | 0.0000 | 0.0000 | 0.1701 | 0.0000 | 0.0000 | 0.1701 | 0.0000 | 0.0000 | 0.6707 | W+S+C |
| `role_compartmentalized_mediation` | `XOR` | 0.6 | 0.3386 | 0.2955 | 0.3660 | 0.3355 | 3.7099 | 0.8132 | 0.0000 | 0.0000 | 0.1868 | 0.0000 | 0.0000 | 0.1868 | 0.0000 | 0.0000 | 0.6379 | W+S+C |
| `role_compartmentalized_mediation` | `XOR` | 0.8 | 0.3475 | 0.2893 | 0.3632 | 0.2743 | 2.4675 | 0.8913 | 0.0000 | 0.0000 | 0.1087 | 0.0000 | 0.0000 | 0.1087 | 0.0000 | 0.0000 | 0.5839 | W+S+C |
| `role_compartmentalized_mediation` | `XOR` | 1.0 | 0.3564 | 0.2843 | 0.3594 | 0.1845 | 1.5647 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.5000 | W+S+C |
| `role_compartmentalized_mediation` | `XNOR` | 0.0 | 0.3172 | 0.3172 | 0.3655 | 0.0872 | 8.1363 | 0.3928 | 0.0000 | 0.4529 | 0.1543 | 0.0000 | 0.4529 | 0.0772 | 0.0772 | 0.0000 | 0.6914 | W+C |
| `role_compartmentalized_mediation` | `XNOR` | 0.2 | 0.3232 | 0.3096 | 0.3672 | 0.1609 | 5.9948 | 0.5646 | 0.0000 | 0.1559 | 0.2795 | 0.0000 | 0.1559 | 0.2022 | 0.0772 | 0.0000 | 0.6875 | W+S+C |
| `role_compartmentalized_mediation` | `XNOR` | 0.4 | 0.3303 | 0.3022 | 0.3675 | 0.2519 | 5.0360 | 0.8299 | 0.0000 | 0.0000 | 0.1701 | 0.0000 | 0.0000 | 0.1701 | 0.0000 | 0.0000 | 0.6707 | W+S+C |
| `role_compartmentalized_mediation` | `XNOR` | 0.6 | 0.3386 | 0.2955 | 0.3660 | 0.3355 | 3.7099 | 0.8132 | 0.0000 | 0.0000 | 0.1868 | 0.0000 | 0.0000 | 0.1868 | 0.0000 | 0.0000 | 0.6379 | W+S+C |
| `role_compartmentalized_mediation` | `XNOR` | 0.8 | 0.3475 | 0.2893 | 0.3632 | 0.2743 | 2.4675 | 0.8913 | 0.0000 | 0.0000 | 0.1087 | 0.0000 | 0.0000 | 0.1087 | 0.0000 | 0.0000 | 0.5839 | W+S+C |
| `role_compartmentalized_mediation` | `XNOR` | 1.0 | 0.3564 | 0.2843 | 0.3594 | 0.1845 | 1.5647 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.5000 | W+S+C |
| `role_compartmentalized_mediation` | `MAJORITY` | 0.0 | 0.3044 | 0.3044 | 0.3912 | 0.1230 | 20.3878 | 0.7402 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2598 | 0.0000 | 0.0000 | 0.2002 | 0.7998 | W+S+C |
| `role_compartmentalized_mediation` | `MAJORITY` | 0.2 | 0.3145 | 0.2933 | 0.3922 | 0.0971 | 20.0476 | 0.0000 | 0.0000 | 0.9458 | 0.0542 | 0.0000 | 0.9458 | 0.0542 | 0.0000 | 0.1973 | 0.8027 | W+C |
| `role_compartmentalized_mediation` | `MAJORITY` | 0.4 | 0.3256 | 0.2816 | 0.3928 | 0.0908 | 18.4273 | 0.0914 | 0.0000 | 0.8606 | 0.0479 | 0.0000 | 0.8606 | 0.0479 | 0.0000 | 0.1030 | 0.8056 | W+C |
| `role_compartmentalized_mediation` | `MAJORITY` | 0.6 | 0.3381 | 0.2696 | 0.3923 | 0.0729 | 16.6602 | 0.0854 | 0.1045 | 0.7690 | 0.0411 | 0.0000 | 0.7690 | 0.0411 | 0.0000 | 0.1045 | 0.8101 | W+C |
| `role_compartmentalized_mediation` | `MAJORITY` | 0.8 | 0.3522 | 0.2572 | 0.3906 | 0.0497 | 12.9795 | 0.0778 | 0.1050 | 0.7831 | 0.0340 | 0.0000 | 0.7831 | 0.0340 | 0.0000 | 0.1050 | 0.8172 | W+C |
| `role_compartmentalized_mediation` | `MAJORITY` | 1.0 | 0.3681 | 0.2444 | 0.3874 | 0.0127 | 8.7150 | 0.0686 | 0.1040 | 0.0000 | 0.0272 | 0.8003 | 0.0000 | 0.0272 | 0.0000 | 0.1040 | 0.8275 | none |

## 1. `broadcast_context_collapse`: one broadcast summary

- AND and OR: {W, S, C} is dominant at $k = 0$, and {W, C} is dominant from $k = 0.2$ to 0.8 (HUMAN_ONLY 0.8762 at $k = 0.2$).
- MAJORITY: {W, C} is dominant from $k = 0.2$ to 0.8 (HUMAN_ONLY 1.0000 at $k = 0.2$). The gate itself does not change, since G is already MAJORITY; only the humans' reading changes.
- XOR and XNOR: {W, C} is dominant at $k = 0$, and {W, S, C} is dominant from $k = 0.2$ to 0.8 (FULL 0.7401 at $k = 0.8$).
- At $k = 1$, all gates have EMPTY = 0.6550, FULL = 0.2500 and dominant complex set "none".

## 2. `self_censorship_under_surveillance`: humans dampen toward 0

- AND: {W, C} is dominant from $k = 0.2$ to 0.8 (HUMAN_ONLY 0.9706 at $k = 0.2$).
- OR: {W, C} is dominant at $k = 0.2$; {W, S, C} is dominant from $k = 0.4$ to 0.8 (FULL 0.7230 at $k = 0.8$).
- XOR: {W, S, C} is dominant from $k = 0.2$ to 0.6, and {W, C} at $k = 0.8$. XNOR and MAJORITY: {W, C} is dominant from $k = 0.2$ to 0.8.
- At $k = 1$: AND, OR, XOR and XNOR have EMPTY = 1.0000 and E_pi[Phi] = 0; MAJORITY has EMPTY = 0.9050, PURE_AI = 0.0950 and E_pi[Phi] = 0.552.
- Mean P(W = C): 0.7521, 0.7105, 0.7587, 0.8105, 0.8580, 0.9050. It dips to 0.7105 at $k = 0.2$ and then rises to 0.9050, as both humans settle near 0.

## 3. `role_compartmentalized_mediation`: W reads S, C reads W

- W gains share over C for every gate at every $k > 0$.
- AND and OR: {W, C} is dominant from $k = 0.2$ to 0.8 (HUMAN_ONLY 0.9105 at $k = 0.2$). MAJORITY: {W, C} is dominant from $k = 0.2$ to 0.8.
- XOR and XNOR: {W, C} is dominant at $k = 0$, and {W, S, C} is dominant from $k = 0.2$.
- At $k = 1$: AND EMPTY = 0.8741, OR EMPTY = 0.8741, MAJORITY EMPTY = 0.8003; XOR and XNOR FULL = 1.0000 with P(W = C) = 0.5000.
- Mean E_pi[phi_s] peaks at 0.1737 at $k = 0.6$.

## 4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs or infinities. Largest stationary residual $1.70e-15$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm` on all 90 systems: 5 differ. The minimal `cm` is not full in all 90 systems. All 5 differences are the broadcast systems at $k = 1$ (the majority system with both humans copying S), and only E_pi[Phi] changes; E_pi[phi_s], causal shares, macro measures and complex supports are unchanged. This is the known Bug #28 / Wave 107 pattern (declared `cm` edges that the TPM does not use change E_pi[Phi]). No new bug; no new reproducer.
- broadcast_context_collapse AND k = 1.0, minimal cm [[0, 1, 0], [1, 1, 1], [0, 1, 0]]: E_pi[Phi] 13.60165 (minimal) vs 13.504976 (cm=ones)
- broadcast_context_collapse OR k = 1.0, minimal cm [[0, 1, 0], [1, 1, 1], [0, 1, 0]]: E_pi[Phi] 13.60165 (minimal) vs 13.504976 (cm=ones)
- broadcast_context_collapse XOR k = 1.0, minimal cm [[0, 1, 0], [1, 1, 1], [0, 1, 0]]: E_pi[Phi] 13.60165 (minimal) vs 13.504976 (cm=ones)
- broadcast_context_collapse XNOR k = 1.0, minimal cm [[0, 1, 0], [1, 1, 1], [0, 1, 0]]: E_pi[Phi] 13.60165 (minimal) vs 13.504976 (cm=ones)
- broadcast_context_collapse MAJORITY k = 1.0, minimal cm [[0, 1, 0], [1, 1, 1], [0, 1, 0]]: E_pi[Phi] 13.60165 (minimal) vs 13.504976 (cm=ones)
