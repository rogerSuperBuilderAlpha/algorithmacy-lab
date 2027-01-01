# Findings: Study 28 — Oversight Rigidity and Partial Determinism under IIT 4.0 (2026) (n = 6)

**Date:** 2026-12-29
**PyPhi targets:** `main` (`bffcf18ea`) vs PR #185 (`20f48af6b`)
**Evaluations:** 64 SIA evaluations (8 noise profiles x 4 states x 2 formalisms) + 8 unit-permutation invariance checks.

## Verification & Parity
- **Differential parity (`main` vs PR #185):** 63/64 exact matches; the single difference is an exact `normalized_phi` partition tie on `all_stochastic_008` at state `(1,1,0,1,0,1)` under `IIT_4_0_2023` (`normalized_phi = 0.062686210144` on both, where PR #185 selects the larger unnormalized `phi_s = 1.504469` vs `main` `1.128352`; under `IIT_4_0_2026` both give identical `phi_s = 0.721765`).
- **Invariance checks:** 0/8 failures on both `main` and PR #185.
- **Performance:** PR #185 ran in `49.60s` (`10.71 MB` peak) vs `main` `75.86s` (`15.19 MB` peak) — **1.53x faster** and **1.42x lower peak memory**.

## Hypothesis Outcomes
- **H1 (Single stochastic bottleneck rescues integration) — CONFIRMED:** With 5 of 6 units strictly deterministic, making only `P` or only `H` stochastic (`eps = 0.08`) rescues `phi_s > 0` under `IIT_4_0_2026` (mean `0.090221`; `0.120294 = -log2(0.92)` on 3/4 states, `0.0` on 1 state).
- **H2 (Distributed discretion beats concentrated discretion at fixed noise budget `0.48`) — CONFIRMED:**
  - `all_stochastic_008`: mean `phi_s = 0.541324`
  - `agents_rigid_governance_noisy` (`P, H` at `0.24`): mean `phi_s = 0.411971` (1.31x lower)
  - `concentrated_platform_048` (`P` at `0.48`): mean `phi_s = 0.021219` (**25.5x lower**)
- **H3 (Opposite directional effect of platform rigidity between 2023 and 2026) — REFUTED (both decreased):**
  - Locking `P` to deterministic (`platform_rigid` vs `all_stochastic_008`) reduced mean `phi_s` under `IIT_4_0_2026` (`0.451103` vs `0.541324`, -16.7%, as predicted) AND also reduced mean `phi_s` under `IIT_4_0_2023` (`0.870933` vs `1.128352`, -22.8%).

## Profile Table (PR #185 Mean `phi_s`)
| Profile | Mean `phi_s` (2026) | Mean `phi_s` (2023) | Mean `i_diff_c` | Mean `i_diff_e` |
|---|---:|---:|---:|---:|
| `all_deterministic` | 0.000000 | 2.000000 | 1.0000 | 0.0000 |
| `all_stochastic_008` | 0.541324 | 1.128352 | 1.7854 | 0.7218 |
| `platform_rigid` | 0.451103 | 0.870933 | 1.6711 | 0.6015 |
| `overseer_rigid` | 0.451103 | 0.870933 | 1.6711 | 0.6015 |
| `only_platform_stochastic_008` | 0.090221 | 1.079890 | 1.0000 | 0.1203 |
| `only_overseer_stochastic_008` | 0.090221 | 1.079890 | 1.0000 | 0.1203 |
| `agents_rigid_governance_noisy` | 0.411971 | 0.411971 | 1.3529 | 0.7919 |
| `concentrated_platform_048` | 0.021219 | 0.021219 | 1.0000 | 0.9434 |
