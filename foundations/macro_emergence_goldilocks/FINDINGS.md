# FINDINGS — Macro-Emergence Goldilocks Window & Centralization Obstruction ($n=3\dots 5$)

## Question
Which organizational architectures exhibit genuine spatial or spatiotemporal causal emergence (`TRUE_MACRO`) under PyPhi 2.0 (`pyphi.macro.complexes`, `IIT_4_0_2026`), and how does noise $\epsilon \in [0.02, 0.20]$ bound the emergence window?

## Results (`results/macro_emergence_goldilocks_n3_to_n5.json`)
1. **Multi-Tier Hierarchical Goldilocks Window (`hierarchy_and_n5`):** Exhibits genuine `TRUE_MACRO` spatial causal emergence inside a sharp low-noise window ($\epsilon \in [0.02, 0.05]$), reaching **`2.29x`** under `FAMILIES` (`0.1705 -> 0.3902`, collapsing the executive triad `[[0,1,2]]`) and **`2.55x`** under `EXHAUSTIVE(c=2)` (`0.0618 -> 0.1579`, collapsing leaf pairs `[[1,3]]`). At $\epsilon \ge 0.10$, macro emergence vanishes and the maximal complex contracts to the 3-node micro executive sub-complex `[[0],[1],[2]]`.
2. **Triadic Mediation Emergence (`ats_triad_mediator`, $n=3$):** Achieves `1.86x` (`FAMILIES`) / `1.91x` (`EXHAUSTIVE`) spatial `TRUE_MACRO` at $\epsilon=0.05$ with zero further gain from temporal grains $g=2, 3$.
3. **Centralization & Oscillator Obstruction:** `star_hub_and_n4` and `coupled_oscillator_n4` yield **`0%` emergence (`MICRO`)** across every noise level $\epsilon \in [0.02, 0.20]$, both `FAMILIES` and `EXHAUSTIVE`, and temporal update grains $g \in \{1, 2, 3\}$.
