# Findings: Delegation Chains and Multi-Hop AI Agent Cascades (Wave 176)

All 60 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $1.38 \times 10^{-15}$, below the $10^{-12}$ threshold, and every system had a unique stationary distribution. Computation took 636.4 s (about 11 min) with 4 worker processes.

The architecture rules are modelling choices, because the brief describes them in words only (see `README.md`). All means below are over the 4 gates unless a gate is named.

## Means over the 4 gates

| arch | d | alpha_S1 | alpha_S2 | alpha_AI | alpha_H | E_pi_phi_s | E_pi_Phi | TRUE_MACRO strict | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | {W,C} present | {S1,S2} present | {W,S1} present | {S2,C} present | P(W=C) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| serial_agent_chain | 0.0 | 0.2734 | 0.1129 | 0.3863 | 0.6137 | 0.0000 | 4.0730 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.5000 |
| serial_agent_chain | 0.25 | 0.2563 | 0.1825 | 0.4388 | 0.5612 | 0.1125 | 10.0212 | 0.7212 | 0.4511 | 0.0000 | 0.5489 | 0.0000 | 0.0000 | 0.5489 | 0.0000 | 0.0000 | 0.0000 | 0.6469 |
| serial_agent_chain | 0.5 | 0.2422 | 0.2452 | 0.4874 | 0.5126 | 0.0993 | 15.3289 | 0.7182 | 0.4641 | 0.0000 | 0.3968 | 0.1391 | 0.0000 | 0.3968 | 0.0000 | 0.0000 | 0.0000 | 0.7163 |
| serial_agent_chain | 0.75 | 0.2484 | 0.2944 | 0.5428 | 0.4572 | 0.1207 | 10.7740 | 0.9564 | 0.3772 | 0.0347 | 0.4863 | 0.1018 | 0.0000 | 0.5210 | 0.0000 | 0.0000 | 0.0000 | 0.7868 |
| serial_agent_chain | 1.0 | 0.2477 | 0.3508 | 0.5985 | 0.4015 | 0.1286 | 4.4389 | 0.0660 | 0.5270 | 0.0000 | 0.0000 | 0.0712 | 0.4017 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.9050 |
| manager_worker_ai_hierarchy | 0.0 | 0.3042 | 0.3042 | 0.6084 | 0.3916 | 0.1281 | 19.2910 | 0.4133 | 0.4370 | 0.0463 | 0.0000 | 0.1399 | 0.3768 | 0.0000 | 0.0082 | 0.1093 | 0.1093 | 0.6367 |
| manager_worker_ai_hierarchy | 0.25 | 0.3197 | 0.3028 | 0.6225 | 0.3775 | 0.1043 | 14.2440 | 0.5305 | 0.1703 | 0.1151 | 0.0000 | 0.3784 | 0.3362 | 0.0000 | 0.0780 | 0.1218 | 0.1492 | 0.6230 |
| manager_worker_ai_hierarchy | 0.5 | 0.3359 | 0.3028 | 0.6387 | 0.3613 | 0.0502 | 10.8603 | 0.6243 | 0.1655 | 0.1469 | 0.0000 | 0.3762 | 0.3114 | 0.0000 | 0.1115 | 0.1062 | 0.1336 | 0.6156 |
| manager_worker_ai_hierarchy | 0.75 | 0.3518 | 0.3050 | 0.6568 | 0.3432 | 0.0251 | 8.3470 | 0.6080 | 0.0000 | 0.1584 | 0.0000 | 0.5470 | 0.2946 | 0.0000 | 0.1348 | 0.0493 | 0.0717 | 0.6115 |
| manager_worker_ai_hierarchy | 1.0 | 0.3681 | 0.3072 | 0.6753 | 0.3247 | 0.0000 | 6.6544 | 0.2876 | 0.0000 | 0.1063 | 0.0000 | 0.5662 | 0.3275 | 0.0000 | 0.0944 | 0.0340 | 0.0000 | 0.6079 |
| verified_agent_handoff | 0.0 | 0.2734 | 0.1129 | 0.3863 | 0.6137 | 0.0000 | 4.0730 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.5000 |
| verified_agent_handoff | 0.25 | 0.2363 | 0.1784 | 0.4148 | 0.5852 | 0.0690 | 43.1055 | 0.6027 | 0.2263 | 0.0000 | 0.7737 | 0.0000 | 0.0000 | 0.7737 | 0.0000 | 0.0000 | 0.0000 | 0.6539 |
| verified_agent_handoff | 0.5 | 0.2073 | 0.2345 | 0.4418 | 0.5582 | 0.1047 | 127.2097 | 0.2675 | 0.2474 | 0.0000 | 0.4106 | 0.3420 | 0.0000 | 0.4106 | 0.0000 | 0.0000 | 0.0000 | 0.7325 |
| verified_agent_handoff | 0.75 | 0.1862 | 0.2730 | 0.4592 | 0.5408 | 0.0351 | 59.6926 | 1.0000 | 0.0000 | 0.0000 | 0.2014 | 0.7986 | 0.0000 | 0.2014 | 0.0000 | 0.0000 | 0.0979 | 0.8042 |
| verified_agent_handoff | 1.0 | 0.1421 | 0.3312 | 0.4732 | 0.5268 | 0.0000 | 5.4739 | 0.0950 | 0.0000 | 0.0238 | 0.0000 | 0.9050 | 0.0712 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.9050 |

## 1. `serial_agent_chain`: the second AI hop amplifies AI share, and $\{S1, S2\}$ never forms

- Mean $\alpha_{AI}$ rises from 0.3863 at $d = 0$ to 0.5985 at $d = 1$, and mean $\alpha_H$ falls from 0.6137 to 0.4015. $\alpha_{AI}$ rises for every gate (for example LITERACY 0.358 to 0.582, XOR 0.398 to 0.619).
- The gain sits in the second hop: mean $\alpha_{S2}$ rises from 0.1129 to 0.3508, while mean $\alpha_{S1}$ stays near 0.25 (0.2734 to 0.2477).
- The joint complex $\{S1, S2\}$ is present with mass 0 in every serial system. The two AI agents do not form an autonomous AI sub-complex.
- $\{W, C\}$ is present with mass 1.0 for every gate at $d = 0$, and with mass 0 for every gate at $d = 1$.
- At $d = 1$, mean `EMPTY` is 0.4017: MAJORITY 0.718 and COOPTIVE 0.794 have no complex in most states, while LITERACY and XOR are mostly `FULL` (0.905).
- Mean strict `TRUE_MACRO` is 0 at $d = 0$, between 0.7182 and 0.9564 for $d = 0.25$ to $0.75$, and 0.0660 at $d = 1$.

## 2. `manager_worker_ai_hierarchy`: share concentrates in the planner `S1`, and $\{W, C\}$ never appears

- Mean $\alpha_{AI}$ rises from 0.6084 to 0.6753, the highest AI share of the three architectures.
- Mean $\alpha_{S1}$ rises from 0.3042 to 0.3681. Mean $\alpha_{S2}$ stays near 0.30 (0.3042 to 0.3072). At $d = 1$, $\alpha_{S1} > \alpha_{S2}$ for every gate.
- Mean $\alpha_C$ falls from about 0.20 to 0.12–0.16 by gate at $d = 1$, while $\alpha_W$ stays near 0.17–0.21. The human who receives the executor's output loses the most share.
- $\{W, C\}$ is present with mass 0 in every manager-worker system.
- $\{S1, S2\}$ appears with small mass: mean 0.0082, 0.0780, 0.1115, 0.1348, 0.0944. It is largest for COOPTIVE (0.207 at $d = 1$).
- Mean `EMPTY` stays between 0.2946 and 0.3768, mostly from MAJORITY and COOPTIVE (about 0.57–0.82).
- Mean $\mathbb{E}_\pi[\varphi_s]$ falls from 0.1281 to 0 at $d = 1$.

## 3. `verified_agent_handoff`: verification limits AI share but does not keep $\{W, C\}$ at full $d$

- Mean $\alpha_{AI}$ rises from 0.3863 to 0.4732, against 0.5985 for the unverified serial chain. Mean $\alpha_H$ ends at 0.5268, against 0.4015.
- At $d = 1$, $\alpha_{AI}$ is lower and $\alpha_H$ higher than in the serial chain for every gate. Mean $\alpha_{S1}$ falls from 0.2734 to 0.1421, while $\alpha_{S2}$ rises from 0.1129 to 0.3312.
- $\{W, C\}$ still disappears: present with mass 0 for every gate at $d = 1$. At $d = 1$ the dominant complex set is `W+S2+C` for every gate: the humans are grouped with the verified second agent, and `S1` drops out.
- At intermediate $d$, verification keeps more $\{W, C\}$ on average: mean present mass 0.7737 vs 0.5489 at $d = 0.25$. LITERACY is an exception (0.521 vs 0.551).
- Mean strict `TRUE_MACRO` is 1.0000 at $d = 0.75$, and mean $\mathbb{E}_\pi[\Phi]$ peaks at 127.21 at $d = 0.5$.

## 4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs. Largest stationary residual $1.38 \times 10^{-15}$; no non-unique stationary distributions.
- `cm=None` vs `cm=ones`: identical, because PyPhi builds a fully connected matrix when `cm` is omitted for a dense TPM.
- `cm=ones` vs minimal `cm` on all 60 systems: 7 differ, all only in $\mathbb{E}_\pi[\Phi]$:
  - `serial_agent_chain` LITERACY $d = 0.5$: 3.619511 (ones) vs 3.597684 (minimal).
  - `serial_agent_chain` MAJORITY $d = 0$ and `verified_agent_handoff` MAJORITY $d = 0$ (same system): 6.005218 vs 6.009906.
  - `manager_worker_ai_hierarchy` MAJORITY $d = 0$: 64.334445 vs 64.523961; $d = 0.25$: 45.091974 vs 45.155837; $d = 0.5$: 32.134162 vs 32.175814; $d = 0.75$: 21.560205 vs 21.598353.
  - $\varphi_s$, TRUE_MACRO, complex support, dominant complex set and actual-cause shares agree in every case. This is the known Wave 107 issue (declaring cm edges the TPM does not use changes the $\Phi$-structure). No new bug; no new reproducer.
- The minimal cm is not full in all 60 systems.
