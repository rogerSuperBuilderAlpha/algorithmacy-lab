# Pre-registered Hypotheses — Mixed-Arity Ternary Platform Cooptation under PyPhi 2.0 (n = 4, alphabet (3, 2, 2, 2))

**Study path:** `org_frontier/studies/pyphi2_multivalued_cooptation_n4/`
**Date:** 2026-12-29
**PyPhi targets:** `wmayner/pyphi` `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Design
A 4-unit mixed-arity substrate with alphabet `(3, 2, 2, 2)` (24 states): unit 0 is a ternary platform mediator `P in {0=threat, 1=neutral, 2=reason}` interacting with three binary agents `A0, A1, A2`. We sweep platform-agent coupling `c in {0.0, 0.25, 0.50, 0.75, 1.0}` across two coordination regimes (`reciprocal_reason` and `coercive_threat`) over all 24 states under both `IIT_4_0_2023` and `IIT_4_0_2026` (480 SIA evaluations + 16 unit-permutation and mixed-arity state-relabeling invariance checks).

## Hypotheses
- **H1 (Coupling-driven integration):** At full coupling `c = 1.0`, mean `phi_s` is strictly positive and strictly greater than at `c = 0.0` (decoupled platform) under both `IIT_4_0_2023` and `IIT_4_0_2026` in `reciprocal_reason`.
- **H2 (Regime asymmetry):** At `c = 1.0`, `reciprocal_reason` attains higher mean `phi_s` than `coercive_threat` under `IIT_4_0_2026`.
- **H3 (Zero integration when decoupled):** At `c = 0.0`, the ternary platform is causally decoupled from the three binary agents, so `phi_s = 0.0` across all 24 states under both regimes and both formalisms.
- **H4 (Mixed-arity invariance and cross-version parity):** All 16 permutation and mixed-arity state-relabeling invariance checks pass (`max |diff| < 1e-12`), and `main` and PR #185 agree on all 480 grid points (`max |diff| < 1e-12`).
