# AI Explanation, Rationalization and Human Trust in Triads ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 207 (PR #130) starts from the standard 50/50 hybrid human–AI–human triad $(W, S, C)$, in which each human blends the AI mediator $S$ and the other human equally and $S$ applies a mediation gate $G(W, C)$. It then adds AI explanations in three ways: faithful explanations that humans use only when they agree, persuasive post-hoc rationalizations, and explanations that a technical user $W$ can audit while a novice user $C$ is persuaded by them.

## Design
90 exact 3-node systems = 3 regimes × 5 gates × 6 explanation levels $e \in \{0.0, 0.2, 0.4, 0.6, 0.8, 1.0\}$. Nodes are $0 = W$, $1 = S$, $2 = C$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`. Run with 2 worker processes.

- **Noise:** $\mathrm{noisy}(p, \varepsilon) = (1 - \varepsilon)p + \varepsilon(1 - p)$, applied to each node after mixing. $\varepsilon = 0.05$ on all nodes, except on $S$ in the faithful regime.
- **Baseline at $e = 0$:** $p_W = 0.5S + 0.5C$, $p_C = 0.5S + 0.5W$, $p_S = G(W, C)$. The $e = 0$ TPMs are identical across the three regimes for every gate.
- **Gates:** `AND(W, C)`, `OR(W, C)`, `XOR(W, C)`, `XNOR(W, C)`, `MAJORITY(W, S, C)`.

| Regime | Rule |
|---|---|
| `faithful_mechanistic_explanation` | If $W = C$: $p_W = (0.5 + 0.5e)S + 0.5(1-e)C$, $p_C = (0.5 + 0.5e)S + 0.5(1-e)W$. If $W \ne C$: $p_W = 0.5(1-e)S + (0.5 + 0.5e)C$, $p_C = 0.5(1-e)S + (0.5 + 0.5e)W$. $p_S = G$, with $S$ noise $0.05(1 - 0.8e)$. |
| `post_hoc_persuasive_rationalization` | $p_W = (0.5 + 0.5e)S + 0.5(1-e)C$, $p_C = (0.5 + 0.5e)S + 0.5(1-e)W$; $p_S = (1 - 0.5e)G + 0.5e\,S$. |
| `asymmetric_expert_explanation` | $p_W = 0.5(1-e)S + (0.5 + 0.5e)C$, $p_C = (0.5 + 0.5e)S + 0.5(1-e)W$; $p_S = G$. |

The brief describes the faithful regime qualitatively. The rule above is the explicit form used: reliance on $S$ rises from 0.5 to 1 when the humans agree and falls from 0.5 to 0 when they disagree, and the peer weight takes the rest.

- The connectivity matrix is the minimal matrix inferred from each TPM (headline results). `cm=ones` is run on all 90 systems as a sensitivity check.

## Measures
- Exact stationary $\pi$ (dominant eigenvector of the state-by-state TPM), its residual, and the number of unit eigenvalues (uniqueness); human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Complex sets from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S, C\}$; `PURE_AI` = $\{S\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- "present" = stationary mass of states in which a named complex ($\{W, S, C\}$, $\{W, C\}$, $\{W, S\}$, $\{S, C\}$, $\{W\}$, $\{S\}$, $\{C\}$) appears in `Substrate.complexes`, whether or not it is the main complex.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 90 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`, `results/fig151_ai_explanation_rationalization_and_human_trust_in_triads.png` (300 DPI).
- Source script: `scripts/wave207_ai_explanation_rationalization_and_human_trust_in_triads.py`. Tables, log and figure copy: `results/wave207/` (sprint workspace).
