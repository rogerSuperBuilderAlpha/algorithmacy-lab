# Co-evolution and Model Collapse Feedback ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 162 asks what recursive synthetic self-training does to a human–AI triad: whether AI self-training collapses integration while raising the AI's causal share, whether a human–AI convergence loop peaks integration at intermediate mixing, and how much direct human-to-human grounding restores the human complex when the AI is partly self-trained.

## Design
90 exact 3-node systems on $(W, S, C)$ = 3 regimes × 5 gates × 6 values $x \in \{0.0, 0.2, 0.4, 0.6, 0.8, 1.0\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`.

- **Noise:** $p_{\text{noisy}} = (1 - \varepsilon)p + \varepsilon(1 - p)$, with $\varepsilon = 0.05$, applied after mixing.
- **Canonical mediated triad at $x = 0$:** $W' = S$, $C' = S$, $S' = g(W, C)$. `LITERACY` $g = 0.5W + 0.5C$; `AND`; `OR`; `XOR`; `MAJ` $g = \mathrm{MAJ}(W, S, C)$.

| Regime | $x$ | $S'$ | $W', C'$ |
|---|---|---|---|
| `SYNTHETIC_SELF_TRAINING` | $\rho$ | $\rho S + (1-\rho) g$ | $S$ |
| `HUMAN_AI_CONVERGENCE_LOOP` | $\rho$ | $(1-\rho) g + \rho\,\mathrm{MAJ}(W, S, C)$ | $(1-\rho) S + \rho\,\mathrm{MAJ}(W, S, C)$ |
| `FRESH_HUMAN_ANCHOR_MIXING` | $h$ | $0.6 S + 0.4 g$ ($\rho = 0.6$ fixed) | $W' = (1-h)S + hC$; $C' = (1-h)S + hW$ |

At $h = 0$, `FRESH_HUMAN_ANCHOR_MIXING` equals `SYNTHETIC_SELF_TRAINING` at $\rho = 0.6$.

- The connectivity matrix is the minimal matrix inferred from each TPM.

## Measures
- Exact stationary $\pi$ and the residual of $\pi P = \pi$; human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Main-complex support from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S, C\}$; `PURE_AI` = $\{S\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- Mass of states where the joint complex $\{W, C\}$ appears, and where the singleton $\{S\}$ is the main complex.
- `TRUE_MACRO`: strict = resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$; lenient also counts `TIED_UNRESOLVED` states whose best candidate is macro.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 90 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave162_co_evolution_and_model_collapse_feedback.py`. Figure: `results/figures/fig106_co_evolution_and_model_collapse_feedback.png`. Tables: `results/wave162/summary.md`, `results/wave162/table_compact.md` (sprint workspace).
