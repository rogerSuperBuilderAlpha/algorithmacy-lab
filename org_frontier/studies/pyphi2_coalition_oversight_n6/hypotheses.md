# Pre-Committed Hypotheses — 6-Node Platform Oversight and Coalition Governance under PyPhi 2.0 (n = 6)

**Study path:** `org_frontier/studies/pyphi2_coalition_oversight_n6/`
**Date:** 2026-12-28
**PyPhi target:** `wmayner/pyphi` `main` at `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`), cross-checked against PR #185 (`20f48af6`) with runtime and peak memory profiling.

## Model

Six binary units representing a platform oversight and coalition governance architecture:
- Unit 0 (`P`, Principal)
- Unit 1 (`M`, Platform Mediator)
- Unit 2 (`A1`, Agent 1)
- Unit 3 (`A2`, Agent 2)
- Unit 4 (`W`, Independent Witness / Auditor)
- Unit 5 (`C`, Coalition / Regulator)

Four governance regimes (each with 3 inputs per unit forming a strongly connected 6-node directed graph):
1. `captured_hub`: conjunctive AND gate over each unit's 3 inputs (strict hierarchical compliance).
2. `split_blackmail`: asymmetric leverage gate `(in[0] and not in[2]) or (in[0] and in[1])`.
3. `quorum_coalition`: 2-of-3 majority quorum gate `sum(inputs) >= 2`.
4. `deliberative_parity`: 3-input parity / XOR gate `sum(inputs) % 2 == 1`.

Noise sweep: `eps in {0.0, 0.05, 0.10, 0.20}` (16 networks, all 64 states each = 1,024 states per formalism) under `IIT_4_0_2023` and `IIT_4_0_2026`.

## Hypotheses

- **H1 (2026 deterministic collapse at n = 6):** At `eps = 0.0`, `mean phi_s = 0.0` across all 4 regimes under `IIT_4_0_2026`.
- **H2 (2026 regime ordering at `eps = 0.10`):** Under `IIT_4_0_2026` at `eps = 0.10`, `deliberative_parity` yields the highest mean `phi_s` across all 64 states, exceeding `captured_hub`, `split_blackmail`, and `quorum_coalition`.
- **H3 (2026 compression):** For every network in the 16-network grid, `mean phi_s(2026) <= mean phi_s(2023) + 1e-9`.
- **H4 (Invariance and PR #185 parity + speedup):** Across 32 unit-permutation checks and 32 binary state-relabeling checks at `eps = 0.10`, `phi_s` is invariant to `1e-6`, and PR #185 runs faster than `main` while matching `phi_s` on all non-bug cases.
