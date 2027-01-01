# Pre-Registered Hypotheses: Study 30 — Federated Platform Noise Asymmetry under IIT 4.0 (2026) (n = 7)

**Study ID:** `pyphi2_iit2026_federated_noise_asymmetry_n7`
**Date:** 2026-12-29
**Formalisms:** `IIT_4_0_2026` and `IIT_4_0_2023`
**PyPhi targets:** `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Setup
Seven binary units forming two local triads (`A0, A1, A2` and `B0, B1, B2`) linked by a federal mediator `F` (unit 6):
- Local triad A: `A0 = A2 ^ F`, `A1 = A0 ^ A2`, `A2 = A1 ^ F`
- Local triad B: `B0 = B2 ^ F`, `B1 = B0 ^ B2`, `B2 = B1 ^ F`
- Federal mediator `F`: `F = A0 ^ A1 ^ B0 ^ B1`

Six noise-asymmetry profiles (at `eps = 0.08` baseline):
1. `uniform_008`: all 7 units at `0.08`
2. `federal_rigid`: triads at `0.08`, `F` strictly deterministic (`0.0`)
3. `triad_A_rigid`: Triad A strictly deterministic (`0.0`), Triad B + `F` at `0.08`
4. `triads_rigid_federal_noisy`: all 6 local units deterministic (`0.0`), only `F` at `0.08`
5. `local_high_noise`: local triads at `0.16`, `F` at `0.04`
6. `federal_high_noise`: local triads at `0.04`, `F` at `0.16`

Evaluated across 4 states `[(0,0,0,0,0,0,0), (1,0,1,0,1,0,1), (1,1,0,1,0,0,1), (0,1,1,1,1,0,0)]` x 2 formalisms = 48 SIA evaluations + 4 permutation invariance checks.

## Hypotheses
- **H1 (Single federal stochastic unit rescues 7-unit integration):** `triads_rigid_federal_noisy` yields `phi_s > 0` under `IIT_4_0_2026`, bounded above by `-log2(1 - 0.08) = 0.120294`.
- **H2 (Local noise outperforms federal noise at matched mean noise):** Under `IIT_4_0_2026`, `uniform_008` achieves strictly higher mean `phi_s` than `federal_high_noise` (where a noisy federal bridge degrades cross-triad specification).
- **H3 (Partial triad rigidity preserves substantial 2026 integration):** `triad_A_rigid` retains at least 40% of `uniform_008` mean `phi_s` under `IIT_4_0_2026` because the 4 stochastic units (`B0..B2, F`) still supply `4 * (-log2(0.92)) = 0.481` ibits of effect differentiation.
