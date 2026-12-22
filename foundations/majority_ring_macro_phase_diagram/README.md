# 2D Doping × Noise Macro Phase Diagram & Closed Goldilocks Island on $n=5$ Majority Rings

This foundations study maps the complete 2D stationary macro-emergence phase diagram over AND-dopant count $d \in \{0, 1, 2, 3, 4, 5\}$ and noise $\epsilon \in \{0.05, 0.10, 0.15\}$ on the 5-node majority ring under PyPhi 2.0 (`IIT_4_0_2026`, `pyphi.macro.complexes`, `FAMILIES`, 32-state stationary census):
1. **Closed Re-Entrant Goldilocks Macro Island ($d=0$):** Symmetric `majority_ring_n5` exhibits a finite closed macro island bounded by a discontinuous first-order onset at $\epsilon_c^{\text{lower}} = 0.06365 \pm 0.00015$ (`MICRO [[0]] -> TRUE_MACRO [[0,1]]`, `2.73x` jump across the 10-state $D_5$ orbit) and a continuous upper crossover at $\epsilon_c^{\text{upper}} = 0.1044 \pm 0.0004$ (`TRUE_MACRO [[0,1]] -> MICRO [[0],[1]]`).
2. **Universal Sparse-Doping Optimum ($d^* = 1$):** Across every noise level $\epsilon \in \{0.05, 0.10, 0.15\}$, stationary $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$ peaks sharply at single-node AND doping ($d^* = 1$) — obliterating the lower noise barrier (`20/32 TRUE_MACRO` already at $\epsilon=0.05$), setting an $n=5$ record **`20.11%` stationary `TRUE_MACRO` mass** at $\epsilon=0.10$, and falling `63.1x` by full conjunctive doping ($d=5$, `and_ring_n5`).

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/majority_ring_2d_doping_noise_macro_phase_diagram.json`.
