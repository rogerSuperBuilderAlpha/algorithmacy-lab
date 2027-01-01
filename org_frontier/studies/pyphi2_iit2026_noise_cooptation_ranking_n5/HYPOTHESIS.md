# Pre-Registered Hypotheses: Study 27 — IIT 4.0 (2026) Noise-Cooptation Ranking and Conjunctive Suppression (n = 5)

**Study ID:** `pyphi2_iit2026_noise_cooptation_ranking_n5`
**Date:** 2026-12-29
**Formalisms:** `IIT_4_0_2026` and `IIT_4_0_2023`
**PyPhi targets:** `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Setup
Five binary units (4 agents `A0..A3` + 1 platform mediator `M`) evaluated across four cooptation regimes:
- `pure_threat`: conjunctive unanimity (AND compliance with mediator sanction)
- `threat_blackmail`: asymmetric majority + punitive mediator lock-in
- `inspiration_reason`: mixed threshold + parity deliberation
- `pure_reason`: bidirectional parity/XOR deliberation ring with mediator

Noise sweep: `eps in (0.0, 0.005, 0.01, 0.03, 0.06, 0.10, 0.15, 0.20, 0.28, 0.35)` across 4 stratified states `[(0,0,0,0,0), (1,1,1,1,1), (1,0,1,0,1), (1,1,0,0,1)]` (160 state-regime-noise points x 2 formalisms = 320 SIA evaluations + 12 unit-permutation invariance checks).

## Hypotheses
- **H1 (Deterministic collapse):** At `eps = 0.0`, mean `phi_s = 0.0` across all 4 regimes under `IIT_4_0_2026`, while `IIT_4_0_2023` yields positive `phi_s` on integrated regimes.
- **H2 (Low-noise conjunctive suppression):** At `eps = 0.01`, `pure_reason` exceeds `pure_threat` by at least 10x in mean `phi_s` under `IIT_4_0_2026` (and at the unanimity state `(1,1,1,1,1)` by at least 50x), even when `IIT_4_0_2023` ranks `pure_threat` competitively.
- **H3 (Inverted-U noise optima differ by regime):** Every regime with nonzero `phi_s` exhibits a unimodal inverted-U curve over `eps` under `IIT_4_0_2026`, and `pure_threat` achieves its peak `phi_s` at a strictly higher noise `eps*` than `pure_reason`.
