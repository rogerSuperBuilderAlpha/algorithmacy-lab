# Feedback Delay Lines, Clock-Speed Mismatch & Regulatory Cooling-Off Buffers ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 138 asks whether putting a one-step latency buffer between an algorithm and the humans breaks algorithmic co-option, or instead enlarges the algorithmic complex.

## Design
60 systems = 4 delay architectures × 5 gates (`LITERACY`, `AND`, `OR`, `XOR`, `MAJ`) × 3 bypass weights $b \in \{0, 0.25, 0.5\}$. $b = 0$ is a pure mandatory delay; $b = 0.5$ lets half the signal through instantly. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`.

Mixing happens first, then flip noise: $P(x'=1) = (1-\varepsilon)p_{\text{clean}} + \varepsilon(1-p_{\text{clean}})$. Buffers copy their source.

| Architecture | Nodes | Rules |
|---|---|---|
| `ALGO_OUTPUT_DELAY` | (W, S, D_S, C) | $S' = g(W, C)$; $D_S' = S$; $W' = C' = (1-b)D_S + bS$ |
| `ASYM_HUMAN_DELAY` | (W, D_W, S, C) | $D_W' = W$; $S' = g(\text{eff}_W, C)$ with $\text{eff}_W = (1-b)D_W + bW$; $W' = C' = S$ |
| `FAST_PEER_SLOW_AI` | (W, S, D_S, C) | $S' = g(W, C)$; $D_S' = S$; $W' = 0.5\,C + 0.5[(1-b)D_S + bS]$; $C' = 0.5\,W + 0.5[(1-b)D_S + bS]$ |
| `BOTH_HUMANS_DELAYED` | (W, D_W, S, D_C, C) | $D_W' = W$; $D_C' = C$; $S' = g(\text{eff}_W, \text{eff}_C)$; $W' = C' = S$ |

- `MAJ` is $\mathrm{MAJ}(W, S, C)$, or $\mathrm{MAJ}(\text{eff}_W, S, \text{eff}_C)$ where the inputs are delayed. `LITERACY` is $g = 0.5W + 0.5C$, as in Wave 134.
- A gate on a probabilistic effective input is evaluated as the exact expectation of the Boolean gate over its inputs (the multilinear extension).
- The connectivity matrix is the minimal matrix inferred from each TPM.
- **No-buffer reference:** 5 extra 3-node systems $(W, S, C)$ with $S' = g(W, C)$ and $W' = C' = S$, used to judge whether adding a buffer raises infrastructure dominance.

## Measures
- Exact stationary $\pi$ and alignment $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$: `System(sub, st).sia().phi` of the full node set.
- $\mathbb{E}_\pi[\Phi]$: `analyze(compute="full").big_phi` of the full node set. This was computed for all 60 systems, including the 15 five-node systems; no single state took more than 0.81 s.
- Main-complex support from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally.
  - `FULL`: all nodes.
  - `AI_BUFFER`: S plus buffer(s), no humans.
  - `AI_ONLY`: {S}.
  - `HUMAN_ONLY`: a subset of {W, C}.
  - `MIXED_HUMAN_AI`: at least one human and S, but not all nodes.
  - `EMPTY`: no complex.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. Reported shares: $\alpha_H = \alpha_W + \alpha_C$, $\alpha_S$, $\alpha_D$ (buffers), and $\alpha_{\text{infra}} = \alpha_S + \alpha_D$.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave138_feedback_delay_latency_lines.py`. Figure: `results/figures/fig82_feedback_delay_latency_lines.png` (sprint workspace).
