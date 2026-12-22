# Stochastic Resonance and Noise-Induced Agency Recovery ($m = 0.80$, `IIT_4_0_2026`)

Wave 173 sweeps noise in a strongly mediated triad ($m = 0.80$) and asks whether intermediate noise produces a stochastic-resonance peak in integration, and whether noise on the AI side or the human side restores human agency.

## Design
120 exact 3-node systems on $(W, S, C)$ = 3 regimes × 5 gates × 8 noise levels $\varepsilon \in \{0.005, 0.02, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`.

- **Noise:** $c_\eta(x) = (1 - 2\eta)x + \eta$. Channels that are not swept stay at $\varepsilon_0 = 0.02$.
- **Mediation:** $W' = 0.2\,c_{\varepsilon_H}(C) + 0.8\,c_{\varepsilon_H}(S)$, $C' = 0.2\,c_{\varepsilon_H}(W) + 0.8\,c_{\varepsilon_H}(S)$, $S' = c_{\varepsilon_S}(g(W, C))$. `LITERACY` $g = 0.5W + 0.5C$; `AND`; `OR`; `XOR`; `MAJ` $g = \mathrm{MAJ}(W, S, C)$.

| Regime | Rule |
|---|---|
| `AI_TEMPERATURE_NOISE` | $\varepsilon_S = \varepsilon$, $\varepsilon_H = 0.02$. |
| `HUMAN_EXPLORATION_NOISE` | $\varepsilon_H = \varepsilon$, $\varepsilon_S = 0.02$. |
| `GLOBAL_THERMAL_NOISE` | $\varepsilon_H = \varepsilon_S = \varepsilon$. |

- At $\varepsilon = 0.02$ the three regimes are identical.
- The connectivity matrix is the minimal matrix inferred from each TPM.

## Measures
- Exact stationary $\pi$ and the residual of $\pi P = \pi$; human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Main-complex support from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S, C\}$; `PURE_AI` = $\{S\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- Mass of states where the joint complex $\{W, C\}$ appears.
- `TRUE_MACRO`: strict = resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$; lenient also counts `TIED_UNRESOLVED` states whose best candidate is macro.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 120 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave173_stochastic_resonance_and_noise_induced_agency_recovery.py`. Figure: `results/figures/fig117_stochastic_resonance_and_noise_induced_agency_recovery.png`. Tables: `results/wave173/summary.md`, `results/wave173/table_compact.md` (sprint workspace).
