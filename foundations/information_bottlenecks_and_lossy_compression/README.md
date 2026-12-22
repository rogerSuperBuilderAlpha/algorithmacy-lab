# Information Bottlenecks and Lossy Compression ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 170 starts from a symmetric 50/50 hybrid mediated triad and degrades the human-to-AI channel (prompt compression), the AI-to-human channel (output summarization), or both at once.

## Design
90 exact 3-node systems on $(W, S, C)$ = 3 regimes × 5 gates × 6 bottleneck severities $b \in \{0.0, 0.2, 0.4, 0.6, 0.8, 1.0\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`.

- **Noise:** $\mathrm{noise}_e(p) = (1 - 2e)p + e$, with baseline $\varepsilon = 0.05$.
- **Baseline at $b = 0$:** $W' = 0.5\,\mathrm{noise}(C) + 0.5\,\mathrm{noise}(S)$, $C' = 0.5\,\mathrm{noise}(W) + 0.5\,\mathrm{noise}(S)$, $S' = \mathrm{noise}(g(W, C))$. `LITERACY` $g = 0.5W + 0.5C$; `AND`; `OR`; `XOR`; `MAJ` $g = \mathrm{MAJ}(W, S, C)$.
- **Channel-level noise:** $W' = 0.5\,\mathrm{noise}_{\varepsilon}(C) + 0.5\,\mathrm{noise}_{\varepsilon_{\text{out}}}(S)$ and likewise for $C'$; $S' = \mathrm{noise}_{\varepsilon_{\text{in}}}(g)$.

| Regime | Rule |
|---|---|
| `PROMPT_COMPRESSION_BOTTLENECK` | $\varepsilon_{\text{in}} = 0.05 + 0.45b$ ($S'$ is a coin flip at $b = 1$); $\varepsilon_{\text{out}} = 0.05$. |
| `OUTPUT_SUMMARIZATION_BOTTLENECK` | $\varepsilon_{\text{out}} = 0.05 + 0.45b$ (the $S$ term in $W'$, $C'$ is a coin flip at $b = 1$); $\varepsilon_{\text{in}} = 0.05$. |
| `SYMMETRIC_INTERFACE_BOTTLENECK` | $\varepsilon_{\text{in}} = \varepsilon_{\text{out}} = 0.05 + 0.45b$; direct human-to-human channels stay at $\varepsilon = 0.05$. |

- The connectivity matrix is the minimal matrix inferred from each TPM.

## Measures
- Exact stationary $\pi$ and the residual of $\pi P = \pi$; human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Main-complex support from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S, C\}$; `PURE_AI` = $\{S\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- Mass of states where the joint complex $\{W, C\}$ appears, and mass of states whose main complex is exactly $\{W, C\}$.
- `TRUE_MACRO`: strict = resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$; lenient also counts `TIED_UNRESOLVED` states whose best candidate is macro.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 90 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave170_information_bottlenecks_and_lossy_compression.py`. Figure: `results/figures/fig114_information_bottlenecks_and_lossy_compression.png`. Tables: `results/wave170/summary.md`, `results/wave170/table_compact.md` (sprint workspace).
