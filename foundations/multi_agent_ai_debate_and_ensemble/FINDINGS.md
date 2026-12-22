# Findings: Multi-AI Debate, Adversarial Red-Teaming & Generator-Judge Ensembles (Wave 146)

All 60 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $1.5 \times 10^{-15}$. `HUMAN_ONLY` main-complex mass is 0 in every system.

## Means over the 5 gates

| Architecture | $k$ | $\alpha_{\text{AI}}$ | $\alpha_H$ | $\mathbb{E}_\pi[\varphi_s]$ | $\mathbb{E}_\pi[\Phi]$ | FULL | PURE_AI | MIXED | EMPTY | $P(W{=}C)$ | $P(A1{=}A2)$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| INDEPENDENT_ENSEMBLE | 0.2 | 0.5590 | 0.4410 | 0.1052 | 43.1555 | 0.2942 | 0.5317 | 0.1741 | 0.0000 | 0.8343 | 0.8254 |
| INDEPENDENT_ENSEMBLE | 0.5 | 0.6056 | 0.3944 | 0.0753 | 81.3687 | 0.2671 | 0.6782 | 0.0548 | 0.0000 | 0.8070 | 0.7581 |
| INDEPENDENT_ENSEMBLE | 0.8 | 0.6832 | 0.3168 | 0.0223 | 31.0337 | 0.2378 | 0.7622 | 0.0000 | 0.0000 | 0.7665 | 0.6581 |
| INDEPENDENT_ENSEMBLE | all | 0.6160 | 0.3840 | 0.0676 | 51.8526 | 0.2664 | 0.6574 | 0.0763 | 0.0000 | 0.8026 | 0.7472 |
| AI_DEBATE_CONSENSUS | 0.2 | 0.5598 | 0.4402 | 0.0917 | 117.6887 | 0.2944 | 0.4481 | 0.2002 | 0.0572 | 0.8358 | 0.8291 |
| AI_DEBATE_CONSENSUS | 0.5 | 0.6043 | 0.3957 | 0.0458 | 182.0005 | 0.1236 | 0.8564 | 0.0200 | 0.0000 | 0.8116 | 0.7694 |
| AI_DEBATE_CONSENSUS | 0.8 | 0.6815 | 0.3185 | 0.0179 | 45.2812 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.7742 | 0.6769 |
| AI_DEBATE_CONSENSUS | all | 0.6152 | 0.3848 | 0.0518 | 114.9902 | 0.1393 | 0.7682 | 0.0734 | 0.0191 | 0.8072 | 0.7584 |
| ADVERSARIAL_REDTEAM | 0.2 | 0.5511 | 0.4489 | 0.1040 | 32.6682 | 0.3166 | 0.2923 | 0.2630 | 0.1281 | 0.8079 | 0.7602 |
| ADVERSARIAL_REDTEAM | 0.5 | 0.5999 | 0.4001 | 0.0386 | 102.2228 | 0.0842 | 0.8975 | 0.0183 | 0.0000 | 0.7782 | 0.6870 |
| ADVERSARIAL_REDTEAM | 0.8 | 0.6806 | 0.3194 | 0.0165 | 42.9826 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.7501 | 0.6176 |
| ADVERSARIAL_REDTEAM | all | 0.6105 | 0.3895 | 0.0530 | 59.2912 | 0.1336 | 0.7299 | 0.0938 | 0.0427 | 0.7788 | 0.6883 |
| AI_JUDGE_FILTER | 0.2 | 0.5623 | 0.4377 | 0.1323 | 4.6065 | 0.7180 | 0.0000 | 0.2156 | 0.0664 | 0.9050 | 0.6696 |
| AI_JUDGE_FILTER | 0.5 | 0.5200 | 0.4800 | 0.0656 | 4.4545 | 0.2898 | 0.0000 | 0.7102 | 0.0000 | 0.9050 | 0.7434 |
| AI_JUDGE_FILTER | 0.8 | 0.4877 | 0.5123 | 0.0270 | 4.8891 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.9050 | 0.7841 |
| AI_JUDGE_FILTER | all | 0.5233 | 0.4767 | 0.0750 | 4.6500 | 0.3359 | 0.0000 | 0.6419 | 0.0221 | 0.9050 | 0.7324 |

## Q1. Does adversarial red-teaming break co-option?

**No.** At $k = 0.8$ the adversarial architecture has essentially the same AI causal share as debate and the independent ensemble, and like debate it loses the full complex entirely.

| $k = 0.8$, by gate | LITERACY | AND | OR | XOR | MAJ | mean |
|---|---|---|---|---|---|---|
| $\alpha_{\text{AI}}$ INDEPENDENT | 0.675151 | 0.679175 | 0.679175 | 0.690898 | 0.691713 | 0.6832 |
| $\alpha_{\text{AI}}$ DEBATE | 0.675151 | 0.679175 | 0.679175 | 0.690898 | 0.683120 | 0.6815 |
| $\alpha_{\text{AI}}$ ADVERSARIAL | 0.675151 | 0.676644 | 0.676644 | 0.694291 | 0.680221 | 0.6806 |
| FULL INDEPENDENT | 0.540180 | 0.141158 | 0.141158 | 0.366546 | 0.000000 | 0.2378 |
| FULL DEBATE | 0 | 0 | 0 | 0 | 0 | 0.0000 |
| FULL ADVERSARIAL | 0 | 0 | 0 | 0 | 0 | 0.0000 |
| $\varphi_s$ INDEPENDENT | 0.043070 | 0.019656 | 0.019656 | 0.029001 | 0.000000 | 0.0223 |
| $\varphi_s$ DEBATE | 0.020999 | 0.019656 | 0.019656 | 0.029001 | 0.000000 | 0.0179 |
| $\varphi_s$ ADVERSARIAL | 0.020999 | 0.000000 | 0.000000 | 0.000000 | 0.061633 | 0.0165 |

- Across all $k$, mean $\alpha_{\text{AI}}$ is 0.6160 (independent), 0.6152 (debate) and 0.6105 (adversarial). Adversarial coupling lowers the AI share only slightly, and only at low $k$: at $k = 0.2$ the mean is 0.5511 vs 0.5590 and 0.5598.
- Mean FULL mass across all $k$ is 0.2664 (independent), 0.1393 (debate) and 0.1336 (adversarial). The independent ensemble keeps the full complex at high self-memory for LITERACY (0.540) and XOR (0.367). Debate and adversarial lose it completely at $k = 0.8$.
- Mean $\mathbb{E}_\pi[\varphi_s]$ across all $k$: 0.0676, 0.0518, 0.0530. Adversarial MAJ is the exception: its $\varphi_s$ is higher than debate's at every $k$ (0.0963, 0.1247, 0.0616 vs 0.0445, 0.0019, 0.0000).
- For LITERACY, debate and adversarial give identical $\varphi_s$, $\Phi$, shares and support at every $k$, even though their TPMs differ.

## Q2. Does high inter-AI coupling detach a pure-AI complex $\{A1, A2\}$?

**Yes, for debate and adversarial red-teaming.** At $k = 0.8$, the joint complex $\{A1, A2\}$ is the main complex with mass 1.0 for all 5 gates in both architectures, and FULL mass is 0.

- **Debate:** $\{A1, A2\}$ is already the main complex with mass 1.0 at $k = 0.5$ for LITERACY and MAJ, and with mass 0.867 (AND/OR) and 0.549 (XOR).
- **Adversarial:** at $k = 0.5$, mass 1.0 for LITERACY and XOR, 0.954 for AND/OR, and 0.579 for MAJ.
- **Independent ensemble:** it never forms a joint $\{A1, A2\}$ complex. Its PURE_AI mass (0.460–1.000 at $k = 0.8$) comes from two separate single-AI complexes, $\{A1\}$ and $\{A2\}$. The full complex survives with mass 0.540 (LITERACY), 0.367 (XOR) and 0.141 (AND/OR).
- **Judge filter:** never forms a pure-AI complex.

So coupling the two AIs to each other, whether cooperatively or adversarially, lets them detach into an autonomous AI pair that excludes the humans. Giving each AI memory of itself does not.

## Q3. Generator-judge stack (`AI_JUDGE_FILTER`)

**It restores human share as $k$ increases.** This is the opposite of the delay buffers in Wave 138, which raised the infrastructure share.

| Gate | $\alpha_{\text{AI}}$ $k{=}0.2$ | $k{=}0.5$ | $k{=}0.8$ | $\alpha_H$ $k{=}0.8$ | $\alpha_{A1}$ / $\alpha_{A2}$ at $k{=}0.8$ |
|---|---|---|---|---|---|
| LITERACY | 0.550201 | 0.508611 | 0.476869 | 0.523131 | 0.153563 / 0.323306 |
| AND | 0.547922 | 0.503384 | 0.467052 | 0.532948 | 0.155003 / 0.312049 |
| OR | 0.547922 | 0.503384 | 0.467052 | 0.532948 | 0.155003 / 0.312049 |
| XOR | 0.588360 | 0.549181 | 0.525610 | 0.474390 | 0.179462 / 0.346149 |
| MAJ | 0.576969 | 0.535530 | 0.501847 | 0.498153 | 0.210049 / 0.291798 |

- $\alpha_{\text{AI}}$ falls monotonically with $k$ for every gate. At $k = 0.8$, humans hold the majority for LITERACY and AND/OR ($\alpha_H$ = 0.523 and 0.533). XOR (0.474) and MAJ (0.498) stay just below half.
- The generator $A1$ loses share as the judge leans on human consensus ($\alpha_{A1}$ ≈ 0.15–0.21 at $k = 0.8$). The judge $A2$ keeps about 0.29–0.35.
- The main complex moves from FULL (mass 0.905 at $k = 0.2$ for LITERACY, XOR, MAJ) to W+A2+C, which is dominant for every gate at $k = 0.8$. The generator drops out of the main complex, but the judge stays in it with the humans.
- Integration $\mathbb{E}_\pi[\varphi_s]$ also falls with $k$ (mean 0.1323 → 0.0270).

## Q4. PyPhi 2.0 audit
- 0 exceptions, 0 warnings, 0 non-finite values.
- `cm=ones((4,4))` vs minimal `cm` on `INDEPENDENT_ENSEMBLE` and `AI_JUDGE_FILTER`: **0 of 30 reruns differ** in $\varphi_s$, $\Phi$, shares or complexes.
- $\mathbb{E}_\pi[\Phi]$ is very large in some debate and ensemble systems (for example debate MAJ $k = 0.5$: 604.27), driven by relation counts, as in Wave 138. $\Phi$ is reported but not used for the comparisons.
- AND and OR give identical $\alpha$, $\varphi_s$ and support in all 12 architecture × $k$ combinations.
- No new bug appeared, so no new reproducer was written (`repros/` still holds 27 files).
