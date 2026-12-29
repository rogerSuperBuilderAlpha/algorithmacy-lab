# Pre-registered Hypotheses — Mobius-Form Cooptation Boundary Crossing under PyPhi 2.0 (n = 6)

**Study path:** `org_frontier/studies/pyphi2_mobius_cooptation_n6/`
**Date:** 2026-12-29
**PyPhi targets:** `wmayner/pyphi` `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Design
A 6-unit binary system modeling Stark's Mobius-form platform-agent boundary: platform core `(P0, P1) = (0, 1)`, boundary interface `(B0, B1) = (2, 3)`, and agents `(A0, A1) = (4, 5)`. At Mobius twist `m = 0.0`, `{P0, P1, B0}` and `{B1, A0, A1}` form two disconnected 3-unit halves. As `m` increases across `{0.0, 0.25, 0.50, 0.75, 1.0}`, twisted boundary feedback couples `B0` to `A1` and `B1` to `P0`. We evaluate four cooptation modes (`threat`, `blackmail`, `inspiration`, `reason`) at noise `eps = 0.08` across 8 stratified states under both `IIT_4_0_2023` and `IIT_4_0_2026` (320 SIA evaluations + 16 permutation and relabeling invariance checks).

## Hypotheses
- **H1 (Mobius integration emergence):** At `m = 1.0`, `reason` and `inspiration` achieve strictly positive mean `phi_s`, strictly exceeding `m = 0.0` under both `IIT_4_0_2023` and `IIT_4_0_2026`.
- **H2 (Cooptation hierarchy under Mobius twist):** At `m = 1.0` under `IIT_4_0_2026`, `reason` achieves strictly higher mean `phi_s` than `threat`.
- **H3 (Zero integration when untwisted):** At `m = 0.0`, the two 3-unit halves are causally disconnected, so `phi_s = 0.0` across all four modes, all 8 states, and both formalisms.
- **H4 (Invariance and cross-version parity):** All 16 invariance checks pass on PR #185 (`max |diff| < 1e-12`), and `main` and PR #185 agree on all 320 grid points (`max |diff| < 1e-12`).
