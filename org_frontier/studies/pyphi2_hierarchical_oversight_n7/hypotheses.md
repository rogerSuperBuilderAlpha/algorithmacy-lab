# Pre-Committed Hypotheses — 7-Unit Hierarchical Oversight and Regulator Cooptation under PyPhi 2.0 (n = 7)

**Study path:** `org_frontier/studies/pyphi2_hierarchical_oversight_n7/`
**Date:** 2026-12-28
**PyPhi target:** `wmayner/pyphi` `main` at `bffcf18e`, cross-checked against PR #185 (`20f48af6`) with runtime and peak memory profiling.

## Model

Seven binary units:
- Units 0..5 (`P1, P2, M1, M2, A1, A2`): 6-unit strongly connected platform-mediator-agent ring (3 inputs per unit).
- Unit 6 (`R`): External oversight regulator.

Coupling parameter `alpha in {0.0, 0.25, 0.50, 0.75, 1.0}` interpolates linearly between:
- `alpha = 0.0`: `R` is completely decoupled (autonomous noisy self-loop only; platform units ignore `R`).
- `alpha = 1.0`: `R` is bidirectionally coupled into the platform core (`P1`, `P2` read `R`, and `R` reads `P1, M1, A1`).

Two gate families (`majority`, `parity`), two noise levels (`eps in {0.08, 0.16}`), 16 stratified states (indices `0, 8, 16, ..., 120`), two formalisms (`IIT_4_0_2023`, `IIT_4_0_2026`) = 640 `n = 7` SIA evaluations plus 640 paired `n = 6` platform-subset SIA evaluations (`subset=(0,1,2,3,4,5)`) per PyPhi target.

## Hypotheses

- **H1 (Exclusion / Decoupling Boundary):** At `alpha = 0.0`, `phi_s(7-unit whole) == 0.0` across all 128 evaluations while `phi_s(6-unit platform)` is strictly positive in every regime.
- **H2 (Monotonic Integration under Regulator Coupling):** Mean `phi_s(7-unit whole)` increases monotonically with `alpha` from `0.0` to `1.0` across both gate families and formalisms.
- **H3 (Parity Cooptation Threshold and Cross-Version Parity):** `parity` achieves `mean phi_s(7) > mean phi_s(6)` at a lower or equal `alpha` than `majority`; `main` (`bffcf18e`) and PR #185 (`20f48af6`) agree to within `1e-12` on every grid point, with PR #185 faster and using less peak memory.
