# Findings: Private AI Copilots vs Shared Mediation in Quads (Wave 188)

All 60 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $1.79 \times 10^{-15}$, below $10^{-12}$, and every system had a unique stationary distribution. Computation took 719.5 s with 4 worker processes.

At $k = 0$ the three regimes are identical for every gate. All means below are over the 4 gates unless a gate is named. `MAJORITY` means $S_W$ uses $\mathrm{MAJ}(W, S_W, C)$ and $S_C$ uses $\mathrm{MAJ}(W, S_C, C)$.

**Short answers**
- **Private silos:** personalizing each copilot to its owner splits the quad into the owner dyads $\{W, S_W\}$ and $\{S_C, C\}$ only partly, and only at intermediate $k$. The split peaks at $k = 0.75$, where each owner dyad is present in a mean mass of 0.5907, and falls back to 0.2683 at $k = 1$, where the full quad is again the main complex in 0.7062 of the mass. Causal shares barely move: mean $\alpha_H$ goes from 0.5946 to 0.6060.
- **A2A sync:** yes. Letting the copilots sync with each other creates an autonomous AI complex $\{S_W, S_C\}$, present in 1.0000 of the mass at $k = 1$, and AI causal share rises from 0.4054 to 0.6201, overtaking the humans. The human dyad $\{W, C\}$ is also present in every state at $k = 1$, and it is the main complex more often (0.6469) than the AI dyad (0.3531).
- **Human direct bypass:** the humans become the main complex. $\{W, C\}$ is the main complex in 1.0000 of the mass from $k = 0.5$ on, and mean $\alpha_H$ rises to 0.6871 at $k = 1$. The copilots keep 0.3129 of causal share even when the humans ignore them.
- In all three regimes, human agreement $P(W = C)$ falls from 0.7385 at $k = 0$ to 0.5000 at $k = 1$, and $\mathbb{E}_\pi[\varphi_s]$ of the full quad falls to 0 at $k = 1$ for A2A and bypass.

## Means over the 4 gates

| regime | k | alpha_W | alpha_SW | alpha_SC | alpha_C | alpha_H | alpha_AI | E_pi_phi_s | E_pi_Phi | `TRUE_MACRO` strict | `FULL` | `PURE_AI` | `HUMAN_ONLY` | `MIXED` | `EMPTY` | {W,C} present | {S_W,S_C} present | {W,S_W} present | {S_C,C} present | P(W=C) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `private_silo_personalization` | 0.0 | 0.2973 | 0.2027 | 0.2027 | 0.2973 | 0.5946 | 0.4054 | 0.1276 | 32.0168 | 0.5040 | 0.5834 \| 0.0000 \| 0.1949 \| 0.2217 \| 0.0000 \| 0.1949 \| 0.0000 \| 0.0585 \| 0.0585 \| 0.7385 |
| `private_silo_personalization` | 0.25 | 0.2978 | 0.2022 | 0.2022 | 0.2978 | 0.5957 | 0.4043 | 0.1237 | 18.8779 | 0.9832 | 0.5237 \| 0.0102 \| 0.3554 \| 0.1106 \| 0.0000 \| 0.3657 \| 0.0000 \| 0.1106 \| 0.1106 \| 0.6987 |
| `private_silo_personalization` | 0.5 | 0.2994 | 0.2006 | 0.2006 | 0.2994 | 0.5987 | 0.4013 | 0.1194 | 12.7612 | 0.9607 | 0.4626 \| 0.0187 \| 0.1925 \| 0.3262 \| 0.0000 \| 0.2113 \| 0.0000 \| 0.3211 \| 0.3211 \| 0.6529 |
| `private_silo_personalization` | 0.75 | 0.3009 | 0.1991 | 0.1991 | 0.3009 | 0.6018 | 0.3982 | 0.1308 | 8.0635 | 1.0000 | 0.3947 \| 0.0000 \| 0.0146 \| 0.5907 \| 0.0000 \| 0.0146 \| 0.0000 \| 0.5907 \| 0.5907 \| 0.5938 |
| `private_silo_personalization` | 1.0 | 0.3030 | 0.1970 | 0.1970 | 0.3030 | 0.6060 | 0.3940 | 0.2090 | 6.0097 | 1.0000 | 0.7062 \| 0.0000 \| 0.0255 \| 0.2683 \| 0.0000 \| 0.0255 \| 0.0000 \| 0.2683 \| 0.2683 \| 0.5000 |
| `agent_to_agent_sync` | 0.0 | 0.2973 | 0.2027 | 0.2027 | 0.2973 | 0.5946 | 0.4054 | 0.1276 | 32.0168 | 0.5040 | 0.5834 \| 0.0000 \| 0.1949 \| 0.2217 \| 0.0000 \| 0.1949 \| 0.0000 \| 0.0585 \| 0.0585 \| 0.7385 |
| `agent_to_agent_sync` | 0.25 | 0.2689 | 0.2311 | 0.2311 | 0.2689 | 0.5379 | 0.4621 | 0.0793 | 233.1557 | 0.9767 | 0.0897 \| 0.0870 \| 0.7581 \| 0.0652 \| 0.0000 \| 0.8451 \| 0.8087 \| 0.0475 \| 0.0475 \| 0.7182 |
| `agent_to_agent_sync` | 0.5 | 0.2480 | 0.2520 | 0.2520 | 0.2480 | 0.4961 | 0.5039 | 0.0761 | 100.1515 | 0.6229 | 0.0830 \| 0.4079 \| 0.5091 \| 0.0000 \| 0.0000 \| 0.9170 \| 0.9106 \| 0.0000 \| 0.0000 \| 0.6893 |
| `agent_to_agent_sync` | 0.75 | 0.2240 | 0.2760 | 0.2760 | 0.2240 | 0.4479 | 0.5521 | 0.0406 | 29.8297 | 0.8825 | 0.0832 \| 0.5581 \| 0.3586 \| 0.0000 \| 0.0000 \| 0.9168 \| 0.9168 \| 0.0000 \| 0.0000 \| 0.6380 |
| `agent_to_agent_sync` | 1.0 | 0.1900 | 0.3100 | 0.3100 | 0.1900 | 0.3799 | 0.6201 | 0.0000 | 6.3411 | 0.2683 | 0.0000 \| 0.3531 \| 0.6469 \| 0.0000 \| 0.0000 \| 1.0000 \| 1.0000 \| 0.0000 \| 0.0000 \| 0.5000 |
| `human_direct_bypass` | 0.0 | 0.2973 | 0.2027 | 0.2027 | 0.2973 | 0.5946 | 0.4054 | 0.1276 | 32.0168 | 0.5040 | 0.5834 \| 0.0000 \| 0.1949 \| 0.2217 \| 0.0000 \| 0.1949 \| 0.0000 \| 0.0585 \| 0.0585 \| 0.7385 |
| `human_direct_bypass` | 0.25 | 0.3100 | 0.1900 | 0.1900 | 0.3100 | 0.6200 | 0.3800 | 0.0855 | 26.7070 | 0.9623 | 0.2624 \| 0.0000 \| 0.7331 \| 0.0045 \| 0.0000 \| 0.7331 \| 0.0000 \| 0.0000 \| 0.0000 \| 0.7110 |
| `human_direct_bypass` | 0.5 | 0.3230 | 0.1770 | 0.1770 | 0.3230 | 0.6459 | 0.3541 | 0.0496 | 19.5724 | 0.6861 | 0.0000 \| 0.0000 \| 1.0000 \| 0.0000 \| 0.0000 \| 1.0000 \| 0.0000 \| 0.0000 \| 0.0000 \| 0.6720 |
| `human_direct_bypass` | 0.75 | 0.3352 | 0.1648 | 0.1648 | 0.3352 | 0.6704 | 0.3296 | 0.0207 | 14.0434 | 0.5648 | 0.0000 \| 0.0000 \| 1.0000 \| 0.0000 \| 0.0000 \| 1.0000 \| 0.0000 \| 0.0000 \| 0.0000 \| 0.6113 |
| `human_direct_bypass` | 1.0 | 0.3435 | 0.1565 | 0.1565 | 0.3435 | 0.6871 | 0.3129 | 0.0000 | 7.9925 | 0.0000 | 0.0000 \| 0.0000 \| 1.0000 \| 0.0000 \| 0.0000 \| 1.0000 \| 0.0000 \| 0.0000 \| 0.0000 \| 0.5000 |

`EMPTY` is 0 in every system.

## Per-gate values

| regime | gate | k | alpha_H | alpha_AI | E_pi_phi_s | `FULL` | {W,C} present | {S_W,S_C} present | {W,S_W} present | {S_C,C} present | dominant complex set |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `private_silo_personalization` | `AND` | 0.0 | 0.6295 | 0.3705 | 0.1312 | 0.6703 | 0.0490 | 0.0000 | 0.0055 | 0.0055 | W+S_W+S_C+C |
| `private_silo_personalization` | `AND` | 0.25 | 0.6243 | 0.3757 | 0.1338 | 0.6107 | 0.3775 | 0.0000 | 0.0118 | 0.0118 | W+S_W+S_C+C |
| `private_silo_personalization` | `AND` | 0.5 | 0.6180 | 0.3820 | 0.1334 | 0.5398 | 0.0262 | 0.0000 | 0.4340 | 0.4340 | W+S_W+S_C+C |
| `private_silo_personalization` | `AND` | 0.75 | 0.6107 | 0.3893 | 0.1410 | 0.4548 | 0.0084 | 0.0000 | 0.5369 | 0.5369 | S_C+C \| W+S_W |
| `private_silo_personalization` | `AND` | 1.0 | 0.6060 | 0.3940 | 0.2090 | 0.7062 | 0.0255 | 0.0000 | 0.2683 | 0.2683 | W+S_W+S_C+C |
| `private_silo_personalization` | `OR` | 0.0 | 0.6295 | 0.3705 | 0.1312 | 0.6703 | 0.0490 | 0.0000 | 0.0055 | 0.0055 | W+S_W+S_C+C |
| `private_silo_personalization` | `OR` | 0.25 | 0.6243 | 0.3757 | 0.1338 | 0.6107 | 0.3775 | 0.0000 | 0.0118 | 0.0118 | W+S_W+S_C+C |
| `private_silo_personalization` | `OR` | 0.5 | 0.6180 | 0.3820 | 0.1334 | 0.5398 | 0.0262 | 0.0000 | 0.4340 | 0.4340 | W+S_W+S_C+C |
| `private_silo_personalization` | `OR` | 0.75 | 0.6107 | 0.3893 | 0.1410 | 0.4548 | 0.0084 | 0.0000 | 0.5369 | 0.5369 | S_C+C \| W+S_W |
| `private_silo_personalization` | `OR` | 1.0 | 0.6060 | 0.3940 | 0.2090 | 0.7062 | 0.0255 | 0.0000 | 0.2683 | 0.2683 | W+S_W+S_C+C |
| `private_silo_personalization` | `XOR` | 0.0 | 0.5844 | 0.4156 | 0.0968 | 0.3312 | 0.4296 | 0.0000 | 0.2229 | 0.2229 | W+C |
| `private_silo_personalization` | `XOR` | 0.25 | 0.5857 | 0.4143 | 0.0782 | 0.2642 | 0.3169 | 0.0000 | 0.4189 | 0.4189 | S_C+C \| W+S_W |
| `private_silo_personalization` | `XOR` | 0.5 | 0.5938 | 0.4062 | 0.0637 | 0.2151 | 0.6824 | 0.0000 | 0.0823 | 0.0823 | W+C |
| `private_silo_personalization` | `XOR` | 0.75 | 0.6017 | 0.3983 | 0.0834 | 0.1846 | 0.0416 | 0.0000 | 0.7738 | 0.7738 | S_C+C \| W+S_W |
| `private_silo_personalization` | `XOR` | 1.0 | 0.6060 | 0.3940 | 0.2090 | 0.7062 | 0.0255 | 0.0000 | 0.2683 | 0.2683 | W+S_W+S_C+C |
| `private_silo_personalization` | `MAJORITY` | 0.0 | 0.5351 | 0.4649 | 0.1510 | 0.6618 | 0.2522 | 0.0000 | 0.0000 | 0.0000 | W+S_W+S_C+C |
| `private_silo_personalization` | `MAJORITY` | 0.25 | 0.5484 | 0.4516 | 0.1491 | 0.6092 | 0.3908 | 0.0000 | 0.0000 | 0.0000 | W+S_W+S_C+C |
| `private_silo_personalization` | `MAJORITY` | 0.5 | 0.5651 | 0.4349 | 0.1472 | 0.5556 | 0.1103 | 0.0000 | 0.3341 | 0.3341 | W+S_W+S_C+C |
| `private_silo_personalization` | `MAJORITY` | 0.75 | 0.5840 | 0.4160 | 0.1577 | 0.4847 | 0.0000 | 0.0000 | 0.5153 | 0.5153 | S_C+C \| W+S_W |
| `private_silo_personalization` | `MAJORITY` | 1.0 | 0.6060 | 0.3940 | 0.2090 | 0.7062 | 0.0255 | 0.0000 | 0.2683 | 0.2683 | W+S_W+S_C+C |
| `agent_to_agent_sync` | `AND` | 0.0 | 0.6295 | 0.3705 | 0.1312 | 0.6703 | 0.0490 | 0.0000 | 0.0055 | 0.0055 | W+S_W+S_C+C |
| `agent_to_agent_sync` | `AND` | 0.25 | 0.5587 | 0.4413 | 0.0765 | 0.0347 | 0.9406 | 0.9406 | 0.0182 | 0.0182 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `AND` | 0.5 | 0.5073 | 0.4927 | 0.0768 | 0.0396 | 0.9604 | 0.9604 | 0.0000 | 0.0000 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `AND` | 0.75 | 0.4520 | 0.5480 | 0.0457 | 0.0605 | 0.9395 | 0.9395 | 0.0000 | 0.0000 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `AND` | 1.0 | 0.3799 | 0.6201 | 0.0000 | 0.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `OR` | 0.0 | 0.6295 | 0.3705 | 0.1312 | 0.6703 | 0.0490 | 0.0000 | 0.0055 | 0.0055 | W+S_W+S_C+C |
| `agent_to_agent_sync` | `OR` | 0.25 | 0.5587 | 0.4413 | 0.0765 | 0.0347 | 0.9406 | 0.9406 | 0.0182 | 0.0182 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `OR` | 0.5 | 0.5073 | 0.4927 | 0.0768 | 0.0396 | 0.9604 | 0.9604 | 0.0000 | 0.0000 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `OR` | 0.75 | 0.4520 | 0.5480 | 0.0457 | 0.0605 | 0.9395 | 0.9395 | 0.0000 | 0.0000 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `OR` | 1.0 | 0.3799 | 0.6201 | 0.0000 | 0.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `XOR` | 0.0 | 0.5844 | 0.4156 | 0.0968 | 0.3312 | 0.4296 | 0.0000 | 0.2229 | 0.2229 | W+C |
| `agent_to_agent_sync` | `XOR` | 0.25 | 0.5449 | 0.4551 | 0.0857 | 0.2894 | 0.4992 | 0.4992 | 0.1538 | 0.1538 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `XOR` | 0.5 | 0.5095 | 0.4905 | 0.0748 | 0.2528 | 0.7472 | 0.7472 | 0.0000 | 0.0000 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `XOR` | 0.75 | 0.4568 | 0.5432 | 0.0341 | 0.2121 | 0.7879 | 0.7879 | 0.0000 | 0.0000 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `XOR` | 1.0 | 0.3799 | 0.6201 | 0.0000 | 0.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `MAJORITY` | 0.0 | 0.5351 | 0.4649 | 0.1510 | 0.6618 | 0.2522 | 0.0000 | 0.0000 | 0.0000 | W+S_W+S_C+C |
| `agent_to_agent_sync` | `MAJORITY` | 0.25 | 0.4891 | 0.5109 | 0.0787 | 0.0000 | 1.0000 | 0.8543 | 0.0000 | 0.0000 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `MAJORITY` | 0.5 | 0.4602 | 0.5398 | 0.0759 | 0.0000 | 1.0000 | 0.9747 | 0.0000 | 0.0000 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `MAJORITY` | 0.75 | 0.4310 | 0.5690 | 0.0368 | 0.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | S_W+S_C \| W+C |
| `agent_to_agent_sync` | `MAJORITY` | 1.0 | 0.3799 | 0.6201 | 0.0000 | 0.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | S_W+S_C \| W+C |
| `human_direct_bypass` | `AND` | 0.0 | 0.6295 | 0.3705 | 0.1312 | 0.6703 | 0.0490 | 0.0000 | 0.0055 | 0.0055 | W+S_W+S_C+C |
| `human_direct_bypass` | `AND` | 0.25 | 0.6629 | 0.3371 | 0.0908 | 0.0530 | 0.9470 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `AND` | 0.5 | 0.6969 | 0.3031 | 0.0545 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `AND` | 0.75 | 0.7278 | 0.2722 | 0.0235 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `AND` | 1.0 | 0.7453 | 0.2547 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `OR` | 0.0 | 0.6295 | 0.3705 | 0.1312 | 0.6703 | 0.0490 | 0.0000 | 0.0055 | 0.0055 | W+S_W+S_C+C |
| `human_direct_bypass` | `OR` | 0.25 | 0.6629 | 0.3371 | 0.0908 | 0.0530 | 0.9470 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `OR` | 0.5 | 0.6969 | 0.3031 | 0.0545 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `OR` | 0.75 | 0.7278 | 0.2722 | 0.0235 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `OR` | 1.0 | 0.7453 | 0.2547 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `XOR` | 0.0 | 0.5844 | 0.4156 | 0.0968 | 0.3312 | 0.4296 | 0.0000 | 0.2229 | 0.2229 | W+C |
| `human_direct_bypass` | `XOR` | 0.25 | 0.6040 | 0.3960 | 0.0587 | 0.3039 | 0.6781 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `XOR` | 0.5 | 0.6237 | 0.3763 | 0.0302 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `XOR` | 0.75 | 0.6432 | 0.3568 | 0.0111 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `XOR` | 1.0 | 0.6617 | 0.3383 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `MAJORITY` | 0.0 | 0.5351 | 0.4649 | 0.1510 | 0.6618 | 0.2522 | 0.0000 | 0.0000 | 0.0000 | W+S_W+S_C+C |
| `human_direct_bypass` | `MAJORITY` | 0.25 | 0.5503 | 0.4497 | 0.1015 | 0.6396 | 0.3604 | 0.0000 | 0.0000 | 0.0000 | W+S_W+S_C+C |
| `human_direct_bypass` | `MAJORITY` | 0.5 | 0.5661 | 0.4339 | 0.0592 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `MAJORITY` | 0.75 | 0.5829 | 0.4171 | 0.0246 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | W+C |
| `human_direct_bypass` | `MAJORITY` | 1.0 | 0.5961 | 0.4039 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | S_C \| S_W \| W+C |

`AND` and `OR` give identical causal shares, $\mathbb{E}_\pi[\varphi_s]$ and complex supports at every $k$, and their $\mathbb{E}_\pi[\Phi]$ differs only slightly at a few points (for example private silo $k = 0.5$: 6.8406 for `AND` vs 6.6871 for `OR`). In the figure their lines overlap.

## 1. `private_silo_personalization`: owner dyads appear at intermediate $k$, then the full quad returns

- The owner dyads grow together and symmetrically: mean present mass of $\{W, S_W\}$ and of $\{S_C, C\}$ is 0.0585 at $k = 0$, 0.1106 at 0.25, 0.3211 at 0.5, 0.5907 at 0.75 and 0.2683 at 1.0.
- At $k = 0.75$ the dominant complex set is `S_C+C | W+S_W` for every gate, and mean `MIXED` support is 0.5907. Per gate, the owner-dyad present mass is 0.5369 (`AND`), 0.5369 (`OR`), 0.7738 (`XOR`) and 0.5153 (`MAJORITY`).
- At $k = 1$ each copilot copies its owner, all 4 gates give the same TPM, and the full quad $\{W, S_W, S_C, C\}$ is the main complex in 0.7062 of the mass. The owner dyads appear in the off-agreement states, so the full system does not stay split.
- The humans still read each other ($p_W = 0.5C + 0.5S_W$), so making the copilots private does not cut the link between the humans. That is why the split is partial.
- Causal shares hardly change: mean $\alpha_H$ is 0.5946, 0.5957, 0.5987, 0.6018, 0.6060. Personalization does not move causal share toward or away from the copilots.
- Mean $\mathbb{E}_\pi[\Phi]$ falls steadily from 32.0168 to 6.0097, while mean $\mathbb{E}_\pi[\varphi_s]$ rises to 0.2090 at $k = 1$, the highest value in this regime. Mean strict `TRUE_MACRO` reaches 1.0000 at $k = 0.75$ and 1.0.

## 2. `agent_to_agent_sync`: an autonomous AI dyad appears and AI share passes human share

- $\{S_W, S_C\}$ is never a complex at $k = 0$ (present mass 0). Its mean present mass is 0.8087 at $k = 0.25$, 0.9106 at 0.5, 0.9168 at 0.75 and 1.0000 at 1.0.
- The human dyad separates at the same time: mean $\{W, C\}$ present is 0.1949 at $k = 0$, 0.8451 at 0.25 and 1.0000 at 1.0. At $k = 1$ every state has both $\{W, C\}$ and $\{S_W, S_C\}$ as complexes, and the dominant complex set is `S_W+S_C | W+C` for every gate. The full quad is never the main complex at $k = 1$ (`FULL` = 0).
- Which dyad is the main complex at $k = 1$: `HUMAN_ONLY` ($\{W, C\}$) 0.6469, `PURE_AI` ($\{S_W, S_C\}$) 0.3531. The AI dyad is always present but is usually the weaker of the two.
- AI causal share rises monotonically: mean $\alpha_{AI}$ is 0.4054, 0.4621, 0.5039, 0.5521, 0.6201. It passes 0.5 between $k = 0.25$ and $k = 0.5$. At $k = 1$ each copilot has $\alpha = 0.3100$ and each human has $\alpha = 0.1900$.
- Mean $\mathbb{E}_\pi[\varphi_s]$ falls from 0.1276 to 0 at $k = 1$. Mean $\mathbb{E}_\pi[\Phi]$ jumps to 233.1557 at $k = 0.25$ (`MAJORITY` alone is 854.2383) and then falls to 6.3411 at $k = 1$.
- At $k = 1$ the copilots copy each other, all 4 gates give the same TPM, and strict `TRUE_MACRO` is 0.2683.

## 3. `human_direct_bypass`: the human dyad becomes the main complex

- Mean `HUMAN_ONLY` support and mean $\{W, C\}$ present are 0.1949 at $k = 0$, 0.7331 at 0.25 and 1.0000 at $k = 0.5$, 0.75 and 1.0, for every gate.
- Mean $\alpha_H$ rises steadily: 0.5946, 0.6200, 0.6459, 0.6704, 0.6871. At $k = 1$ it depends on the gate: 0.7453 for `AND` and `OR`, 0.6617 for `XOR`, 0.5961 for `MAJORITY`. The copilots still read the humans through $g$, so they keep a causal share (mean 0.3129 at $k = 1$).
- At `MAJORITY` $k = 1$, the copilot singletons $\{S_W\}$ and $\{S_C\}$ also appear as complexes in some states, but with lower $\varphi_s$ than $\{W, C\}$, so the main complex is $\{W, C\}$ in every state.
- Mean $\mathbb{E}_\pi[\varphi_s]$ falls from 0.1276 to 0 at $k = 1$, and strict `TRUE_MACRO` falls from 0.9623 at $k = 0.25$ to 0 at $k = 1$.

## 4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs or infinities. Largest stationary residual $1.79 \times 10^{-15}$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm` on all 60 systems: 4 differ, all only in $\mathbb{E}_\pi[\Phi]$:
  - shared baseline `MAJORITY` $k = 0.0$ (same TPM in all three regimes): 90.853695 (ones) vs 90.914377 (minimal).
  - `agent_to_agent_sync` `XOR` $k = 0.5$: 11.351901 (ones) vs 11.455407 (minimal).
- This is the known Wave 107 issue (Bug #28 pattern): declaring cm edges that the TPM does not use changes the $\Phi$-structure. No new bug; no new reproducer.
- The minimal `cm` is not full in all 60 systems. Headline results use the minimal `cm`.
