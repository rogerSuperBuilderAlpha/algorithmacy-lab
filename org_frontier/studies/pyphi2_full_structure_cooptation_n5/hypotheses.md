# Pre-Committed Hypotheses — Full Phi-Structure (Big Phi, Distinctions, Relations) of 5-Node Möbius Cooptation under PyPhi 2.0 (n = 5)

**Study path:** `org_frontier/studies/pyphi2_full_structure_cooptation_n5/`
**Date:** 2026-12-28
**PyPhi target:** `wmayner/pyphi` `main` at `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`), cross-checked against PR #185 (`20f48af6`) with runtime and peak memory profiling.

## Model

Uses the 5-node Möbius cooptation architecture (`P, A, M, W, R`) from `pyphi2_mobius_cooptation_n5` across the four regimes (`threat_and`, `blackmail_asym`, `inspiration_maj`, `reason_xor`) at noise levels `eps in {0.05, 0.10, 0.20}` (12 networks). Instead of computing only `phi_s`, this study computes the full `PhiStructure` (`phi_s`, `big_phi`, `n_distinctions`, `sum_phi_d`, `sum_phi_r`) under both `IIT_4_0_2023` and `IIT_4_0_2026` across 6 canonical governance states per network (72 state-network evaluations per formalism = 144 full n=5 structures):
- `(0,0,0,0,0)` (all-off)
- `(1,1,1,1,1)` (all-on)
- `(1,0,1,0,1)` (alternating)
- `(0,0,1,0,0)` (mediator-only)
- `(0,1,0,1,1)` (coalition/witness)
- `(1,1,0,1,0)` (principal-agent-witness)

## Hypotheses

- **H1 (Full structure regime ordering at `eps = 0.10` under 2026):** `reason_xor` yields higher mean `big_phi` than `threat_and`, `blackmail_asym`, and `inspiration_maj`.
- **H2 (Relations dominance when `big_phi > 0`):** For every evaluated state with `n_distinctions >= 4`, relational integration `sum_phi_r` exceeds distinction sum `sum_phi_d`.
- **H3 (2026 structural compression):** Across all 12 networks, mean `big_phi(2026) <= mean big_phi(2023) + 1e-6`.
- **H4 (PR #185 exact parity and speedup):** PR #185 reproduces `big_phi` and `n_distinctions` on all non-bug states while running faster than `main`.
