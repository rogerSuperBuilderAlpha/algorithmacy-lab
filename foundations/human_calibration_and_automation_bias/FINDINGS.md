# Findings: Human Calibration and Automation Bias (Wave 160)

All 90 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $1.31 \times 10^{-15}$, and every system had a unique stationary distribution. Computation took 77.9 s with 6 worker processes. At $\beta = 0$ all three regimes are the same canonical mediated triad.

All means below are over the 5 gates unless a gate is named.

## Means over the 5 gates

| regime | beta | alpha_S | alpha_H | E_pi_phi_s | E_pi_Phi | TRUE_MACRO strict | TRUE_MACRO lenient | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | P(W=C) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ASYMMETRIC_AUTOMATION_BIAS | 0.0 | 0.4694 | 0.5306 | 0.0906 | 5.6977 | 0.2845 | 0.3570 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| ASYMMETRIC_AUTOMATION_BIAS | 0.2 | 0.4470 | 0.5530 | 0.0922 | 5.1544 | 0.3606 | 0.3606 | 0.2976 | 0.0256 | 0.0000 | 0.2432 | 0.4335 | 0.8570 |
| ASYMMETRIC_AUTOMATION_BIAS | 0.4 | 0.4209 | 0.5791 | 0.0553 | 4.7147 | 0.3900 | 0.3900 | 0.2359 | 0.0300 | 0.0000 | 0.2866 | 0.4476 | 0.8183 |
| ASYMMETRIC_AUTOMATION_BIAS | 0.6 | 0.3923 | 0.6077 | 0.0660 | 4.6916 | 0.5297 | 0.5297 | 0.2586 | 0.0174 | 0.0000 | 0.2712 | 0.4528 | 0.7805 |
| ASYMMETRIC_AUTOMATION_BIAS | 0.8 | 0.3590 | 0.6410 | 0.0904 | 4.5872 | 0.4077 | 0.4077 | 0.3455 | 0.0204 | 0.0000 | 0.1470 | 0.4870 | 0.7413 |
| ASYMMETRIC_AUTOMATION_BIAS | 1.0 | 0.3221 | 0.6779 | 0.0739 | 3.2782 | 0.4053 | 0.4053 | 0.3341 | 0.0234 | 0.0000 | 0.1531 | 0.4893 | 0.7000 |
| CONFIRMATION_BIASED_RELIANCE | 0.0 | 0.4694 | 0.5306 | 0.0906 | 5.6977 | 0.2845 | 0.3570 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| CONFIRMATION_BIASED_RELIANCE | 0.2 | 0.4151 | 0.5849 | 0.0899 | 7.1381 | 0.1373 | 0.1373 | 0.3664 | 0.0000 | 0.5234 | 0.1102 | 0.0000 | 0.8342 |
| CONFIRMATION_BIASED_RELIANCE | 0.4 | 0.3671 | 0.6329 | 0.0648 | 9.2746 | 0.1714 | 0.1714 | 0.2644 | 0.0000 | 0.6994 | 0.0362 | 0.0000 | 0.7885 |
| CONFIRMATION_BIASED_RELIANCE | 0.6 | 0.3176 | 0.6824 | 0.0557 | 8.6730 | 0.0621 | 0.0621 | 0.2448 | 0.0000 | 0.7552 | 0.0000 | 0.0000 | 0.7391 |
| CONFIRMATION_BIASED_RELIANCE | 0.8 | 0.2567 | 0.7433 | 0.0346 | 6.4084 | 0.2917 | 0.2917 | 0.2171 | 0.0000 | 0.7829 | 0.0000 | 0.0000 | 0.6634 |
| CONFIRMATION_BIASED_RELIANCE | 1.0 | 0.1970 | 0.8030 | 0.0000 | 3.6237 | 0.0000 | 0.0000 | 0.0000 | 0.0333 | 0.9667 | 0.0000 | 0.0000 | 0.5000 |
| ALGORITHM_AVERSION_CONTRARIAN | 0.0 | 0.4694 | 0.5306 | 0.0906 | 5.6977 | 0.2845 | 0.3570 | 0.4395 | 0.0000 | 0.0000 | 0.0570 | 0.5035 | 0.9050 |
| ALGORITHM_AVERSION_CONTRARIAN | 0.2 | 0.4592 | 0.5408 | 0.0941 | 4.2367 | 0.2565 | 0.3068 | 0.3012 | 0.0000 | 0.0000 | 0.2125 | 0.4863 | 0.6458 |
| ALGORITHM_AVERSION_CONTRARIAN | 0.4 | 0.4588 | 0.5412 | 0.0415 | 1.6848 | 0.4655 | 0.5297 | 0.2691 | 0.0000 | 0.0000 | 0.2903 | 0.4407 | 0.5162 |
| ALGORITHM_AVERSION_CONTRARIAN | 0.6 | 0.4581 | 0.5419 | 0.0374 | 0.7247 | 0.1935 | 0.2519 | 0.2430 | 0.0000 | 0.0000 | 0.2903 | 0.4667 | 0.5162 |
| ALGORITHM_AVERSION_CONTRARIAN | 0.8 | 0.4564 | 0.5436 | 0.0942 | 2.0749 | 0.1569 | 0.3255 | 0.3181 | 0.0000 | 0.0000 | 0.2125 | 0.4693 | 0.6458 |
| ALGORITHM_AVERSION_CONTRARIAN | 1.0 | 0.4667 | 0.5333 | 0.0931 | 3.0236 | 0.3473 | 0.5413 | 0.4523 | 0.0000 | 0.0000 | 0.0570 | 0.4907 | 0.9050 |

## Q1. Can one skeptical human break co-option or form a human complex $\{W, C\}$?

**No human complex forms. One skeptic lowers the AI's share but does not break co-option, and the share it frees goes mostly to the rubber-stamper `W`.**

- `ASYMMETRIC_AUTOMATION_BIAS`: mean $\alpha_S$ falls from 0.4694 to 0.3221 at $\beta = 1$, and $\alpha_H$ rises from 0.5306 to 0.6779. At $\beta = 1$, $\alpha_S$ is still 0.281–0.384 by gate.
- The joint complex $\{W, C\}$ never appears, and HUMAN_ONLY main-complex mass is 0 in every asymmetric system.
- At $\beta = 1$, the rubber-stamper `W` holds more share than the skeptic `C` for every gate: LITERACY $\alpha_W$ 0.424 vs $\alpha_C$ 0.268; AND/OR 0.451 vs 0.268; XOR 0.360 vs 0.284; MAJ 0.372 vs 0.244. This fits `C` copying `W`, which makes `W` a relay between `S` and `C`.
- Mean TRUE_MACRO rises from 0.2845 to 0.4053 at $\beta = 1$; for LITERACY it is 1.000 for every $\beta \geq 0.2$.

## Q2. Does confirmation-biased reliance protect human agency or freeze the triad into singleton echo chambers?

**Both. It gives humans the most share of the three regimes, and at full bias it splits the triad into singletons.**

- Mean $\alpha_H$ rises from 0.5306 to 0.8030 at $\beta = 1$, and $\alpha_S$ falls to 0.1970 (0.148–0.272 by gate).
- At $\beta = 1$, $\mathbb{E}_\pi[\varphi_s] = 0$ and TRUE_MACRO = 0 for every gate. The dominant complex set is `C | W` for every gate, and every state has only singleton complexes (mass > 0.999). HUMAN_ONLY main-complex mass is 0.9667.
- At $\beta = 1$, humans never depend on `S`: a human keeps its own state when `S` disagrees, and when `S` agrees the human's next state equals its own current state.
- For $0 < \beta < 1$ the singletons `C | W` already dominate for AND/OR and MAJ (HUMAN_ONLY mass 0.79–1.0).

## Q3. Does mid-range reactance collapse integration, and does full contrarianism restore it?

**Partly. Mid-range reactance lowers $\varphi_s$, and full contrarianism brings back $\alpha_S$ and mean $\varphi_s$, but the TRUE_MACRO part of the claim does not hold cleanly.**

| `ALGORITHM_AVERSION_CONTRARIAN` mean | $\beta = 0$ | 0.2 | 0.4 | 0.6 | 0.8 | 1.0 |
|---|---|---|---|---|---|---|
| $\alpha_S$ | 0.4694 | 0.4592 | 0.4588 | 0.4581 | 0.4564 | 0.4667 |
| $\mathbb{E}_\pi[\varphi_s]$ | 0.0906 | 0.0941 | 0.0415 | 0.0374 | 0.0942 | 0.0931 |
| TRUE_MACRO strict | 0.2845 | 0.2565 | 0.4655 | 0.1935 | 0.1569 | 0.3473 |
| TRUE_MACRO lenient | 0.3570 | 0.3068 | 0.5297 | 0.2519 | 0.3255 | 0.5413 |

- $\alpha_S$ stays above 0.45 at every $\beta$, and at $\beta = 1$ it is 0.4667, close to the baseline 0.4694. Systematically opposing `S` does not reduce `S`'s causal share.
- Mean $\mathbb{E}_\pi[\varphi_s]$ drops to 0.0415 at $\beta = 0.4$ and 0.0374 at $\beta = 0.6$, and returns to 0.0931 at $\beta = 1$.
- TRUE_MACRO does not collapse at mid-range: strict TRUE_MACRO is 0.4655 at $\beta = 0.4$, higher than at $\beta = 0$ or $\beta = 1$. At $\beta = 0.6$ it is 0.1935.
- At $\beta = 1$, strict TRUE_MACRO is 0.3473, above the baseline 0.2845, but this is not a return to the baseline for every gate: LITERACY (0.095) and XOR (0.905) match their $\beta = 0$ values, AND/OR rise to 0.321, and MAJ stays at 0.095 with $\mathbb{E}_\pi[\varphi_s] = 0$.
- For LITERACY and XOR, $\alpha_S$ and $\varphi_s$ at $\beta$ equal those at $1 - \beta$, but TRUE_MACRO does not always match (LITERACY: 0.7419 at $\beta = 0.4$ vs 0.4838 at $\beta = 0.6$).

## Q4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs. Largest stationary residual $1.31 \times 10^{-15}$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm` on all 90 systems: 12 differ, all only in $\mathbb{E}_\pi[\Phi]$:
  - MAJ $\beta = 0$ (the baseline, in all 3 regimes): 13.504976 (ones) vs 13.601650 (minimal).
  - `ASYMMETRIC_AUTOMATION_BIAS` MAJ $\beta = 1.0$: 7.907360 vs 7.929469.
  - `CONFIRMATION_BIASED_RELIANCE` XOR $\beta = 0.2, 0.4, 0.6, 0.8$: 4.915743 vs 4.840234; 6.974959 vs 6.859245; 6.917155 vs 6.832070; 4.313856 vs 4.280820.
  - `ALGORITHM_AVERSION_CONTRARIAN` MAJ $\beta = 0.2, 0.4, 0.8, 1.0$: 10.434220 vs 10.846592; 4.304296 vs 4.658840; 2.249291 vs 2.184358; 3.219157 vs 3.200697.
  - $\varphi_s$, TRUE_MACRO, complex support, dominant complex set and actual-cause shares agree in every case. This is the known Wave 107 issue (declaring cm edges the TPM does not use changes the $\Phi$-structure). No new bug; no new reproducer.
