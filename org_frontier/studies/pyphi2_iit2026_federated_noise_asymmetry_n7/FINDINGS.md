# Findings: Study 30 — Federated Platform Noise Asymmetry under IIT 4.0 (2026) (n = 7)

**Date:** 2026-12-29
**PyPhi targets:** `main` (`bffcf18ea`) vs PR #185 (`20f48af6b`)
**Evaluations:** 48 SIA evaluations (6 noise-asymmetry profiles x 4 states x 2 formalisms) + 4 unit-permutation invariance checks.

## Verification & Parity
- **Differential parity (`main` vs PR #185):** 0/48 differences (`max |delta phi_s| = 0.00e+0`, bit-for-bit identical; 0 `normalized_phi` diffs).
- **Invariance checks:** 0/4 failures on both `main` and PR #185.
- **Performance:** PR #185 ran in `127.03s` (`20.99 MB` peak) vs `main` `154.12s` (`18.03 MB` peak) — **1.21x faster**.

## Hypothesis Outcomes
- **H1 (Single federal stochastic unit rescues 7-unit integration) — CONFIRMED:** `triads_rigid_federal_noisy` (all 6 local triad units deterministic, only `F` at `eps = 0.08`) yields `phi_s = 0.120294 = -log2(0.92)` on all 4 states under `IIT_4_0_2026` (vs `0.439853` under `IIT_4_0_2023`).
- **H2 (`uniform_008` beats `federal_high_noise`) — CONFIRMED:** `uniform_008` (`0.378924`) > `federal_high_noise` (`0.348452`) > `local_high_noise` (`0.290923`).
- **H3 (Partial triad rigidity preserves substantial 2026 integration) — CONFIRMED (exceeded baseline):** `triad_A_rigid` (`0.420740`, 111% of `uniform_008`) and `federal_rigid` (`0.448720`, 118% of `uniform_008`) both exceed `uniform_008` because at `n = 7`, the 4 to 6 remaining stochastic units supply `>= 0.481` ibits of effect differentiation (above the partition cut), so differentiation ceases to bind while deterministic units sharpen specification.
