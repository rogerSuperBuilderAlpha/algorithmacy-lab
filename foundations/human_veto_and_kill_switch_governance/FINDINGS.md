# Findings: Human Veto and Kill-Switch Governance (Wave 165)

All 90 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $1.31 \times 10^{-15}$, and every system had a unique stationary distribution. Computation took 133.9 s with 4 worker processes. At $v = 0$ all three regimes are the canonical mediated triad.

All means below are over the 5 gates unless a gate is named.

## Means over the 5 gates

| regime | v | alpha_S | alpha_H | E_pi_phi_s | E_pi_Phi | TRUE_MACRO strict | TRUE_MACRO lenient | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | P(W=C) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNILATERAL_HUMAN_VETO | 0.0 | 0.4694 | 0.5306 | 0.0906 | 5.6977 | 0.2845 | 0.3570 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| UNILATERAL_HUMAN_VETO | 0.2 | 0.4310 | 0.5690 | 0.0901 | 5.4642 | 0.3577 | 0.3577 | 0.3070 | 0.0067 | 0.4681 | 0.2182 | 0.0000 | 0.8505 |
| UNILATERAL_HUMAN_VETO | 0.4 | 0.3935 | 0.6065 | 0.0618 | 5.6345 | 0.4866 | 0.4866 | 0.2715 | 0.0071 | 0.5376 | 0.1838 | 0.0000 | 0.8240 |
| UNILATERAL_HUMAN_VETO | 0.6 | 0.3568 | 0.6432 | 0.0473 | 7.2106 | 0.4344 | 0.4344 | 0.2020 | 0.0070 | 0.6067 | 0.1843 | 0.0000 | 0.8101 |
| UNILATERAL_HUMAN_VETO | 0.8 | 0.3176 | 0.6824 | 0.0240 | 6.6442 | 0.4412 | 0.4412 | 0.0584 | 0.0032 | 0.5809 | 0.3575 | 0.0000 | 0.7985 |
| UNILATERAL_HUMAN_VETO | 1.0 | 0.2807 | 0.7193 | 0.0000 | 6.7112 | 0.1279 | 0.1279 | 0.0000 | 0.0039 | 0.6584 | 0.3377 | 0.0000 | 0.7565 |
| DUAL_HUMAN_SIGN_OFF | 0.0 | 0.4694 | 0.5306 | 0.0906 | 5.6977 | 0.2845 | 0.3570 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| DUAL_HUMAN_SIGN_OFF | 0.2 | 0.4305 | 0.5695 | 0.1049 | 6.0542 | 0.5577 | 0.5577 | 0.5648 | 0.0000 | 0.3608 | 0.0744 | 0.0000 | 0.8866 |
| DUAL_HUMAN_SIGN_OFF | 0.4 | 0.3975 | 0.6025 | 0.1101 | 6.9619 | 0.4885 | 0.4885 | 0.5435 | 0.0000 | 0.3602 | 0.0963 | 0.0000 | 0.8595 |
| DUAL_HUMAN_SIGN_OFF | 0.6 | 0.3680 | 0.6320 | 0.1036 | 8.3702 | 0.3309 | 0.3309 | 0.4437 | 0.0000 | 0.5245 | 0.0318 | 0.0000 | 0.8152 |
| DUAL_HUMAN_SIGN_OFF | 0.8 | 0.3375 | 0.6625 | 0.0927 | 8.4175 | 0.4144 | 0.4144 | 0.3978 | 0.0000 | 0.6022 | 0.0000 | 0.0000 | 0.7301 |
| DUAL_HUMAN_SIGN_OFF | 1.0 | 0.2934 | 0.7066 | 0.0703 | 7.3770 | 0.1228 | 0.1228 | 0.3076 | 0.0500 | 0.6424 | 0.0000 | 0.0000 | 0.5000 |
| EMERGENCY_KILL_SWITCH_FALLBACK | 0.0 | 0.4694 | 0.5306 | 0.0906 | 5.6977 | 0.2845 | 0.3570 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| EMERGENCY_KILL_SWITCH_FALLBACK | 0.2 | 0.4142 | 0.5858 | 0.0833 | 6.0320 | 0.1136 | 0.1136 | 0.4127 | 0.0121 | 0.0768 | 0.0857 | 0.4127 | 0.8575 |
| EMERGENCY_KILL_SWITCH_FALLBACK | 0.4 | 0.3704 | 0.6296 | 0.0603 | 8.2094 | 0.0865 | 0.0865 | 0.3058 | 0.0121 | 0.1612 | 0.0865 | 0.4343 | 0.8486 |
| EMERGENCY_KILL_SWITCH_FALLBACK | 0.6 | 0.3394 | 0.6606 | 0.0595 | 15.7567 | 0.0489 | 0.0489 | 0.3097 | 0.0116 | 0.2073 | 0.0435 | 0.4278 | 0.8581 |
| EMERGENCY_KILL_SWITCH_FALLBACK | 0.8 | 0.3152 | 0.6848 | 0.0490 | 20.7915 | 0.0870 | 0.0870 | 0.3581 | 0.0108 | 0.1426 | 0.0703 | 0.4183 | 0.8785 |
| EMERGENCY_KILL_SWITCH_FALLBACK | 1.0 | 0.2943 | 0.7057 | 0.0000 | 22.9309 | 0.1226 | 0.1226 | 0.0000 | 0.0000 | 0.1200 | 0.0760 | 0.8040 | 0.9050 |

## Q1. Does a unilateral veto restore balanced human agency, or create a `W`-dominated hierarchy?

**It creates a `W`-dominated hierarchy. It does not restore balanced human agency, and the joint human complex $\{W, C\}$ never appears.**

| `UNILATERAL_HUMAN_VETO` mean | $v = 0$ | 0.2 | 0.4 | 0.6 | 0.8 | 1.0 |
|---|---|---|---|---|---|---|
| $\alpha_W$ | 0.2653 | 0.3149 | 0.3635 | 0.4050 | 0.4445 | 0.4758 |
| $\alpha_C$ | 0.2653 | 0.2541 | 0.2430 | 0.2382 | 0.2379 | 0.2436 |
| $\alpha_S$ | 0.4694 | 0.4310 | 0.3935 | 0.3568 | 0.3176 | 0.2807 |
| $\{W\}$ is main complex | 0.0000 | 0.4614 | 0.5305 | 0.5997 | 0.5777 | 0.6545 |

- At $v = 1$, `W` holds more share than `S` and than `C` for every gate. For example, LITERACY: $\alpha_W$ 0.488, $\alpha_C$ 0.258, $\alpha_S$ 0.254. AND: 0.505, 0.247, 0.247. MAJ: 0.432, 0.234, 0.334.
- `C`'s share falls slightly and stays near 0.24, so the human gain goes to the veto holder `W`.
- The joint complex $\{W, C\}$ is present with mass 0 in every unilateral-veto system.
- Mean $\mathbb{E}_\pi[\varphi_s]$ falls to 0 at $v = 1$, and FULL mass falls to 0. Mean TRUE_MACRO rises from 0.2845 to about 0.44–0.49 for $v = 0.4$–$0.8$, then falls to 0.1279 at $v = 1$.
- The claim that `S` stays dominant on approved states is not supported by the share data: mean $\alpha_S$ falls below both $\alpha_W$ and $\alpha_H$ as $v$ grows.

## Q2. Does dual human sign-off restore $\{W, C\}$ and lower $\alpha_S$, or freeze the triad into singletons?

**It lowers $\alpha_S$ and raises human share symmetrically, but it rarely restores the joint complex $\{W, C\}$. It does not freeze the triad into EMPTY states.**

- Mean $\alpha_S$ falls from 0.4694 to 0.2934 at $v = 1$, and $\alpha_H$ rises to 0.7066, split equally between `W` and `C` (0.3533 each).
- Mean mass of states where $\{W, C\}$ is a complex: 0 for $v \leq 0.4$, then 0.0725, 0.0656, 0.0568 for $v = 0.6, 0.8, 1.0$.
- HUMAN_ONLY main-complex mass rises to 0.6424 at $v = 1$. For AND/OR and MAJ the dominant set is often the split `C | W` (mean split-main mass 0.27–0.32 for $v = 0.2$–$0.8$). LITERACY and XOR keep `W+S+C` as the dominant set.
- EMPTY mass is 0 for every sign-off system with $v > 0$.
- Mean $\mathbb{E}_\pi[\varphi_s]$ stays between 0.0703 and 0.1101, and TRUE_MACRO peaks at 0.5577 at $v = 0.2$ before falling to 0.1228 at $v = 1$.

## Q3. Can the kill switch reduce $\alpha_S$ and restore $\{W, C\}$ without collapsing integration?

**No. It lowers $\alpha_S$, but it does not restore $\{W, C\}$, and integration collapses at full strength.**

- Mean $\alpha_S$ falls from 0.4694 to 0.2943 at $v = 1$.
- Mean mass of states where $\{W, C\}$ is a complex is 0 for $v \leq 0.6$, 0.0125 at $v = 0.8$ and 0.0466 at $v = 1$.
- Mean $\mathbb{E}_\pi[\varphi_s]$ falls from 0.0906 to 0 at $v = 1$. Mean TRUE_MACRO falls from 0.2845 to between 0.05 and 0.12 for $v \geq 0.2$.
- At $v = 1$, mean EMPTY mass is 0.8040 and FULL mass is 0.
- This regime is identical, TPM for TPM, to Wave 157's `AGREEMENT_ABSTENTION_TIEBREAKER`: when $W = C$ and $S = W$, following `S` and copying the other human give the same next state, so the two rules coincide.

## Q4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs. Largest stationary residual $1.31 \times 10^{-15}$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm` on all 90 systems: 11 differ, all only in $\mathbb{E}_\pi[\Phi]$:
  - MAJ $v = 0$ (the baseline, in all 3 regimes): 13.504976 (ones) vs 13.601650 (minimal).
  - `UNILATERAL_HUMAN_VETO` OR $v = 1.0$: 3.972654 vs 3.954512; XOR $v = 1.0$: 4.055208 vs 4.043146; MAJ $v = 1.0$: 13.861111 vs 13.885259.
  - `EMERGENCY_KILL_SWITCH_FALLBACK` OR $v = 1.0$: 20.539598 vs 20.485870; XOR $v = 0.2, 0.4, 0.6, 0.8$: 4.676475 vs 4.578230; 8.787056 vs 8.621973; 17.793223 vs 17.598984; 23.438166 vs 23.266035.
  - $\varphi_s$, TRUE_MACRO, complex support, dominant complex set and actual-cause shares agree in every case. This is the known Wave 107 issue (declaring cm edges the TPM does not use changes the $\Phi$-structure). No new bug; no new reproducer.
