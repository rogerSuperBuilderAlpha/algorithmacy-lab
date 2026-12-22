# Asymmetric Expertise and Human Skill Disparity in Triads ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 186 starts from the symmetric 50/50 hybrid mediated triad and makes the two humans, `W` (the senior or skilled human) and `C` (the junior or deskilled human), unequal in three ways: reliability, reliance on the AI, and how much the AI follows `W`.

## Design
90 exact 3-node systems on $(W, S, C)$ = 3 regimes × 5 gates × 6 asymmetry levels $s \in \{0.0, 0.2, 0.4, 0.6, 0.8, 1.0\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`.

- **Noise:** $\mathrm{noisy}_e(x) = (1 - 2e)x + e$, applied after mixing; $\varepsilon = 0.05$ unless stated.
- **Baseline at $s = 0$:** the Wave 179/182/183 50/50 hybrid: $W' = 0.5C + 0.5S$, $C' = 0.5W + 0.5S$, $S' = g(W, C)$. The baseline TPMs match Wave 182's at $a = 0$ for all 5 gates.
- **Gates:** `LITERACY` $g = 0.5W + 0.5C$; `MAJORITY` $g = \mathrm{MAJ}(W, S, C)$; `XOR`; `OR`; `AND`.

| Regime | Rule |
|---|---|
| `reliability_asymmetry` | $\varepsilon_W = \varepsilon_S = 0.05$; $\varepsilon_C = 0.05 + 0.40s$ (up to 0.45). Mixing unchanged. |
| `reliance_asymmetry` | $W' = (0.5 + 0.5s)C + 0.5(1-s)S$; $C' = 0.5(1-s)W + (0.5 + 0.5s)S$; $S' = g$. |
| `gate_weighting_asymmetry` | $W'$, $C'$ stay 50/50 hybrid; $S'$ target $= (1-s)g(W, C) + sW$. |

- The connectivity matrix is the minimal matrix inferred from each TPM.

## Measures
- Exact stationary $\pi$ and the residual of $\pi P = \pi$; human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Main-complex support from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S, C\}$; `PURE_AI` = $\{S\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- Mass of states where the joint complexes $\{W, C\}$, $\{S, C\}$ and $\{W, S\}$ appear.
- `TRUE_MACRO`: strict = resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$; lenient also counts `TIED_UNRESOLVED` states whose best candidate is macro.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 90 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`, `results/figures/fig128_asymmetric_expertise_and_human_skill_disparity_in_triads.png`.
- Source script: `scripts/wave186_asymmetric_expertise_and_human_skill_disparity_in_triads.py`. Tables and log: `results/wave186/` (sprint workspace).
