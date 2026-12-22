# Findings: Co-evolution and Model Collapse Feedback (Wave 162)

All 90 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $1.75 \times 10^{-15}$, and every system had a unique stationary distribution. Computation took 61.0 s with 6 worker processes. At $x = 0$, `SYNTHETIC_SELF_TRAINING` and `HUMAN_AI_CONVERGENCE_LOOP` are the canonical mediated triad. At $h = 0$, `FRESH_HUMAN_ANCHOR_MIXING` equals `SYNTHETIC_SELF_TRAINING` at $\rho = 0.6$.

All means below are over the 5 gates unless a gate is named.

## Means over the 5 gates

| regime | x | alpha_S | alpha_H | E_pi_phi_s | E_pi_Phi | TRUE_MACRO strict | TRUE_MACRO lenient | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | P(W=C) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SYNTHETIC_SELF_TRAINING | 0.0 | 0.4694 | 0.5306 | 0.0906 | 5.6977 | 0.2845 | 0.3570 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| SYNTHETIC_SELF_TRAINING | 0.2 | 0.5001 | 0.4999 | 0.0921 | 7.0672 | 0.2387 | 0.2387 | 0.4607 | 0.4633 | 0.0000 | 0.0760 | 0.0000 | 0.9050 |
| SYNTHETIC_SELF_TRAINING | 0.4 | 0.5310 | 0.4690 | 0.0793 | 8.9386 | 0.2248 | 0.2248 | 0.4362 | 0.5068 | 0.0000 | 0.0570 | 0.0000 | 0.9050 |
| SYNTHETIC_SELF_TRAINING | 0.6 | 0.5658 | 0.4342 | 0.0574 | 8.8426 | 0.1479 | 0.1479 | 0.2801 | 0.7199 | 0.0000 | 0.0000 | 0.0000 | 0.9050 |
| SYNTHETIC_SELF_TRAINING | 0.8 | 0.6067 | 0.3933 | 0.0186 | 5.1416 | 0.0096 | 0.0096 | 0.0096 | 0.9904 | 0.0000 | 0.0000 | 0.0000 | 0.9050 |
| SYNTHETIC_SELF_TRAINING | 1.0 | 0.6549 | 0.3451 | 0.0000 | 1.1172 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.9050 |
| HUMAN_AI_CONVERGENCE_LOOP | 0.0 | 0.4694 | 0.5306 | 0.0906 | 5.6977 | 0.2845 | 0.3570 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| HUMAN_AI_CONVERGENCE_LOOP | 0.2 | 0.4211 | 0.5789 | 0.0785 | 6.6444 | 0.1302 | 0.1302 | 0.4008 | 0.0121 | 0.0789 | 0.1092 | 0.3990 | 0.8615 |
| HUMAN_AI_CONVERGENCE_LOOP | 0.4 | 0.3857 | 0.6143 | 0.0624 | 10.1733 | 0.0731 | 0.0731 | 0.3637 | 0.0155 | 0.1505 | 0.0731 | 0.3972 | 0.8609 |
| HUMAN_AI_CONVERGENCE_LOOP | 0.6 | 0.3632 | 0.6368 | 0.0481 | 17.2899 | 0.0670 | 0.0670 | 0.4106 | 0.0300 | 0.1121 | 0.0670 | 0.3803 | 0.8731 |
| HUMAN_AI_CONVERGENCE_LOOP | 0.8 | 0.3468 | 0.6532 | 0.0150 | 20.0278 | 0.0434 | 0.0434 | 0.4335 | 0.0450 | 0.0864 | 0.0434 | 0.3918 | 0.8886 |
| HUMAN_AI_CONVERGENCE_LOOP | 1.0 | 0.3333 | 0.6667 | 0.0000 | 28.9432 | 0.1425 | 0.1425 | 0.0000 | 0.0000 | 0.0475 | 0.0950 | 0.8575 | 0.9050 |
| FRESH_HUMAN_ANCHOR_MIXING | 0.0 | 0.5658 | 0.4342 | 0.0574 | 8.8426 | 0.1479 | 0.1479 | 0.2801 | 0.7199 | 0.0000 | 0.0000 | 0.0000 | 0.9050 |
| FRESH_HUMAN_ANCHOR_MIXING | 0.2 | 0.4985 | 0.5015 | 0.0906 | 10.3019 | 0.7251 | 0.7251 | 0.3718 | 0.2405 | 0.3784 | 0.0093 | 0.0000 | 0.8600 |
| FRESH_HUMAN_ANCHOR_MIXING | 0.4 | 0.4473 | 0.5527 | 0.0730 | 15.6814 | 0.1251 | 0.1251 | 0.0793 | 0.1813 | 0.7220 | 0.0174 | 0.0000 | 0.8109 |
| FRESH_HUMAN_ANCHOR_MIXING | 0.6 | 0.3986 | 0.6014 | 0.0712 | 7.5527 | 0.7907 | 0.7907 | 0.2803 | 0.1073 | 0.6124 | 0.0000 | 0.0000 | 0.7488 |
| FRESH_HUMAN_ANCHOR_MIXING | 0.8 | 0.3404 | 0.6596 | 0.0630 | 5.7014 | 0.6183 | 0.6183 | 0.2282 | 0.0250 | 0.7468 | 0.0000 | 0.0000 | 0.6577 |
| FRESH_HUMAN_ANCHOR_MIXING | 1.0 | 0.2734 | 0.7266 | 0.0000 | 5.1185 | 0.0000 | 0.0000 | 0.0000 | 0.2267 | 0.7733 | 0.0000 | 0.0000 | 0.5000 |

## Q1. Does synthetic self-training collapse integration while increasing $\alpha_S$ and detaching $\{S\}$?

**Yes, on all three counts.**

- Mean $\alpha_S$ rises steadily from 0.4694 at $\rho = 0$ to 0.6549 at $\rho = 1$. At $\rho = 1$ every gate gives $\alpha_S = 0.6549$.
- Mean $\mathbb{E}_\pi[\varphi_s]$ falls from 0.0906 to 0.0000, and TRUE_MACRO (strict) falls from 0.2845 to 0.0000.
- The singleton $\{S\}$ becomes the main complex: mean PURE_AI mass is 0.4633 at $\rho = 0.2$ and 1.0000 at $\rho = 1$. At $\rho = 1$ the dominant complex set is `S` for every gate.
- Detachment starts early for AND/OR and MAJ ($\{S\}$ main with mass 0.726 and 0.770 at $\rho = 0.2$) and late for XOR (0.952 only at $\rho = 0.8$). LITERACY detaches fully at $\rho = 0.6$.
- This is hollow co-option: the AI holds more causal share while the system loses integration, because humans keep copying an `S` that no longer depends on them.

## Q2. Does the convergence loop peak TRUE_MACRO at intermediate $\rho$, or drive the triad into MAJ?

**Neither in the strong sense. TRUE_MACRO does not peak at intermediate $\rho$; it falls below the baseline at every $\rho > 0$. Integration collapses as the loop converges, while causal share moves toward the humans.**

- Mean TRUE_MACRO (strict): 0.2845, 0.1302, 0.0731, 0.0670, 0.0434, 0.1425 for $\rho = 0$ to $1$. The only rise is at $\rho = 1$, and it stays below $\rho = 0$.
- Mean $\mathbb{E}_\pi[\varphi_s]$ falls steadily from 0.0906 to 0.0000.
- Mean $\alpha_S$ falls steadily from 0.4694 to 0.3333, and $\alpha_H$ rises to 0.6667. At $\rho = 1$ all three nodes apply MAJ, so each holds one third.
- At $\rho = 1$, mean EMPTY mass is 0.8575 and FULL mass is 0. The joint complex $\{W, C\}$ appears with mass 0.048.

## Q3. What human-grounding threshold $h^*$ restores $\{W, C\}$ and breaks $\{S\}$ detachment?

**$\{W, C\}$ starts to reappear at the first nonzero grid point, $h = 0.2$, and is present in most states from $h = 0.4$. $\{S\}$ stops being the main complex at $h = 0.6$ for AND/OR and MAJ and at $h = 0.8$ for LITERACY, but XOR still has $\{S\}$ as main complex in some states at $h = 0.8$. At $h = 1$ the humans form $\{W, C\}$ in every state, but `S` splits off again and integration is 0.**

| `FRESH_HUMAN_ANCHOR_MIXING` ($\rho = 0.6$) | $h = 0$ | 0.2 | 0.4 | 0.6 | 0.8 | 1.0 |
|---|---|---|---|---|---|---|
| mean mass: $\{W, C\}$ complex present | 0.0000 | 0.5328 | 0.9033 | 0.7197 | 0.7718 | 1.0000 |
| mean mass: $\{S\}$ is main complex | 0.7199 | 0.2405 | 0.1813 | 0.1073 | 0.0250 | 0.2267 |
| mean $\alpha_S$ | 0.5658 | 0.4985 | 0.4473 | 0.3986 | 0.3404 | 0.2734 |
| mean TRUE_MACRO strict | 0.1479 | 0.7251 | 0.1251 | 0.7907 | 0.6183 | 0.0000 |

- $\{W, C\}$ present at $h = 0.2$, by gate: LITERACY 0.140, AND/OR 0.680, XOR 0.226, MAJ 0.939. At $h = 0.4$: 1.000, 0.802, 0.913, 1.000.
- $\{S\}$ main complex at $h = 0.6$: AND/OR 0, MAJ 0, LITERACY 0.247, XOR 0.289. At $h = 0.8$: LITERACY, AND/OR, MAJ 0; XOR 0.125.
- Mean $\alpha_S$ falls steadily with $h$, from 0.5658 to 0.2734, so human grounding lowers the self-trained AI's share.
- TRUE_MACRO is not monotone in $h$: it is high at $h = 0.2$ (0.7251) and $h = 0.6$ (0.7907) but low at $h = 0.4$ (0.1251).
- At $h = 1$, humans copy only each other, so $\{W, C\}$ is present in every state, but the dominant set is `S | W+C` for every gate, $\{S\}$ is the main complex with mean mass 0.2267, and $\mathbb{E}_\pi[\varphi_s] = 0$.

## Q4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs. Largest stationary residual $1.75 \times 10^{-15}$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm` on all 90 systems: 2 differ, both only in $\mathbb{E}_\pi[\Phi]$, and both the MAJ baseline at $x = 0$:
  - `SYNTHETIC_SELF_TRAINING` MAJ $x = 0$: 13.504976 (ones) vs 13.601650 (minimal).
  - `HUMAN_AI_CONVERGENCE_LOOP` MAJ $x = 0$: 13.504976 vs 13.601650.
  - $\varphi_s$, TRUE_MACRO, complex support, dominant complex set and actual-cause shares agree. This is the known Wave 107 issue (declaring cm edges the TPM does not use changes the $\Phi$-structure). No new bug; no new reproducer.
- The large $\mathbb{E}_\pi[\Phi]$ at high $\rho$ in the convergence loop (28.94 at $\rho = 1$) is not used for comparisons.
