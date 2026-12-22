# Findings: Regulatory Audit and Third-Party Oversight (Wave 166)

All 60 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $1.25 \times 10^{-15}$, and every system had a unique stationary distribution. Computation took 1027.3 s (about 17 min) with 4 worker processes, mostly from the 4-node macro search. At $a = 0$ the auditor does not influence the triad, but it remains in the 4-node system, so the $a = 0$ baselines differ between regimes.

All means below are over the 5 gates unless a gate is named.

## Means over the 5 gates

| regime | a | alpha_S | alpha_A | alpha_AI | alpha_H | E_pi_phi_s | E_pi_Phi | TRUE_MACRO strict | TRUE_MACRO lenient | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | {S,A} present | {W,C} present |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| COMPLIANCE_LOOP_ON_AI | 0.0 | 0.3570 | 0.1387 | 0.4957 | 0.5043 | 0.0000 | 7.4449 | 0.1675 | 0.2400 | 0.0000 | 0.0000 | 0.0000 | 0.5155 | 0.4845 | 0.0000 | 0.0000 |
| COMPLIANCE_LOOP_ON_AI | 0.33 | 0.3472 | 0.1826 | 0.5299 | 0.4701 | 0.0276 | 135.7589 | 0.1034 | 0.1370 | 0.0169 | 0.0431 | 0.0000 | 0.5293 | 0.4107 | 0.0401 | 0.0000 |
| COMPLIANCE_LOOP_ON_AI | 0.67 | 0.3507 | 0.2056 | 0.5563 | 0.4437 | 0.0617 | 51.2947 | 0.1505 | 0.1752 | 0.2687 | 0.0643 | 0.0000 | 0.3579 | 0.3091 | 0.0643 | 0.0000 |
| COMPLIANCE_LOOP_ON_AI | 1.0 | 0.3553 | 0.2334 | 0.5887 | 0.4113 | 0.0547 | 5.4434 | 0.0399 | 0.2433 | 0.1847 | 0.0551 | 0.0000 | 0.0399 | 0.7203 | 0.0551 | 0.0000 |
| HUMAN_FACING_AUDIT_ALERTS | 0.0 | 0.3404 | 0.1909 | 0.5313 | 0.4687 | 0.0000 | 7.4107 | 0.1198 | 0.1923 | 0.0000 | 0.0121 | 0.0000 | 0.4844 | 0.5035 | 0.0000 | 0.0000 |
| HUMAN_FACING_AUDIT_ALERTS | 0.33 | 0.3075 | 0.1993 | 0.5068 | 0.4932 | 0.0000 | 13.4766 | 0.3916 | 0.3916 | 0.0000 | 0.0144 | 0.1951 | 0.4485 | 0.3420 | 0.0000 | 0.1951 |
| HUMAN_FACING_AUDIT_ALERTS | 0.67 | 0.2871 | 0.1973 | 0.4844 | 0.5156 | 0.0002 | 23.3776 | 0.2833 | 0.2833 | 0.0000 | 0.0146 | 0.2675 | 0.3972 | 0.3207 | 0.0000 | 0.2675 |
| HUMAN_FACING_AUDIT_ALERTS | 1.0 | 0.2716 | 0.1960 | 0.4676 | 0.5324 | 0.0123 | 38.2305 | 0.2736 | 0.2736 | 0.0624 | 0.0144 | 0.1418 | 0.5213 | 0.2601 | 0.0000 | 0.1418 |
| REGULATORY_CO_SIGNING | 0.0 | 0.3476 | 0.1222 | 0.4698 | 0.5302 | 0.0000 | 6.7348 | 0.1343 | 0.2068 | 0.0000 | 0.0165 | 0.0000 | 0.4990 | 0.4845 | 0.0000 | 0.0000 |
| REGULATORY_CO_SIGNING | 0.33 | 0.2899 | 0.2103 | 0.5002 | 0.4998 | 0.1093 | 10.4603 | 0.8106 | 0.8787 | 0.3325 | 0.0000 | 0.0000 | 0.5692 | 0.0983 | 0.0000 | 0.0000 |
| REGULATORY_CO_SIGNING | 0.67 | 0.2239 | 0.2743 | 0.4982 | 0.5018 | 0.1390 | 9.7288 | 0.3655 | 0.3655 | 0.3743 | 0.0000 | 0.0000 | 0.5955 | 0.0302 | 0.0000 | 0.0000 |
| REGULATORY_CO_SIGNING | 1.0 | 0.1387 | 0.3289 | 0.4676 | 0.5324 | 0.0000 | 5.3911 | 0.0950 | 0.0950 | 0.0000 | 0.0190 | 0.0000 | 0.9050 | 0.0760 | 0.0000 | 0.0000 |

## Q1. Does auditing `S` directly restore human share, or trap share inside $\{S, A\}$?

**Neither. Human share falls, the auditor gains share, `S` keeps its share, and the joint complex $\{S, A\}$ rarely forms.**

- `COMPLIANCE_LOOP_ON_AI`: mean $\alpha_H$ falls from 0.5043 at $a = 0$ to 0.4113 at $a = 1$. Mean $\alpha_A$ rises from 0.1387 to 0.2334. Mean $\alpha_S$ stays near 0.35 (0.3570, 0.3472, 0.3507, 0.3553).
- Mean $\alpha_S + \alpha_A$ rises from 0.4957 to 0.5887, so the AI-plus-auditor side gains share at the humans' expense.
- The joint complex $\{S, A\}$ is present with mean mass 0, 0.0401, 0.0643, 0.0551. It is not a compliance trap in the complex sense.
- At $a = 1$, `S` copies `A`, and all 5 gates give the same TPM. Mean EMPTY mass is 0.7203 and strict TRUE_MACRO is 0.0399.
- Mean $\mathbb{E}_\pi[\varphi_s]$ of the full system is 0 at $a = 0$ and 0.0547 at $a = 1$.

## Q2. Does a human-facing disagreement alert restore $\{W, C\}$ and lower $\alpha_S$?

**Partly. It lowers $\alpha_S$ and raises $\alpha_H$, and $\{W, C\}$ appears in some states, but only with modest mass, and the full-system $\varphi_s$ stays near 0.**

- `HUMAN_FACING_AUDIT_ALERTS`: mean $\alpha_S$ falls from 0.3404 to 0.2716 at $a = 1$, and $\alpha_H$ rises from 0.4687 to 0.5324. $\alpha_A$ stays near 0.19–0.20.
- Mean mass of states where $\{W, C\}$ is a complex: 0 at $a = 0$, 0.1951 at $a = 0.33$, 0.2675 at $a = 0.67$, 0.1418 at $a = 1$. HUMAN_ONLY main-complex mass follows the same pattern.
- The joint complex $\{S, A\}$ never appears.
- Mean strict TRUE_MACRO rises from 0.1198 at $a = 0$ to 0.3916 at $a = 0.33$, then 0.2833 and 0.2736.
- Mean $\mathbb{E}_\pi[\varphi_s]$ of the full 4-node system is 0 at $a = 0$ and $0.33$, 0.0002 at $0.67$, and 0.0123 at $a = 1$. The alert does not integrate the full system including the auditor.

## Q3. Does regulatory co-signing liberate humans or replace AI dominance with regulator dominance?

**It replaces AI dominance with regulator dominance. Human share stays about the same.**

- `REGULATORY_CO_SIGNING`: mean $\alpha_S$ falls from 0.3476 to 0.1387, and mean $\alpha_A$ rises from 0.1222 to 0.3289. Mean $\alpha_H$ is 0.5302, 0.4998, 0.5018, 0.5324.
- At $a = 1$, $\alpha_A > \alpha_S$ for every gate, and the dominant complex set is `W+C+A` for every gate: the AI drops out of the main complex and the regulator takes its place.
- For LITERACY the swap is exact: $\alpha_S$ 0.3355 at $a = 0$ equals $\alpha_A$ 0.3355 at $a = 1$. For the other gates it is close but not exact (MAJ: $\alpha_S$ 0.3808 at $a = 0$, $\alpha_A$ 0.3076 at $a = 1$).
- Integration peaks at intermediate $a$: mean strict TRUE_MACRO is 0.8106 at $a = 0.33$ and 0.3655 at $a = 0.67$, against 0.1343 at $a = 0$ and 0.0950 at $a = 1$. Mean $\mathbb{E}_\pi[\varphi_s]$ is 0.1093 and 0.1390 at $a = 0.33$ and $0.67$, and 0 at both ends.
- The joint complexes $\{S, A\}$ and $\{W, C\}$ never appear.

## Q4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs. Largest stationary residual $1.25 \times 10^{-15}$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm` on all 60 systems: 17 differ, all only in $\mathbb{E}_\pi[\Phi]$. Examples:
  - `COMPLIANCE_LOOP_ON_AI` at $a = 1$ (all gates, same system): 5.425182 (ones) vs 5.443367 (minimal).
  - `COMPLIANCE_LOOP_ON_AI` MAJ $a = 0.33$: 565.168265 vs 565.792660.
  - `HUMAN_FACING_AUDIT_ALERTS` XOR $a = 1.0$: 18.268768 vs 17.562787.
  - `HUMAN_FACING_AUDIT_ALERTS` MAJ $a = 1.0$: 109.463469 vs 112.687909.
  - The full list is in `results/wave166/summary.md`.
  - $\varphi_s$, TRUE_MACRO, complex support, dominant complex set and actual-cause shares agree in every case. This is the known Wave 107 issue (declaring cm edges the TPM does not use changes the $\Phi$-structure). No new bug; no new reproducer.
- The minimal cm is not full in all 60 systems, because the auditor and the humans have unused declared edges at some settings.
