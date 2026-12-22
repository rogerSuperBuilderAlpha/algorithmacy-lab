# Algorithmic Opacity and Human Observability in Triads ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 195 starts from the symmetric 50/50 hybrid mediated triad $(W, S, C)$ and makes the AI mediator $S$ opaque in three ways: $S$'s own output becomes noisy, only one human ($C$) loses a clear view of $S$, or both humans lose a clear view of $S$ and compensate by relying more on each other.

## Design
90 exact 3-node systems = 3 regimes × 5 gates × 6 opacity levels $o \in \{0.0, 0.2, 0.4, 0.6, 0.8, 1.0\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`. Run with 4 worker processes.

- **Noise:** $\mathrm{noisy}_e(x) = (1 - e)x + e(1 - x)$, applied to each node's activation probability after mixing; $\varepsilon = 0.05$ unless stated.
- **Baseline at $o = 0$:** $p_W = 0.5C + 0.5S$; $p_C = 0.5W + 0.5S$; $p_S = g(W, S, C)$; $\varepsilon = 0.05$ on all nodes. The $o = 0$ TPMs are identical across the three regimes for every gate.
- **Gates:** `AND(W, C)`, `OR(W, C)`, `XOR(W, C)`, `XNOR(W, C)`, `MAJORITY(W, S, C)`.

| Regime | Rule |
|---|---|
| `output_noise_opacity` | $\varepsilon_S = 0.05 + 0.45o$ (0.50, pure noise, at $o = 1$); $\varepsilon_W = \varepsilon_C = 0.05$; mixing unchanged. |
| `asymmetric_transparency` | $p_W = 0.5C + 0.5S$; $p_C = 0.5W + 0.5((1-o)S + 0.5o)$; $p_S = g$; $\varepsilon = 0.05$. $W$ reads $S$ clearly; $C$'s view of $S$ is blurred toward 0.5. |
| `mutual_black_box_with_human_compensation` | $p_W = (0.5 + 0.5o)C + (0.5 - 0.5o)((1-o)S + 0.5o)$; $p_C = (0.5 + 0.5o)W + (0.5 - 0.5o)((1-o)S + 0.5o)$; $p_S = g$; $\varepsilon = 0.05$. |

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
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`, `results/fig139_algorithmic_opacity_and_human_observability_in_triads.png` (300 DPI), with the same figure also in `results/figures/`.
- Source script: `scripts/wave195_algorithmic_opacity_and_human_observability_in_triads.py`. Tables and log: `results/wave195/` (sprint workspace).
