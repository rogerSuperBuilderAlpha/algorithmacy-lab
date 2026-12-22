# Delegation Chains and Multi-Hop AI Agent Cascades ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 176 puts two AI agents, `S1` and `S2`, between two humans, `W` and `C`, and varies how strongly work is handed from one AI agent to the next.

## Design
60 exact 4-node systems on $(W, S1, S2, C)$ = 3 architectures × 4 gates × 5 delegation weights $d \in \{0.0, 0.25, 0.5, 0.75, 1.0\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`.

- **Noise:** $\mathrm{noisy}(x) = (1 - 2\varepsilon)x + \varepsilon$, $\varepsilon = 0.05$, applied after mixing.
- **Gates:** `LITERACY` $g = 0.5a + 0.5b$; `MAJORITY` $g = \mathrm{MAJ}(a, \text{self}, b)$; `XOR`; `COOPTIVE` $g = \mathrm{AND}(a, b)$. The lab defines no `COOPTIVE` gate elsewhere; it is implemented as AND, as in Wave 175.

The brief describes the architectures in words only, so the update rules below are modelling choices.

| Architecture | Rules |
|---|---|
| `serial_agent_chain` | $S1' = g(W, C)$; $S2' = S1$; $W' = (1-d)C + d\,S2$; $C' = (1-d)W + d\,S2$. Ring $W \to S1 \to S2 \to C \to W$; the direct human channel has weight $1-d$ and the AI output $S2$ has weight $d$. |
| `manager_worker_ai_hierarchy` | $S1' = g(W, S2)$ (planner reads $W$ and executor feedback); $S2' = d\,S1 + (1-d)\,g(S1, C)$ (executor follows the planner with weight $d$); $W' = S1$; $C' = S2$. |
| `verified_agent_handoff` | As `serial_agent_chain`, except $S2' = (1-d)S1 + d(0.5W + 0.5C)$: $W$ and $C$ inspect and gate the $S1 \to S2$ handoff with weight $d$. |

- At $d = 0$, `verified_agent_handoff` is identical to `serial_agent_chain`.
- Headline results use the minimal connectivity matrix inferred from each TPM. For these dense TPMs, `cm=None` gives the fully connected matrix, the same as `cm=ones`.

## Measures
- Exact stationary $\pi$ and the residual of $\pi P = \pi$; human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Main-complex support from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = all 4 nodes; `PURE_AI` = a non-empty subset of $\{S1, S2\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- Membership fractions: stationary mass of states in which a named complex ($\{W, S1, S2, C\}$, $\{W, C\}$, $\{S1, S2\}$, $\{W, S1\}$, $\{S2, C\}$, ...) is present, and mass in which it is the main complex.
- `TRUE_MACRO`: strict = resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$; lenient also counts `TIED_UNRESOLVED` states whose best candidate is macro.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$; $\alpha_{AI} = \alpha_{S1} + \alpha_{S2}$.
- **cm sensitivity:** `cm=ones` (which equals `cm=None`) vs minimal `cm` on all 60 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave176_delegation_chains_and_multi_hop_ai_agent_cascades.py`. Figure: `results/figures/fig120_delegation_chains_and_multi_hop_ai_agent_cascades.png`. Tables: `results/wave176/summary.md`, `results/wave176/table_compact.md` (sprint workspace).
