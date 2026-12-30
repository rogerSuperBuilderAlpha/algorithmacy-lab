# Pre-Committed Hypotheses — 6-Node Asymmetric Cooptation Spectrum under PyPhi 2.0 (n = 6)

**Study path:** `org_frontier/studies/pyphi2_cooptation_asymmetry_n6/`
**Date:** 2026-12-28
**PyPhi target:** `wmayner/pyphi` `main` at `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`), cross-checked against PR #185 (`20f48af6`) with runtime and peak memory profiling.

## Model

Six binary units representing a Möbius-style platform cooptation architecture combining threat, blackmail, inspiration, and reason:
- Unit 0 (`P`, Platform Principal)
- Unit 1 (`M`, Algorithmic Mediator)
- Unit 2 (`I`, Institutional Partner)
- Unit 3 (`A1`, Agent 1)
- Unit 4 (`A2`, Agent 2)
- Unit 5 (`O`, Outside Observer / Public)

Each unit receives 3 directed inputs forming a strongly connected 6-node graph. Four cooptation-spectrum regimes:
1. `pure_threat`: all units use 3-input conjunctive AND (coercive unanimity).
2. `threat_blackmail_blend`: Principal, Mediator, and Institution use asymmetric leverage `(a and not c) or (a and b)`; Agents and Observer use AND.
3. `inspiration_reason_blend`: Principal, Mediator, and Institution use 2-of-3 quorum majority; Agents and Observer use 3-input XOR (deliberative reason).
4. `pure_reason_parity`: all units use 3-input XOR parity.

Noise sweep: `eps in {0.0, 0.05, 0.10, 0.20}` (16 networks, all 64 states each = 1,024 states per formalism) under `IIT_4_0_2023` and `IIT_4_0_2026`.

## Hypotheses

- **H1 (2026 deterministic collapse):** At `eps = 0.0`, `mean phi_s = 0.0` across all four regimes under `IIT_4_0_2026`.
- **H2 (Monotonic cooptation spectrum at `eps = 0.10` under 2026):** Mean `phi_s` increases strictly along the spectrum `pure_threat < threat_blackmail_blend < inspiration_reason_blend < pure_reason_parity`.
- **H3 (2026 compression):** Across all 16 networks, `mean phi_s(2026) <= mean phi_s(2023) + 1e-9`.
- **H4 (Invariance and PR #185 parity + speedup):** Across 24 unit-permutation checks and 24 binary state-relabeling checks at `eps = 0.10`, `phi_s` is invariant to `1e-6`, and PR #185 matches `main` while running faster with lower peak memory.
