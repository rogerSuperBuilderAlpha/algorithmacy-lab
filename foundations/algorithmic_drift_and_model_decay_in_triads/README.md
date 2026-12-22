# Algorithmic Drift and Model Decay in Triads ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 199 starts from the symmetric 50/50 hybrid mediated triad $(W, S, C)$ and lets the AI mediator $S$ drift away from its intended gate in three ways: its output drifts toward always 1 (rubber-stamp bias), its output polarity drifts toward inversion (concept drift), or it drifts toward repeating its own previous state (staleness / training on its own outputs). The humans' rules do not change.

## Design
90 exact 3-node systems = 3 regimes × 5 gates × 6 drift severities $d \in \{0.0, 0.2, 0.4, 0.6, 0.8, 1.0\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`. Run with 4 worker processes.

- **Noise:** $\mathrm{noisy}(p) = (1 - \varepsilon)p + \varepsilon(1 - p)$ with $\varepsilon = 0.05$, applied to each node's activation probability after mixing.
- **Baseline at $d = 0$:** $p_W = 0.5C + 0.5S$; $p_C = 0.5W + 0.5S$; $p_S = g(W, S, C)$. The $d = 0$ TPMs are identical across the three regimes for every gate.
- **Gates:** `AND(W, C)`, `OR(W, C)`, `XOR(W, C)`, `XNOR(W, C)`, `MAJORITY(W, S, C)`.

| Regime | Rule (humans unchanged) |
|---|---|
| `bias_drift_toward_one` | $p_S = (1-d)\,g(W, S, C) + d \cdot 1$ |
| `inversion_drift` | $p_S = (1-d)\,g(W, S, C) + d\,(1 - g(W, S, C))$ |
| `staleness_drift_to_self` | $p_S = (1-d)\,g(W, S, C) + d\,S$ |

- `inversion_drift` passes through $d = 0.5$, where $p_S = 0.5$ regardless of the inputs, so $S$ carries no information. $d = 0.5$ is not on the grid; the nearest points are $d = 0.4$ and $d = 0.6$. At $d = 1$, $S$ computes $1 - g$.
- The connectivity matrix is the minimal matrix inferred from each TPM (headline results). `cm=ones` is run on all 90 systems as a sensitivity check.

## Measures
- Exact stationary $\pi$ (dominant eigenvector of the state-by-state TPM) and the residual of $\pi P = \pi$; human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Complex sets from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S, C\}$; `PURE_AI` = $\{S\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- "present" = stationary mass of states in which a named complex ($\{W, S, C\}$, $\{W, C\}$, $\{W, S\}$, $\{S, C\}$, $\{W\}$, $\{S\}$, $\{C\}$) appears in `Substrate.complexes`, whether or not it is the main complex.
- `TRUE_MACRO`: strict = resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$; lenient also counts `TIED_UNRESOLVED` states whose best candidate is macro.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 90 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`, `results/fig143_algorithmic_drift_and_model_decay_in_triads.png` (300 DPI), with the same figure also in `results/figures/`.
- Source script: `scripts/wave199_algorithmic_drift_and_model_decay_in_triads.py`. Tables and log: `results/wave199/` (sprint workspace).
