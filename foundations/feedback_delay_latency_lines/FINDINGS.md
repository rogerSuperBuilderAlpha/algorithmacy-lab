# Findings: Feedback Delay Lines, Clock-Speed Mismatch & Cooling-Off Buffers (Wave 138)

All 60 systems and 5 no-buffer references ran with 0 errors, 0 warnings and 0 non-finite values. The largest stationary residual was $1.8 \times 10^{-15}$. Full $\Phi$ was computed for the five-node systems too (maximum 0.81 s per state).

## Means over the 5 gates

| Architecture | $b$ | $\mathbb{E}_\pi[\varphi_s]$ | $\mathbb{E}_\pi[\Phi]$ | $\alpha_H$ | $\alpha_S$ | $\alpha_D$ | $\alpha_{\text{infra}}$ | FULL | HUMAN_ONLY | EMPTY |
|---|---|---|---|---|---|---|---|---|---|---|
| ALGO_OUTPUT_DELAY | 0 | 0.109280 | 4.396243 | 0.404884 | 0.243483 | 0.351633 | 0.595116 | 0.443862 | 0.000000 | 0.480138 |
| ALGO_OUTPUT_DELAY | 0.25 | 0.093349 | 16.928086 | 0.384319 | 0.303880 | 0.311801 | 0.615681 | 0.352864 | 0.000000 | 0.483684 |
| ALGO_OUTPUT_DELAY | 0.5 | 0.040882 | 26.281387 | 0.370039 | 0.364148 | 0.265813 | 0.629961 | 0.091496 | 0.000000 | 0.507259 |
| ASYM_HUMAN_DELAY | 0 | 0.076555 | 3.562292 | 0.450528 | 0.359557 | 0.189915 | 0.549472 | 0.191196 | 0.000000 | 0.470615 |
| ASYM_HUMAN_DELAY | 0.25 | 0.073163 | 6.410290 | 0.467782 | 0.352711 | 0.179507 | 0.532218 | 0.193095 | 0.000000 | 0.417016 |
| ASYM_HUMAN_DELAY | 0.5 | 0.027124 | 8.554750 | 0.483423 | 0.347705 | 0.168872 | 0.516577 | 0.032617 | 0.000000 | 0.400129 |
| FAST_PEER_SLOW_AI | 0 | 0.097430 | 12.806556 | 0.515625 | 0.234543 | 0.249832 | 0.484375 | 0.480671 | 0.398786 | 0.000000 |
| FAST_PEER_SLOW_AI | 0.25 | 0.095288 | 165.198682 | 0.504556 | 0.272218 | 0.223226 | 0.495444 | 0.160464 | 0.833810 | 0.000000 |
| FAST_PEER_SLOW_AI | 0.5 | 0.072414 | 370.338119 | 0.493453 | 0.307087 | 0.199460 | 0.506547 | 0.000000 | 0.698064 | 0.000000 |
| BOTH_HUMANS_DELAYED | 0 | 0.105632 | 4.340958 | 0.395429 | 0.291192 | 0.313379 | 0.604571 | 0.368090 | 0.000000 | 0.468397 |
| BOTH_HUMANS_DELAYED | 0.25 | 0.075696 | 128.385678 | 0.428612 | 0.275281 | 0.296107 | 0.571388 | 0.388080 | 0.000000 | 0.367906 |
| BOTH_HUMANS_DELAYED | 0.5 | 0.030062 | 330.661769 | 0.454744 | 0.263267 | 0.281989 | 0.545256 | 0.076039 | 0.000000 | 0.418791 |

## 1. Does a mandatory cooling-off buffer (ALGO_OUTPUT_DELAY, $b = 0$) reduce or increase infrastructure dominance?

**It increases it compared with no buffer, for every gate.** The buffer itself carries more causal share than the AI.

| Gate | no buffer $\alpha_S$ | $b{=}0$: $\alpha_S$ | $b{=}0$: $\alpha_D$ | $b{=}0$: $\alpha_{\text{infra}}$ | $b{=}0.5$: $\alpha_{\text{infra}}$ | no buffer $\varphi_s$ | $b{=}0$ $\varphi_s$ | $b{=}0.5$ $\varphi_s$ | $b{=}0$ FULL mass |
|---|---|---|---|---|---|---|---|---|---|
| LITERACY | 0.454326 | 0.230346 | 0.352051 | 0.582396 | 0.615966 | 0.167165 | 0.158807 | 0.068992 | 0.905000 |
| AND | 0.453088 | 0.226741 | 0.354986 | 0.581727 | 0.631543 | 0.014815 | 0.032174 | 0.007278 | 0.111137 |
| OR | 0.453088 | 0.226741 | 0.354986 | 0.581727 | 0.631543 | 0.014815 | 0.032174 | 0.007278 | 0.111137 |
| XOR | 0.494085 | 0.247775 | 0.371663 | 0.619439 | 0.644340 | 0.200912 | 0.267882 | 0.120860 | 0.905000 |
| MAJ | 0.492500 | 0.285814 | 0.324477 | 0.610291 | 0.626413 | 0.055500 | 0.055363 | 0.000000 | 0.187037 |

- **Infrastructure share:** at $b = 0$, $\alpha_{\text{infra}}$ is 0.118–0.129 higher than the no-buffer $\alpha_S$. The AI node alone drops to 0.227–0.286, but the delay buffer takes 0.324–0.372.
- **Within the architecture,** more bypass makes infrastructure dominance *worse*: mean $\alpha_{\text{infra}}$ goes from 0.595 ($b = 0$) to 0.630 ($b = 0.5$). A mandatory delay is the least infrastructure-dominated setting of the three bypass rates, but it is still more dominated than having no buffer.
- **Integration $\mathbb{E}_\pi[\varphi_s]$:** at $b = 0$ it is higher than at $b = 0.5$ for every gate. Compared with no buffer, it rises for AND/OR (0.0148 → 0.0322) and XOR (0.2009 → 0.2679), and is about unchanged for MAJ (0.0555 → 0.0554) and slightly lower for LITERACY (0.1672 → 0.1588).
- **Complex:** the mandatory buffer *expands* the complex to include the buffer. The full 4-node system W+S+D_S+C is the main complex with mass 0.905 for LITERACY and XOR at $b = 0$. At $b = 0.5$ the full-system mass falls to 0 for LITERACY and MAJ.
- **BOTH_HUMANS_DELAYED** shows the same pattern at $b = 0$: mean $\alpha_{\text{infra}}$ = 0.605, against no-buffer $\alpha_S$ of 0.45–0.49.

**Answer:** a cooling-off buffer does not break algorithmic co-option. It moves causal share from the AI node into the buffer and raises the combined infrastructure share above the no-buffer level. It also enlarges the complex to include the buffer for LITERACY and XOR.

## 2. In ASYM_HUMAN_DELAY, does the slower human W lose causal share relative to real-time C?

**No. The opposite happens: the delayed human W has more causal share than the real-time human C, for every gate and every $b$.**

| Gate | $b{=}0$: $\alpha_W$ / $\alpha_C$ / $\alpha_{D_W}$ | $b{=}0.25$: $\alpha_W$ / $\alpha_C$ | $b{=}0.5$: $\alpha_W$ / $\alpha_C$ |
|---|---|---|---|
| LITERACY | 0.250451 / 0.201675 / 0.197257 | 0.272266 / 0.203093 | 0.293322 / 0.203671 |
| AND | 0.277917 / 0.196672 / 0.189786 | 0.292855 / 0.195178 | 0.307026 / 0.194570 |
| OR | 0.277917 / 0.196672 / 0.189786 | 0.292855 / 0.195178 | 0.307026 / 0.194570 |
| XOR | 0.252225 / 0.190281 / 0.185832 | 0.266543 / 0.187844 | 0.275639 / 0.185629 |
| MAJ | 0.210442 / 0.198387 / 0.186916 | 0.237596 / 0.195502 | 0.262462 / 0.193199 |

- $\alpha_W - \alpha_C$ at $b = 0$ ranges from 0.012 (MAJ) to 0.081 (AND/OR). The gap grows with $b$, because the instant path gives W a direct causal link into S.
- W's buffer $D_W$ carries another 0.16–0.20. Counting W together with its buffer, the slow human's side has far more share than C.
- A likely reason: W's past state is stored in $D_W$ and still shapes S, so W's state has causal consequences over two steps. C's state reaches S only directly.

## 3. Does FAST_PEER_SLOW_AI let the fast human dyad {W, C} reclaim the main complex?

**Only partly.** At mandatory delay ($b = 0$), {W, C} is the dominant main complex only for XOR.

| Gate | $b$ | HUMAN_ONLY mass | FULL mass | dominant complex set | $\alpha_H$ |
|---|---|---|---|---|---|
| LITERACY | 0 | 0.282599 | 0.419652 | W+S+D_S+C | 0.527739 |
| LITERACY | 0.25 | 0.534260 | 0.465740 | W+C | 0.517269 |
| LITERACY | 0.5 | 0.492638 | 0.000000 | W+S+C | 0.506589 |
| AND | 0 | 0.406830 | 0.546994 | W+S+D_S+C | 0.527834 |
| AND | 0.25 | 0.944550 | 0.041136 | W+C | 0.512980 |
| AND | 0.5 | 0.955837 | 0.000000 | W+C | 0.498863 |
| XOR | 0 | 0.525935 | 0.307788 | W+C | 0.503934 |
| XOR | 0.25 | 0.745690 | 0.254310 | W+C | 0.495901 |
| XOR | 0.5 | 0.728764 | 0.000000 | W+C | 0.487297 |
| MAJ | 0 | 0.371737 | 0.581925 | W+S+D_S+C | 0.490782 |
| MAJ | 0.25 | 1.000000 | 0.000000 | W+C | 0.483652 |
| MAJ | 0.5 | 0.357244 | 0.000000 | W+S+C | 0.475652 |

(OR matches AND in every support and share value.)

- At $b = 0$, the full system including the AI and its buffer is dominant for LITERACY, AND, OR and MAJ. The human dyad is dominant only for XOR (0.526).
- At $b = 0.25$, {W, C} is dominant for all 5 gates (HUMAN_ONLY mass 0.534–1.000).
- At $b = 0.5$, {W, C} stays dominant for AND, OR and XOR, but LITERACY and MAJ switch to W+S+C.
- The humans' causal share $\alpha_H$ is about 0.48–0.53 throughout, so the dyad is causally on par with the infrastructure even when it is not the main complex.
- So a *partial* bypass ($b = 0.25$), not a mandatory delay, is what lets the fast human dyad take the main complex for every gate.

## 4. Other observations
- **AND and OR are duals here.** They have identical $\varphi_s$, shares and complex support in all 12 architecture × bypass combinations. Their $\Phi$ differs in 9 of 12 (for example ASYM, $b = 0.25$: 2.9709 vs 2.5319).
- **$\Phi$ becomes very large in some systems** (17 systems have $\mathbb{E}_\pi[\Phi] > 10$; maximum 1635.99 for BOTH_HUMANS_DELAYED MAJ $b = 0.5$). This comes from the relation count. For FAST_PEER_SLOW_AI MAJ $b = 0.5$ in state 0000, $\Phi = 2384.70 = \sum\varphi_d\ (4.79) + \sum\varphi_r\ (2379.91)$, with 15 distinctions and 32,760 relations. The same value is returned under `IIT_4_0_2023`. These systems have near-deterministic copy links, which produce many distinctions with heavily overlapping purviews. $\Phi$ is therefore not a reliable comparison measure across bypass rates here; $\varphi_s$, complex support and causal shares are.

## 5. PyPhi 2.0 audit
- 0 exceptions, 0 warnings, 0 NaNs or infinities across 60 systems and 5 references.
- Large $\Phi$ values are internally consistent ($\Phi = \sum\varphi_d + \sum\varphi_r$, checked by materializing the relations) and reproduce under both IIT 4.0 formalisms. They are treated as a property of the relation measure, not a bug.
- No new bug appeared, so no new reproducer was written (`repros/` still holds 27 files).
