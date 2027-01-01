# Pre-registered Hypotheses — Micro-to-Macro Coarse-Graining Emergence across Cooptation Regimes (n = 6 micro to n = 3 macro)

**Study path:** `org_frontier/studies/pyphi2_macro_coarse_grain_n6/`
**Date:** 2026-12-29
**PyPhi targets:** `wmayner/pyphi` `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Design
A 6-unit micro substrate organized into three two-unit blocks `(0,1)`, `(2,3)`, `(4,5)` coupled in a ring through four cooptation regimes (`threat_and`, `blackmail_asym`, `inspiration_or`, `reason_parity`) across three noise levels (`eps in {0.05, 0.12, 0.22}`) and four micro states. We compare micro `phi_s` against two 3-unit binary macro coarse-grainings (`or_macro`: `on_counts=(1,2)`; `and_macro`: `on_counts=(2,)`) under both `IIT_4_0_2023` and `IIT_4_0_2026` (192 micro/macro evaluation pairs).

## Hypotheses
- **H1 (Macro emergence under block-structured cooptation):** Under `or_macro` and `IIT_4_0_2026`, `reason_parity`, `blackmail_asym`, and `threat_and` each attain strictly higher mean macro `phi_s` than micro `phi_s`.
- **H2 (2026 differentiation cap at the macro scale):** For every regime with positive macro `phi_s`, `IIT_4_0_2023` mean macro `phi_s` strictly exceeds `IIT_4_0_2026` mean macro `phi_s`.
- **H3 (Cross-version parity and PR #185 efficiency):** `main` and PR #185 agree on all 192 micro and macro evaluations (`max |diff| < 1e-12`), and PR #185 runs faster with lower peak traced memory.
