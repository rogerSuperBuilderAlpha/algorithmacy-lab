# Pre-registered Hypotheses — Stochastic Resonance and Noise Curves across Cooptation Regimes under PyPhi 2.0 (n = 5)

**Study path:** `org_frontier/studies/pyphi2_noise_resonance_cooptation_n5/`
**Date:** 2026-12-28
**PyPhi targets:** `wmayner/pyphi` `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Design
A 5-unit binary ring across four cooptation regimes (`reason_xor`, `inspiration_maj`, `blackmail_asym`, `threat_and`), sweeping independent channel noise `eps in {0.005, 0.02, 0.05, 0.10, 0.15, 0.25, 0.35, 0.45}` over 8 stratified states under both `IIT_4_0_2023` and `IIT_4_0_2026` (512 SIA evaluations + 16 permutation and binary-relabeling invariance checks).

## Hypotheses
- **H1 (Interior noise peak under `IIT_4_0_2026`):** Under `IIT_4_0_2026`, mean `phi_s` attains its maximum at an interior noise level (`0.02 <= eps <= 0.25`) rather than at `eps = 0.005` for at least two of the four regimes.
- **H2 (High-noise collapse):** At `eps = 0.45`, mean `phi_s` is strictly lower than at `eps = 0.10` for all four regimes under both `IIT_4_0_2023` and `IIT_4_0_2026`.
- **H3 (Formalism divergence at low noise):** Under `IIT_4_0_2023`, `reason_xor` attains its highest mean `phi_s` at the lowest noise `eps = 0.005`.
- **H4 (Invariance and cross-version parity):** All 16 invariance checks pass on PR #185 (`max |diff| < 1e-12`), and `main` and PR #185 agree on all 512 grid points (`max |diff| < 1e-12`).
