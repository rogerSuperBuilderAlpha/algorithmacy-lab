# AI Persuasion, Framing and Epistemic Anchoring in Triads ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 216 (PR #139) starts from the standard 50/50 hybrid human–AI–human triad $(W, S, C)$, in which each human blends the AI mediator $S$ and the other human equally and $S$ applies a mediation gate $G(W, C)$. It then lets $S$ frame what the humans receive, in three ways: $S$ anchors both humans toward its own state, $S$ shows $W$ its state and $C$ the opposite state, or $S$ shows each human the other human.

## Design
90 exact 3-node systems = 3 regimes × 5 gates × 6 framing intensities $m \in \{0.0, 0.2, 0.4, 0.6, 0.8, 1.0\}$. Nodes are $0 = W$, $1 = S$, $2 = C$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`. Run with 2 worker processes, with one checkpoint JSON per system (and per sensitivity run) in `results/wave216/ckpt/`.

- **Noise:** $\mathrm{noisy}(p) = (1 - \varepsilon)p + \varepsilon(1 - p)$ with $\varepsilon = 0.05$, applied to each node after mixing.
- **Baseline at $m = 0$:** $p_W = 0.5S + 0.5C$, $p_C = 0.5S + 0.5W$, $p_S = G(W, C)$. The $m = 0$ TPMs are identical across the three regimes for every gate.
- **Gates:** `AND(W, C)`, `OR(W, C)`, `XOR(W, C)`, `XNOR(W, C)`, `MAJORITY(W, S, C)`.

| Regime | Rule ($p_S = G(W, C)$ in all) |
|---|---|
| `symmetric_anchor_framing` | $p_W = (1-m)(0.5S + 0.5C) + m S$; $p_C = (1-m)(0.5S + 0.5W) + m S$. |
| `divergent_personalized_framing` | $p_W = (1-m)(0.5S + 0.5C) + m S$; $p_C = (1-m)(0.5S + 0.5W) + m (1 - S)$. |
| `steelman_counter_framing` | $p_W = (1-m)(0.5S + 0.5C) + m C$; $p_C = (1-m)(0.5S + 0.5W) + m W$. |

- The connectivity matrix is the minimal matrix inferred from each TPM (headline results). `cm=ones` is run on all 90 systems as a sensitivity check.

## Measures
- Exact stationary $\pi$ (dominant eigenvector of the state-by-state TPM), its residual, and the number of unit eigenvalues (uniqueness); human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Complex sets from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S, C\}$; `PURE_AI` = $\{S\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- "present" = stationary mass of states in which a named complex ($\{W, S, C\}$, $\{W, C\}$, $\{W, S\}$, $\{S, C\}$, $\{W\}$, $\{S\}$, $\{C\}$) appears in `Substrate.complexes`, whether or not it is the main complex.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 90 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`, `results/fig160_ai_persuasion_framing_and_epistemic_anchoring_in_triads.png` (300 DPI).
- Source script: `scripts/wave216_ai_persuasion_framing_and_epistemic_anchoring_in_triads.py`. Tables, log, checkpoints and figure copy: `results/wave216/` (sprint workspace).
