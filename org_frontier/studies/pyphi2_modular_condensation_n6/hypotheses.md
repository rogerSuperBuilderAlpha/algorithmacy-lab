# Pre-registered Hypotheses — Modular Platform-User Condensation under PyPhi 2.0 (n = 6)

**Study path:** `org_frontier/studies/pyphi2_modular_condensation_n6/`
**Date:** 2026-12-28
**PyPhi targets:** `wmayner/pyphi` `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Design
A 6-unit binary substrate composed of two 3-unit modules: a platform core `{u0, u1, u2}` and a user collective `{u3, u4, u5}`. Cross-module coupling `c in {0.0, 0.2, 0.4, 0.6, 0.8, 1.0}` mixes intra-module dynamics with inter-module bridge inputs across two cooptation regimes (`reason_xor`, `threat_and`) at noise `eps = 0.08`, evaluated over 8 stratified states under both `IIT_4_0_2023` and `IIT_4_0_2026`. We compute full-system `phi_s`, `sub.maximal_complex(state)`, and `sub.complexes(state)` (condensation), plus 16 permutation and relabeling invariance checks.

## Hypotheses
- **H1 (Decoupled condensation):** At `c = 0.0`, full-system `phi_s = 0` for every state and regime, and `sub.complexes(state)` yields pairwise disjoint complexes of size at most 3.
- **H2 (Coupling transition in `reason_xor`):** In `reason_xor` under `IIT_4_0_2026`, mean full-system `phi_s` increases monotonically with `c` from `0.0` to `1.0`, and at `c = 1.0` the maximal complex has size 6 in at least half of tested states.
- **H3 (Regime ordering at full coupling):** At `c = 1.0` under `IIT_4_0_2026`, `reason_xor` achieves strictly higher mean full-system `phi_s` than `threat_and`.
- **H4 (Invariance and cross-version parity):** All 16 unit-permutation and binary-relabeling invariance checks pass (`max |diff| < 1e-12`), and `main` and PR #185 agree on all full-system `phi_s` grid points.
