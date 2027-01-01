# Pre-Committed Hypotheses — 7-Node Federated Platform Governance and Scalability under PyPhi 2.0 (n = 7)

**Study path:** `org_frontier/studies/pyphi2_federated_platform_n7/`
**Date:** 2026-12-28
**PyPhi target:** `wmayner/pyphi` `main` at `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`), cross-checked against PR #185 (`20f48af6`) with runtime and peak memory profiling.

## Model

Seven binary units representing two 3-node sub-platforms federated through a shared oversight mediator:
- Unit 0 (`M`, Federated Mediator)
- Units 1, 2, 3 (`P1`, `A1`, `B1`: Sub-platform 1)
- Units 4, 5, 6 (`P2`, `A2`, `B2`: Sub-platform 2)

Three governance regimes (strongly connected 7-node directed graph, 3 inputs per unit):
1. `conjunctive_federation`: 3-input AND gate across all 7 units.
2. `majority_federation`: 2-of-3 quorum majority gate across all 7 units.
3. `parity_federation`: 3-input XOR parity gate across all 7 units.

Noise sweep: `eps in {0.05, 0.10, 0.20}` across 16 deterministic stratified states (spanning Hamming weights 0..7) per network under `IIT_4_0_2023` and `IIT_4_0_2026` (9 networks x 16 states x 2 formalisms = 288 `n = 7` SIA evaluations per PyPhi target).

## Hypotheses

- **H1 (Regime ordering at `n = 7` under 2026):** At `eps = 0.10`, `parity_federation` achieves higher mean `phi_s` than `majority_federation` and `conjunctive_federation`.
- **H2 (2026 compression at `n = 7`):** Across all 9 networks, `mean phi_s(2026) <= mean phi_s(2023) + 1e-9`.
- **H3 (PR #185 parity and memory/speed gain at `n = 7`):** PR #185 matches `main` to `1e-6` across all 18 grid cells while achieving faster wall time and lower peak traced memory.
