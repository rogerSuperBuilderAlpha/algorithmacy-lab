# Human Veto and Kill-Switch Governance ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 165 tests three human-in-the-loop governance mechanisms against the canonical mediated triad: a unilateral veto held by `W`, dual human sign-off, and an emergency kill switch that fires when the AI overrides human consensus.

## Design
90 exact 3-node systems on $(W, S, C)$ = 3 regimes × 5 gates × 6 governance strengths $v \in \{0.0, 0.2, 0.4, 0.6, 0.8, 1.0\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`.

- **Noise:** $p_{\text{noisy}} = (1 - \varepsilon)p + \varepsilon(1 - p)$, with $\varepsilon = 0.05$, applied after mixing.
- **Canonical mediated triad at $v = 0$:** $W' = S$, $C' = S$, $S' = g(W, C)$. `LITERACY` $g = 0.5W + 0.5C$; `AND`; `OR`; `XOR`; `MAJ` $g = \mathrm{MAJ}(W, S, C)$. $S' = g$ in every regime.

| Regime | Rule |
|---|---|
| `UNILATERAL_HUMAN_VETO` | $W' = vW + (1-v)S$. $C' = vW + (1-v)S$ when $W = 0$ (veto active); $C' = S$ when $W = 1$ (approved). |
| `DUAL_HUMAN_SIGN_OFF` | $W = C$: $W' = C' = S$. $W \neq C$: $W' = vW + (1-v)S$, $C' = vC + (1-v)S$. |
| `EMERGENCY_KILL_SWITCH_FALLBACK` | $W = C$ and $S \neq W$: $W' = vC + (1-v)S$, $C' = vW + (1-v)S$. Otherwise $W' = C' = S$. |

- The connectivity matrix is the minimal matrix inferred from each TPM.

## Measures
- Exact stationary $\pi$ and the residual of $\pi P = \pi$; human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Main-complex support from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S, C\}$; `PURE_AI` = $\{S\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- Mass of states where the joint complex $\{W, C\}$ appears, where $\{W\}$ is the main complex, and where the main complex is the split `C | W`.
- `TRUE_MACRO`: strict = resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$; lenient also counts `TIED_UNRESOLVED` states whose best candidate is macro.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 90 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave165_human_veto_and_kill_switch_governance.py`. Figure: `results/figures/fig109_human_veto_and_kill_switch_governance.png`. Tables: `results/wave165/summary.md`, `results/wave165/table_compact.md` (sprint workspace).
