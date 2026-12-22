# Human Calibration and Automation Bias ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 160 asks how three kinds of human reliance on the AI mediator `S` change causal share and integration: one skeptic beside one rubber-stamper, confirmation-biased reliance, and contrarian algorithm aversion.

## Design
90 exact 3-node systems on $(W, S, C)$ = 3 regimes × 5 gates × 6 values $\beta \in \{0.0, 0.2, 0.4, 0.6, 0.8, 1.0\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`.

- **Noise:** $p_{\text{noisy}} = (1 - \varepsilon)p + \varepsilon(1 - p)$, with $\varepsilon = 0.05$, applied after mixing.
- **Canonical mediated triad at $\beta = 0$:** $W' = S$, $C' = S$, $S' = g(W, C)$. `LITERACY` $g = 0.5W + 0.5C$; `AND`; `OR`; `XOR`; `MAJ` $g = \mathrm{MAJ}(W, S, C)$. $S' = g$ in every regime.

| Regime | $W'$ | $C'$ |
|---|---|---|
| `ASYMMETRIC_AUTOMATION_BIAS` | $S$ (rubber-stamper) | $(1-\beta)S + \beta W$ (skeptic mixes $S$ with peer $W$) |
| `CONFIRMATION_BIASED_RELIANCE` | $W$ if $S = W$, else $\beta W + (1-\beta)S$ | $C$ if $S = C$, else $\beta C + (1-\beta)S$ |
| `ALGORITHM_AVERSION_CONTRARIAN` | $(1-\beta)S + \beta(1-S)$ | $(1-\beta)S + \beta(1-S)$ |

- The connectivity matrix is the minimal matrix inferred from each TPM.

## Measures
- Exact stationary $\pi$ and the residual of $\pi P = \pi$; human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Main-complex support from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S, C\}$; `PURE_AI` = $\{S\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- Mass of states where the joint complex $\{W, C\}$ appears, and mass of states whose complexes are all singletons.
- `TRUE_MACRO`: strict = resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$; lenient also counts `TIED_UNRESOLVED` states whose best candidate is macro.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 90 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave160_human_calibration_and_automation_bias.py`. Figure: `results/figures/fig104_human_calibration_and_automation_bias.png`. Tables: `results/wave160/summary.md`, `results/wave160/table_compact.md` (sprint workspace).
