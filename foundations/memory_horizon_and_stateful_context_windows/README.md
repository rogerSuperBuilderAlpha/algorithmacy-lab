# Memory Horizon and Stateful Context Windows ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 152 asks how memory changes triadic coordination: whether algorithmic memory that outlasts human memory (or a private AI context register) shifts causal share to the AI and splits off a pure AI complex, whether a shared institutional ledger prevents that, and whether equal high memory keeps the triad integrated or freezes it into isolated self-loops.

## Design
115 exact systems: 75 three-node systems on $(W, S, C)$ and 40 four-node systems on $(W, S, M, C)$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`.

- **Noise:** $p_{\text{noisy}} = (1 - \varepsilon)p + \varepsilon(1 - p)$, with $\varepsilon = 0.05$, applied after mixing.
- **Base mediated triad:** $W' = S$, $C' = S$, $S' = g(W, C)$. `LITERACY` $g = 0.5W + 0.5C$; `AND`; `OR`; `XOR`; `MAJ` $g = \mathrm{MAJ}(W, S, C)$. This is the mediated-triad convention of Waves 134/146; it differs from the canonical `literacy_moderator`, where $S$ copies itself and humans use $C \wedge S$ / $W \wedge S$.

**Regime 1 — memory persistence (3-node).** Each node keeps its own previous state with probability $m$ and otherwise follows the base rule:
$W' = m_H W + (1 - m_H) S$, $C' = m_H C + (1 - m_H) S$, $S' = m_S S + (1 - m_S) g$.

| Regime | $m_H$ | $m_S$ |
|---|---|---|
| `ALGO_MEMORY_ASYMMETRY` | 0.1 | $0.0, 0.25, 0.5, 0.75, 0.9$ |
| `HUMAN_MEMORY_ASYMMETRY` | $0.0, 0.25, 0.5, 0.75, 0.9$ | 0.1 |
| `SYMMETRIC_MEMORY` | $m$ | $m$, same grid |

**Regime 2 — explicit register (4-node), retention $r \in \{0.1, 0.4, 0.7, 0.9\}$.**

| Architecture | $M'$ | $S'$ | $W', C'$ |
|---|---|---|---|
| `PRIVATE_AI_CONTEXT_REGISTER` | $rM + (1-r)S$ | $0.5g + 0.5M$ | $S$ (humans do not read $M$) |
| `SHARED_INSTITUTIONAL_MEMORY` | $rM + (1-r)\mathrm{MAJ}(W, S, C)$ | $0.5g + 0.5M$ | $0.5S + 0.5M$ (all read $M$) |

- The connectivity matrix is the minimal matrix inferred from each TPM.

## Measures
- Exact stationary $\pi$ and the residual of $\pi P = \pi$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`) of the full system.
- Main-complex support from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally.
  - `FULL` = all nodes.
  - `PURE_AI` = a non-empty subset of $\{S, M\}$.
  - `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$.
  - `MIXED` = any other non-empty complex; `EMPTY` = no complex.
  - The findings also report how often the joint complex $\{S, M\}$ appears.
- 3-node only: `TRUE_MACRO` (strict: resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$; lenient also counts `TIED_UNRESOLVED` states whose best candidate is macro), and the mass of states whose resolved macro complex has only singleton units.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_{\text{AI}} = \alpha_S + \alpha_M$ and $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` for all 40 four-node systems and the 3-node endpoints (70 reruns).

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave152_memory_horizon_and_stateful_context_windows.py`. Figure: `results/figures/fig96_memory_horizon_and_stateful_context_windows.png`. Tables: `results/wave152/summary.md`, `results/wave152/table_compact.md` (sprint workspace).
