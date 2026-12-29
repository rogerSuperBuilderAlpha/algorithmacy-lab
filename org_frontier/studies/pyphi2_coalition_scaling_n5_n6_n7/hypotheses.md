# Pre-registered Hypotheses — Cross-Scale Cooptation Integration from n = 5 to n = 7 under PyPhi 2.0

**Study path:** `org_frontier/studies/pyphi2_coalition_scaling_n5_n6_n7/`
**Date:** 2026-12-29
**PyPhi targets:** `wmayner/pyphi` `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Design
A cross-scale comparison of ring-coupled cooptation architectures across system sizes `n in {5, 6, 7}` and three regimes (`reason_parity`, `blackmail_asym`, `threat_and`) with small deterministic per-unit noise heterogeneity (`eps_u = 0.08 + 0.004 * u`, breaking exact automorphism degeneracy while preserving regime structure). For each `(n, regime)`, we evaluate 8 stratified states under both `IIT_4_0_2023` and `IIT_4_0_2026` (144 SIA evaluations + 12 permutation and relabeling invariance checks across `n = 5, 6, 7`).

## Hypotheses
- **H1 (Cross-scale regime hierarchy):** Under `IIT_4_0_2026`, `reason_parity` attains strictly higher mean `phi_s` than `threat_and` at every scale `n in {5, 6, 7}`.
- **H2 (2026 cap on coercive threat):** At every scale `n in {5, 6, 7}` where `threat_and` has positive `phi_s`, `IIT_4_0_2023` mean `phi_s` strictly exceeds `IIT_4_0_2026` mean `phi_s`.
- **H3 (Invariance, parity, and PR #185 scaling speedup):** All 12 invariance checks pass (`max |diff| < 1e-12`), `main` and PR #185 agree on all 144 grid points (`max |diff| < 1e-12`), and PR #185 is faster with lower peak traced memory than `main`.
