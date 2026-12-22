# AI Hallucination, Fabrication and Grounding in Triads ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 206 (PR #129) starts from a human–AI–human triad $(W, S, C)$ in which both humans copy the AI mediator $S$ and $S$ applies a mediation gate $G(W, C)$. It then changes how $S$ is grounded, in three ways: $S$ hallucinates by oscillating on its own prior state, $S$ grounds itself only in $W$, or $S$ is grounded by a retrieval-style consensus check while the humans also check each other directly.

## Design
90 exact 3-node systems = 3 regimes × 5 gates × 6 levels $g \in \{0.0, 0.2, 0.4, 0.6, 0.8, 1.0\}$. Nodes are $0 = W$, $1 = S$, $2 = C$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`. Run with 4 worker processes.

- **Noise:** $\mathrm{noisy}(p) = (1 - \varepsilon)p + \varepsilon(1 - p)$ with $\varepsilon = 0.05$, applied to each node after mixing.
- **Baseline at $g = 0$:** $p_W = S$, $p_C = S$, $p_S = G(W, C)$. The $g = 0$ TPMs are identical across the three regimes for every gate.
- **Gates:** `AND(W, C)`, `OR(W, C)`, `XOR(W, C)`, `XNOR(W, C)`, `MAJORITY(W, S, C)`.

| Regime | Rule |
|---|---|
| `ungrounded_confident_hallucination` | $p_S = (1-g)\,G + g\,(1 - S)$; humans unchanged. At $g = 1$, $S$ flips its own prior state with probability $1 - \varepsilon$, independently of $W$ and $C$: an active, self-referential, ungrounded oscillation, not a constant output. |
| `selective_human_grounding` | $p_S = (1-g)\,G + g\,W$; humans unchanged, so $C$ still reads $S$ as if it were grounded in the full triad. |
| `retrieval_augmented_grounding` | $p_S = (1-g)\,G + g \cdot (W \text{ if } W = C \text{ else } S)$ (hold on disagreement); $p_W = (1 - 0.5g)S + 0.5g\,C$; $p_C = (1 - 0.5g)S + 0.5g\,W$. |

- At $g = 1$ every regime gives the same TPM for all 5 gates, because $G$ drops out.
- The connectivity matrix is the minimal matrix inferred from each TPM (headline results). `cm=ones` is run on all 90 systems as a sensitivity check.

## Measures
- Exact stationary $\pi$ (dominant eigenvector of the state-by-state TPM), its residual, and the number of unit eigenvalues (uniqueness); human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Complex sets from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S, C\}$; `PURE_AI` = $\{S\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- "present" = stationary mass of states in which a named complex ($\{W, S, C\}$, $\{W, C\}$, $\{W, S\}$, $\{S, C\}$, $\{W\}$, $\{S\}$, $\{C\}$) appears in `Substrate.complexes`, whether or not it is the main complex.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 90 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`, `results/fig150_ai_hallucination_fabrication_and_grounding_in_triads.png` (300 DPI).
- Source script: `scripts/wave206_ai_hallucination_fabrication_and_grounding_in_triads.py`. Tables, log and figure copy: `results/wave206/` (sprint workspace).
