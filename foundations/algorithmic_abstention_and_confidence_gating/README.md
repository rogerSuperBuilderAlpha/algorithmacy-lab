# Algorithmic Abstention and Confidence Gating ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 157 asks what happens when the AI mediator `S` abstains selectively: it can hand coordination back to the humans when they disagree, step in only as a tie-breaker when they disagree, or hedge with an uninformative coin flip when they disagree.

## Design
90 exact 3-node systems on $(W, S, C)$ = 3 regimes × 5 gates × 6 abstention rates $a \in \{0.0, 0.2, 0.4, 0.6, 0.8, 1.0\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`.

- **Noise:** $p_{\text{noisy}} = (1 - \varepsilon)p + \varepsilon(1 - p)$, with $\varepsilon = 0.05$, applied after mixing.
- **Base mediated triad:** $W' = S$, $C' = S$, $S' = g(W, C)$. `LITERACY` $g = 0.5W + 0.5C$; `AND`; `OR`; `XOR`; `MAJ` $g = \mathrm{MAJ}(W, S, C)$. This is the mediated-triad convention of Waves 134/146/152.

| Regime | $W', C'$ | $S'$ |
|---|---|---|
| `DISAGREEMENT_ABSTENTION_HANDOFF` | $W = C$: $S$. $W \neq C$: with prob. $a$ direct coordination ($W' = C$, $C' = W$), else $S$ | $g$ |
| `AGREEMENT_ABSTENTION_TIEBREAKER` | $W \neq C$: $S$. $W = C$: with prob. $a$ direct coordination ($W' = C = W$), else $S$ | $g$ |
| `UNCERTAIN_COIN_HEDGING` | always $S$ | $W \neq C$: $(1-a)g + a \cdot 0.5$; $W = C$: $g$ |

At $a = 0$ all three regimes are the same base triad. At $a = 1$ in the tie-breaker, humans who agree keep their own shared state and ignore `S`.

- The connectivity matrix is the minimal matrix inferred from each TPM.

## Measures
- Exact stationary $\pi$ and the residual of $\pi P = \pi$; human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Main-complex support from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S, C\}$; `PURE_AI` = $\{S\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- `TRUE_MACRO`: strict = resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$; lenient also counts `TIED_UNRESOLVED` states whose best candidate is macro.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 90 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave157_algorithmic_abstention_and_confidence_gating.py`. Figure: `results/figures/fig101_algorithmic_abstention_and_confidence_gating.png`. Tables: `results/wave157/summary.md`, `results/wave157/table_compact.md` (sprint workspace).
