# Pre-Registered Hypotheses: Study 28 — Oversight Rigidity and Partial Determinism under IIT 4.0 (2026) (n = 6)

**Study ID:** `pyphi2_iit2026_oversight_rigidity_collapse_n6`
**Date:** 2026-12-29
**Formalisms:** `IIT_4_0_2026` and `IIT_4_0_2023`
**PyPhi targets:** `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Setup
Six binary units: 4 operational agents (`A0..A3`), 1 algorithmic platform (`P`, unit 4), and 1 human overseer (`H`, unit 5), coupled in an irreducible deliberation-and-oversight topology:
- `A0..A3`: each agent updates via XOR of its ring neighbor and the platform `P` (with `A0, A2` also modulated by overseer `H` via majority/XOR)
- `P`: parity of `(A0, A1, A2, H)`
- `H`: parity of `(A1, A3, P)`

Six per-unit noise profiles (fixing total noise budget `sum(eps_u) = 0.48` where applicable):
1. `all_deterministic`: `(0, 0, 0, 0, 0, 0)`
2. `all_stochastic_008`: `(0.08, 0.08, 0.08, 0.08, 0.08, 0.08)` (sum = 0.48)
3. `platform_rigid`: `(0.08, 0.08, 0.08, 0.08, 0.0, 0.08)` (only `P` deterministic)
4. `overseer_rigid`: `(0.08, 0.08, 0.08, 0.08, 0.08, 0.0)` (only `H` deterministic)
5. `only_platform_stochastic_008`: `(0, 0, 0, 0, 0.08, 0)` (5 of 6 units deterministic, only `P` noisy)
6. `concentrated_platform_048`: `(0, 0, 0, 0, 0.48, 0)` (entire 0.48 noise budget concentrated on `P`)
7. `only_overseer_stochastic_008`: `(0, 0, 0, 0, 0, 0.08)` (5 of 6 units deterministic, only `H` noisy)
8. `agents_rigid_governance_noisy`: `(0, 0, 0, 0, 0.24, 0.24)` (sum = 0.48 split across `P` and `H`)

Evaluated across 4 states `[(0,0,0,0,0,0), (1,0,1,0,1,0), (1,1,0,1,0,1), (0,1,1,0,1,1)]` x 2 formalisms = 64 SIA evaluations + 8 permutation invariance checks.

## Hypotheses
- **H1 (Single stochastic bottleneck rescues integration):** `only_platform_stochastic_008` and `only_overseer_stochastic_008` yield strictly positive `phi_s > 0` under `IIT_4_0_2026`, bounded above by `-log2(1 - 0.08) = 0.120294` ibits.
- **H2 (Distributed discretion beats concentrated discretion at fixed noise budget):** At total noise budget `0.48`, `all_stochastic_008` achieves strictly higher mean `phi_s` under `IIT_4_0_2026` than both `agents_rigid_governance_noisy` and `concentrated_platform_048`.
- **H3 (Opposite directional effect of algorithmic rigidity between 2023 and 2026):** Locking the platform `P` to deterministic execution (`platform_rigid` vs `all_stochastic_008`) *decreases* mean `phi_s` under `IIT_4_0_2026` (by reducing effect/cause differentiation), whereas it *increases* mean `phi_s` under `IIT_4_0_2023` (by sharpening specification).
