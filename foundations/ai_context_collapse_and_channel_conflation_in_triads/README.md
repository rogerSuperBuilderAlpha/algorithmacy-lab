# AI Context Collapse and Channel Conflation in Triads ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 209 (PR #132) starts from the standard 50/50 hybrid human–AI–human triad $(W, S, C)$, in which each human blends the AI mediator $S$ and the other human equally and $S$ applies a mediation gate $G(W, C)$. It then collapses or separates the humans' contexts in three ways: $S$ broadcasts one summary to both humans, both humans censor themselves toward a safe default, or $S$ keeps role contexts separate by routing $W$ to $S$ and $C$ to $W$.

## Design
90 exact 3-node systems = 3 regimes × 5 gates × 6 intensities $k \in \{0.0, 0.2, 0.4, 0.6, 0.8, 1.0\}$. Nodes are $0 = W$, $1 = S$, $2 = C$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`. Run with 2 worker processes, with one checkpoint JSON per system (and per sensitivity run) in `results/wave209/ckpt/`.

- **Noise:** $\mathrm{noisy}(p, \varepsilon) = (1 - \varepsilon)p + \varepsilon(1 - p)$, applied to each node after mixing. $\varepsilon = 0.05$ on all nodes, except on $S$ in the role regime.
- **Baseline at $k = 0$:** $p_W = 0.5S + 0.5C$, $p_C = 0.5S + 0.5W$, $p_S = G(W, C)$. The $k = 0$ TPMs are identical across the three regimes for every gate.
- **Gates:** `AND(W, C)`, `OR(W, C)`, `XOR(W, C)`, `XNOR(W, C)`, `MAJORITY(W, S, C)`.

| Regime | Rule |
|---|---|
| `broadcast_context_collapse` | $p_W = (0.5 + 0.5k)S + 0.5(1-k)C$, $p_C = (0.5 + 0.5k)S + 0.5(1-k)W$; $p_S = (1-k)G(W, C) + k\,\mathrm{MAJ}(W, S, C)$. |
| `self_censorship_under_surveillance` | $p_W = (1-k)(0.5S + 0.5C)$, $p_C = (1-k)(0.5S + 0.5W)$; $p_S = G(W, C)$. Both humans move toward the default 0. |
| `role_compartmentalized_mediation` | $p_W = (0.5 + 0.5k)S + 0.5(1-k)C$, $p_C = 0.5(1-k)S + (0.5 + 0.5k)W$; $p_S = G(W, C)$, with $S$ noise $0.05(1 - 0.5k)$. |

- The connectivity matrix is the minimal matrix inferred from each TPM (headline results). `cm=ones` is run on all 90 systems as a sensitivity check.

## Measures
- Exact stationary $\pi$ (dominant eigenvector of the state-by-state TPM), its residual, and the number of unit eigenvalues (uniqueness); human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Complex sets from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S, C\}$; `PURE_AI` = $\{S\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- "present" = stationary mass of states in which a named complex ($\{W, S, C\}$, $\{W, C\}$, $\{W, S\}$, $\{S, C\}$, $\{W\}$, $\{S\}$, $\{C\}$) appears in `Substrate.complexes`, whether or not it is the main complex.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 90 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`, `results/fig153_ai_context_collapse_and_channel_conflation_in_triads.png` (300 DPI).
- Source script: `scripts/wave209_ai_context_collapse_and_channel_conflation_in_triads.py`. Tables, log, checkpoints and figure copy: `results/wave209/` (sprint workspace).
