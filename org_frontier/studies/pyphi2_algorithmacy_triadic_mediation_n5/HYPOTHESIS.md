# Pre-Registered Hypotheses: Study 39 (Triadic Mediation and Algorithmacy, n=5)

**Date:** 2026-12-29
**Status:** Pre-registered before execution
**System size:** n = 5 binary units (A0=0, A1=1, M=2, E0=3, E1=4)
**Formalisms:** iit4_2026 (primary), iit4_2023 (secondary comparison)
**Targets:** wmayner/pyphi main (bffcf18e) and PR #185 (20f48af6)

## Design

We compare three 5-unit coordination regimes across noise eps in {0.05, 0.10, 0.15, 0.20} and 4 canonical states ((0,0,0,0,0), (1,0,0,0,0), (1,0,1,0,1), (1,1,1,1,1)):

1. `dyadic_oracy`: direct parity coupling within (A0, A1) and (E0, E1), with mediator M weakly coupled across the boundary.
2. `moderated_literacy`: transparent symbolic mediator M computes parity of (A0, A1) and feeds back symmetrically to (A0, A1, E0, E1), while (E0, E1) close the loop symmetrically onto M.
3. `cooptive_algorithmacy`: opaque triadic platform M mediates all cross-agent coordination (no direct A0-A1 edge) and exerts asymmetric override (cooptive capture) over (E0, E1) and (A0, A1).

Total evaluations: 3 regimes x 4 eps x 4 states = 48 full `pyphi.analyze()` calls under `iit4_2026`, plus 6 unit-permutation invariance checks.

## Pre-Registered Hypotheses

- **H1 (Transparent mediation exceeds cooptive mediation):** Under `iit4_2026`, `moderated_literacy` achieves higher mean `phi_s` and higher mean `big_phi` than `cooptive_algorithmacy` across all noise levels eps in {0.05, 0.10, 0.15, 0.20}.
- **H2 (Platform centrality under cooptation):** `cooptive_algorithmacy` concentrates a strictly larger fraction of total distinction `phi` on mechanisms containing the mediator unit M (unit 2) than `dyadic_oracy`.
- **H3 (Cross-version parity and invariance):** `main` (bffcf18e) and PR #185 (20f48af6) agree to within 1e-12 on all 48 `phi_s` and `big_phi` evaluations, with 0 unit-permutation invariance failures.
