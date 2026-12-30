# Pre-Committed Hypotheses — Four-Mode Cooptation Triad under PyPhi 2.0 (n = 6)

**Study path:** `org_frontier/studies/pyphi2_cooptation_four_modes_n6/`
**Date:** 2026-12-28
**PyPhi target:** `wmayner/pyphi` `main` at `bffcf18e`, cross-checked against PR #185 (`20f48af6`) with runtime and peak memory profiling.

## Model

Six binary units forming a triadic platform-enforcer-agent system:
- Units 0, 1 (`P1`, `P2`): Platform core
- Units 2, 3 (`E1`, `E2`): Enforcers / mediators
- Units 4, 5 (`A1`, `A2`): Agents

Strongly connected directed topology (3 inputs per unit). Five coordination regimes representing the four modes of cooptation (threat, blackmail, inspiration, reason) plus a combined hybrid:
1. `threat`: 3-input conjunctive AND gate across all 6 units.
2. `blackmail`: asymmetric leverage gate (`a and (b or c)`, where `a` is the platform/enforcer veto input).
3. `inspiration`: 2-of-3 quorum majority gate across all 6 units.
4. `reason`: 3-input XOR parity gate across all 6 units.
5. `hybrid_cooptation`: mixed triad combining `threat` (units 0, 1), `inspiration` (units 2, 3), and `reason` (units 4, 5).

Grid: 5 regimes x 3 noise levels (`eps in {0.05, 0.10, 0.20}`) x 16 stratified states (indices `0, 4, 8, ..., 60`) x 2 formalisms (`IIT_4_0_2023`, `IIT_4_0_2026`) = 480 `n = 6` SIA evaluations per PyPhi target, plus 20 permutation and binary state-relabeling invariance checks.

## Hypotheses

- **H1 (Cooptation Mode Ordering):** Under `IIT_4_0_2026`, `reason` achieves higher mean `phi_s` than `threat` and `blackmail` at every noise level, and `hybrid_cooptation` sits strictly between `threat` and `reason`.
- **H2 (Differentiation Penalty on Coercive Regimes):** Under `IIT_4_0_2026`, the ratio `phi_s(2026) / phi_s(2023)` at low noise (`eps = 0.05`) is smaller for `threat` than for `reason`, reflecting stronger intrinsic differentiation collapse in coercive conjunctive dynamics.
- **H3 (Cross-Version Parity and Invariance):** `main` (`bffcf18e`) and PR #185 (`20f48af6`) agree to within `1e-12` on all 480 grid points, PR #185 is faster with lower peak memory, and all 20 permutation/relabeling invariance checks pass with zero failures.
