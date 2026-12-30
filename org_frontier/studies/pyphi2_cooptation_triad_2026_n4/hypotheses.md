# Pre-registered Hypotheses — Cooptation Regimes in a Mediated Triad under PyPhi 2.0 (n = 4)

**Study path:** `org_frontier/studies/pyphi2_cooptation_triad_2026_n4/`
**Date:** 2026-12-28
**PyPhi target:** `wmayner/pyphi` `main` at `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`), cross-checked against PR #185 (`20f48af6`).

## Model
Four-node mediated coordination system `(P, A, M, R)` = Principal, Agent, Platform Mediator, Audit/Rule:
- Four cooptive coordination regimes parameterized by the mediator and rule update mechanisms:
  1. `coercive_and` (threat / conjunctive lock): every unit requires conjunctive agreement of its inputs.
  2. `blackmail_asym` (asymmetric veto): Principal and Platform couple via conditional veto (`M` fires on `P & (A | R)`, `A` fires on `M & ~R`), breaking symmetry.
  3. `inspirational_maj` (majority / correlated amplification): every unit follows 2-of-3 majority of its neighbors.
  4. `reasoned_xor` (parity / responsive differentiation): every unit computes parity (XOR) of its inputs.
- Noise sweep: `eps in {0.0, 0.01, 0.05, 0.10, 0.20, 0.35, 0.50}` (28 unique 4-node networks).
- Measurements: exact `phi_s` (all 16 states) AND full Phi-structure `big_phi`, distinction count, and relation count on canonical engaged states `(1,1,1,1)` and `(1,0,1,0)` under both `IIT_4_0_2023` and `IIT_4_0_2026`.

## Hypotheses
- **H1 (System vs structure decoupling under 2026):** At `eps = 0.0`, `IIT_4_0_2026` sets `phi_s = 0` across all 4 regimes while `big_phi > 0` persists on engaged states.
- **H2 (Regime separation under noise):** Under `IIT_4_0_2026` at `eps = 0.10`, `reasoned_xor` achieves higher mean `phi_s` than `coercive_and` and `inspirational_maj`.
- **H3 (Exact `big_phi == sum_phi_d + sum_phi_r` and ANALYTICAL vs CONCRETE parity):** Across all 28 networks and both formalisms, `|big_phi - (sum_phi_d + sum_phi_r)| < 1e-6` and `ANALYTICAL` matches `CONCRETE` relations to `< 1e-6`.
- **H4 (Invariance):** Unit permutation and binary state relabeling preserve `phi_s` and `big_phi` on all positive-`phi_s` engaged states (any violation logged as a PyPhi issue).
