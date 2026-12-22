# Findings: Algorithmic Abstention and Confidence Gating (Wave 157)

All 90 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $1.33 \times 10^{-15}$, and every system had a unique stationary distribution. Computation took 83.8 s with 6 worker processes. At $a = 0$ all three regimes are the same base triad.

All means below are over the 5 gates unless a gate is named.

## Means over the 5 gates

| Regime | $a$ | $\alpha_S$ | $\alpha_H$ | $\mathbb{E}_\pi[\varphi_s]$ | $\mathbb{E}_\pi[\Phi]$ | TRUE_MACRO strict | TRUE_MACRO lenient | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | $P(W{=}C)$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DISAGREEMENT_ABSTENTION_HANDOFF | 0.0 | 0.4694 | 0.5306 | 0.0906 | 5.6977 | 0.2845 | 0.3570 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| DISAGREEMENT_ABSTENTION_HANDOFF | 0.2 | 0.4305 | 0.5695 | 0.1102 | 6.0542 | 0.6624 | 0.6624 | 0.7519 | 0.0227 | 0.1862 | 0.0392 | 0.0000 | 0.8866 |
| DISAGREEMENT_ABSTENTION_HANDOFF | 0.4 | 0.3975 | 0.6025 | 0.1326 | 6.9619 | 0.6432 | 0.6432 | 0.7335 | 0.0281 | 0.1882 | 0.0503 | 0.0000 | 0.8595 |
| DISAGREEMENT_ABSTENTION_HANDOFF | 0.6 | 0.3680 | 0.6320 | 0.1430 | 8.3702 | 0.5174 | 0.5174 | 0.6657 | 0.0370 | 0.2761 | 0.0212 | 0.0000 | 0.8152 |
| DISAGREEMENT_ABSTENTION_HANDOFF | 0.8 | 0.3375 | 0.6625 | 0.1311 | 8.4175 | 0.2461 | 0.2461 | 0.5794 | 0.0540 | 0.3666 | 0.0000 | 0.0000 | 0.7301 |
| DISAGREEMENT_ABSTENTION_HANDOFF | 1.0 | 0.2934 | 0.7066 | 0.0833 | 7.3770 | 0.0368 | 0.0368 | 0.3669 | 0.1000 | 0.5331 | 0.0000 | 0.0000 | 0.5000 |
| AGREEMENT_ABSTENTION_TIEBREAKER | 0.0 | 0.4694 | 0.5306 | 0.0906 | 5.6977 | 0.2845 | 0.3570 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| AGREEMENT_ABSTENTION_TIEBREAKER | 0.2 | 0.4142 | 0.5858 | 0.0833 | 6.0320 | 0.1136 | 0.1136 | 0.4127 | 0.0121 | 0.0768 | 0.0857 | 0.4127 | 0.8575 |
| AGREEMENT_ABSTENTION_TIEBREAKER | 0.4 | 0.3704 | 0.6296 | 0.0603 | 8.2094 | 0.0865 | 0.0865 | 0.3058 | 0.0121 | 0.1612 | 0.0865 | 0.4343 | 0.8486 |
| AGREEMENT_ABSTENTION_TIEBREAKER | 0.6 | 0.3394 | 0.6606 | 0.0595 | 15.7567 | 0.0489 | 0.0489 | 0.3097 | 0.0116 | 0.2073 | 0.0435 | 0.4278 | 0.8581 |
| AGREEMENT_ABSTENTION_TIEBREAKER | 0.8 | 0.3152 | 0.6848 | 0.0490 | 20.7915 | 0.0870 | 0.0870 | 0.3581 | 0.0108 | 0.1426 | 0.0703 | 0.4183 | 0.8785 |
| AGREEMENT_ABSTENTION_TIEBREAKER | 1.0 | 0.2943 | 0.7057 | 0.0000 | 22.9309 | 0.1226 | 0.1226 | 0.0000 | 0.0000 | 0.1200 | 0.0760 | 0.8040 | 0.9050 |
| UNCERTAIN_COIN_HEDGING | 0.0 | 0.4694 | 0.5306 | 0.0906 | 5.6977 | 0.2845 | 0.3570 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| UNCERTAIN_COIN_HEDGING | 0.2 | 0.4681 | 0.5319 | 0.1085 | 4.7766 | 0.2380 | 0.2380 | 0.9050 | 0.0190 | 0.0000 | 0.0380 | 0.0380 | 0.9050 |
| UNCERTAIN_COIN_HEDGING | 0.4 | 0.4667 | 0.5333 | 0.1278 | 4.3034 | 0.2431 | 0.2431 | 0.9050 | 0.0000 | 0.0000 | 0.0570 | 0.0380 | 0.9050 |
| UNCERTAIN_COIN_HEDGING | 0.6 | 0.4652 | 0.5348 | 0.1478 | 4.0406 | 0.2414 | 0.2414 | 0.9050 | 0.0000 | 0.0000 | 0.0570 | 0.0380 | 0.9050 |
| UNCERTAIN_COIN_HEDGING | 0.8 | 0.4636 | 0.5364 | 0.1587 | 3.8150 | 0.2570 | 0.2570 | 0.9050 | 0.0000 | 0.0000 | 0.0570 | 0.0380 | 0.9050 |
| UNCERTAIN_COIN_HEDGING | 1.0 | 0.4620 | 0.5380 | 0.1584 | 3.6945 | 0.2570 | 0.2570 | 0.9050 | 0.0000 | 0.0000 | 0.0000 | 0.0950 | 0.9050 |

## Q1. Does disagreement handoff break algorithmic co-option and restore $\alpha_H$?

**It restores human share, but it does not remove `S`, and full handoff breaks integration.**

- Mean $\alpha_S$ falls steadily from 0.4694 at $a = 0$ to 0.2934 at $a = 1$, and $\alpha_H$ rises from 0.5306 to 0.7066. At $a = 1$, $\alpha_S$ is 0.273–0.333 by gate (LITERACY 0.280, AND/OR 0.273, XOR 0.308, MAJ 0.333).
- So `S` still holds about 0.29 of causal share through the consensus states, where humans keep following it. It no longer dominates, but it is not removed.
- Integration is non-monotone. Mean TRUE_MACRO (strict) rises from 0.2845 at $a = 0$ to 0.6624 at $a = 0.2$, stays high at $a = 0.4$ (0.6432), then falls to 0.0368 at $a = 1$. Mean $\mathbb{E}_\pi[\varphi_s]$ peaks at 0.1430 ($a = 0.6$) and ends at 0.0833.
- At $a = 1$, mean FULL mass is 0.3669 and HUMAN_ONLY mass is 0.5331; human agreement $P(W{=}C)$ falls from 0.905 to 0.500. A moderate handoff rate ($a \approx 0.2$–$0.4$) gives humans more share while keeping the triad integrated; full handoff gives the humans the most share but loses the macro structure.

## Q2. Does the tie-breaker AI keep $\alpha_S$ low, or concentrate causal power in `S`?

**It keeps $\alpha_S$ low. Intervening only on disagreement does not concentrate causal power in `S`, but it collapses integration.**

- Mean $\alpha_S$ falls from 0.4694 to 0.2943 at $a = 1$, almost the same as the handoff (0.2934); per gate the two differ by less than 0.005 at $a = 1$.
- At $a = 1$, $\mathbb{E}_\pi[\varphi_s] = 0$ for every gate and FULL mass is 0. Mean EMPTY mass is 0.8040. When humans agree they ignore `S` and hold their own state, so the full system is reducible.
- Mean TRUE_MACRO stays low throughout (0.05–0.12 for $a \geq 0.2$).
- The large $\mathbb{E}_\pi[\Phi]$ at high $a$ (22.93 at $a = 1$) is not used for comparisons (see audit).

## Q3. How does coin hedging compare with true handoff?

**Hedging does not restore human share. It keeps `S` in control while keeping the full complex.**

| $a = 1$, mean over gates | handoff | hedging | hedging − handoff |
|---|---|---|---|
| $\alpha_S$ | 0.2934 | 0.4620 | +0.1686 |
| $\mathbb{E}_\pi[\varphi_s]$ | 0.0833 | 0.1584 | +0.0751 |
| TRUE_MACRO strict | 0.0368 | 0.2570 | +0.2202 |
| FULL | 0.3669 | 0.9050 | +0.5381 |

- Mean $\alpha_S$ under hedging barely moves: 0.4694 at $a = 0$ to 0.4620 at $a = 1$. Handoff is higher than hedging in $\alpha_S$ at every $a > 0$ for every gate.
- LITERACY: hedging changes nothing at any $a$, because LITERACY already outputs 0.5 when $W \neq C$.
- AND/OR/MAJ: hedging raises $\mathbb{E}_\pi[\varphi_s]$ (MAJ 0.0555 $\to$ 0.1672; AND/OR 0.0148 $\to$ 0.1672) and makes the full complex dominant (FULL 0.905 for $a \geq 0.2$).
- XOR: hedging lowers $\mathbb{E}_\pi[\varphi_s]$ from 0.2009 to 0.1232 at $a = 1$, while TRUE_MACRO stays 0.905.

## Q4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs. Largest stationary residual $1.33 \times 10^{-15}$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm` on all 90 systems: 8 differ, all only in $\mathbb{E}_\pi[\Phi]$:
  - MAJ $a = 0$ (the baseline, in all 3 regimes): 13.504976 (ones) vs 13.601650 (minimal).
  - `AGREEMENT_ABSTENTION_TIEBREAKER` OR $a = 1.0$: 20.539598 vs 20.485870.
  - `AGREEMENT_ABSTENTION_TIEBREAKER` XOR $a = 0.2, 0.4, 0.6, 0.8$: 4.676475 vs 4.578230; 8.787056 vs 8.621973; 17.793223 vs 17.598984; 23.438166 vs 23.266035.
  - $\varphi_s$, TRUE_MACRO, complex support, dominant complex set and actual-cause shares agree in every case. This is the known Wave 107 issue (declaring cm edges the TPM does not use changes the $\Phi$-structure). No new bug; no new reproducer.
- The minimal cm is full in only 10 of 90 systems: MAJ under handoff and under the tie-breaker, at all 5 values of $a$ above 0. In the other 80, at least one declared edge is unused.
