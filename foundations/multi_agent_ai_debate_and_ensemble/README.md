# Multi-AI Debate, Adversarial Red-Teaming & Generator-Judge Ensembles ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 146 asks whether making two AIs debate, oppose each other, or pass through a judge changes how much causal share the AIs hold and whether the humans stay inside the main complex.

## Design
60 exact 4-node systems on $(W, A1, A2, C)$ = 4 architectures × 5 gates × 3 coupling strengths $k \in \{0.2, 0.5, 0.8\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`.

- **Noise:** $p_{\text{noisy}} = (1 - 2\varepsilon)p + \varepsilon$, with $\varepsilon = 0.05$.
- **Gates $g(W, C)$:** `LITERACY` $= 0.5W + 0.5C$; `AND`; `OR`; `XOR`; `MAJ`, where $A1$ uses $\mathrm{MAJ}(W, A1, C)$ and $A2$ uses $\mathrm{MAJ}(W, A2, C)$.
- The brief offered several readings of $k$. This study uses the brief's final "clean" specification:

| Architecture | $A1'$ | $A2'$ | $W', C'$ |
|---|---|---|---|
| `INDEPENDENT_ENSEMBLE` | $(1-k)g_1 + k\,A1$ | $(1-k)g_2 + k\,A2$ | $0.5A1 + 0.5A2$ |
| `AI_DEBATE_CONSENSUS` | $(1-k)g_1 + k\,A2$ | $(1-k)g_2 + k\,A1$ | $0.5A1 + 0.5A2$ |
| `ADVERSARIAL_REDTEAM` | $(1-k)g_1 + k(1-A2)$ | $(1-k)g_2 + k(1-A1)$ | $0.5A1 + 0.5A2$ |
| `AI_JUDGE_FILTER` | $g_1$ | $(1-k)A1 + k(0.5W + 0.5C)$ | $A2$ |

Here $g_1$ and $g_2$ are the gate evaluated with $A1$ or $A2$ as its own state (they differ only for `MAJ`). In `INDEPENDENT_ENSEMBLE`, $k$ is AI self-memory. In `AI_JUDGE_FILTER`, $k$ is the judge's weight on human consensus.

- The connectivity matrix is the minimal matrix inferred from each TPM.

## Measures
- Exact stationary $\pi$, human alignment $P_\pi(W = C)$, AI agreement $P_\pi(A1 = A2)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`) of the full 4-node set.
- Main-complex support from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally.
  - `FULL` = $\{W, A1, A2, C\}$.
  - `PURE_AI` = a non-empty subset of $\{A1, A2\}$.
  - `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$.
  - `MIXED_HUMAN_AI` = any other non-empty complex.
  - `EMPTY` = no complex.
  - `PURE_AI` therefore includes single-AI complexes $\{A1\}$ and $\{A2\}$. The findings also report whether the joint complex $\{A1, A2\}$ appears.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_{\text{AI}} = \alpha_{A1} + \alpha_{A2}$ and $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones((4,4))` vs minimal `cm` for `INDEPENDENT_ENSEMBLE` and `AI_JUDGE_FILTER` (30 reruns).

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave146_multi_agent_ai_debate_and_ensemble.py`. Figure: `results/figures/fig90_multi_agent_ai_debate_and_ensemble.png`. Tables: `results/wave146/summary.md`, `results/wave146/table_compact.md` (sprint workspace).
