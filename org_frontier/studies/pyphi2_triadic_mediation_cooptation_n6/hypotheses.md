# Pre-registered Hypotheses — Triadic Mediation vs Direct Dyadic Coordination across Four Cooptation Modes (n = 6)

**Study path:** `org_frontier/studies/pyphi2_triadic_mediation_cooptation_n6/`
**Date:** 2026-12-29
**PyPhi targets:** `wmayner/pyphi` `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Design
A 6-unit substrate consisting of three principals (`u0, u1, u2`) and three mediating platform units (`u3, u4, u5`). We sweep mediation weight `m in {0.0, 0.25, 0.5, 0.75, 1.0}` from direct dyadic principal coordination (`m = 0.0`, passive mediators) to fully mediated triadic coordination (`m = 1.0`, principals coupled exclusively through the mediating ring `u0 -> u3 -> u1 -> u4 -> u2 -> u5 -> u0`), across four cooptation modes (`threat`, `blackmail`, `inspiration`, `reason`) with deterministic per-unit noise heterogeneity (`eps_u = 0.07 + 0.005 * u`). For each `(mode, m)`, we evaluate 8 stratified states under both `IIT_4_0_2023` and `IIT_4_0_2026` (320 SIA evaluations + 16 permutation and binary state-relabeling invariance checks).

## Hypotheses
- **H1 (Irreducible triadic emergence under mediation):** At `m = 0.0` (passive mediators), whole-system `phi_s` is `0.0` for every mode; at `m = 1.0` (fully mediated triadic ring), `reason` attains strictly positive mean `phi_s` under both formalisms.
- **H2 (Cooptation hierarchy under IIT 4.0 2026):** At `m = 1.0` under `IIT_4_0_2026`, `reason` attains strictly higher mean `phi_s` than `blackmail`, `inspiration`, and `threat`.
- **H3 (2026 differentiation penalty on disjunctive inspiration):** At `m = 1.0`, `inspiration` experiences a strict reduction in mean `phi_s` under `IIT_4_0_2026` compared to `IIT_4_0_2023`.
- **H4 (Invariance, parity, and PR #185 efficiency):** All 16 invariance checks pass (`max |diff| < 1e-12`), `main` and PR #185 agree on all 320 grid points (`max |diff| < 1e-12`), and PR #185 runs faster with lower peak traced memory than `main`.
