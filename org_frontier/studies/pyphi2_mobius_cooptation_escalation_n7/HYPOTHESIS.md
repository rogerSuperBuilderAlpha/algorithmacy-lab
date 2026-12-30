# Study 32: Möbius Cooptation Escalation and Platform Absorption vs Splintering (n = 7)

**Pre-registered:** 2026-12-29 02:56 EST (written before execution)
**Targets:** PyPhi 2.0 `main` (`bffcf18e`) vs PR #185 (`20f48af6`)
**Formalism:** `IIT_4_0_2026`

## Design
A 6-unit deliberative parity ring (units `0..5`, each taking XOR of its two ring neighbors plus the 7th mediator unit with coupling weight `0.5`) paired with a 7th platform-mediator unit (unit `6`). Unit `6` and its influence on units `0..5` shift continuously along a 5-step cooptation spectrum `kappa in {0.0, 0.25, 0.50, 0.75, 1.0}` from pure deliberative parity mediation (`kappa = 0.0`) to coercive threat-lockin (`kappa = 1.0`, clamping toward 0). Evaluated across 3 noise levels (`eps in {0.06, 0.12, 0.20}`) and 4 stratified states (`0, 42, 85, 127`), computing both whole-system `phi_s(7)` and 6-unit sub-organization `phi_s(6)` (120 SIA evaluations + 5 bit-flip invariance checks).

## Pre-Registered Hypotheses
- **H1:** At `kappa = 0.0` (pure deliberative mediation), the 7-unit platform+org forms a unified whole (`mean phi_s(7) > mean phi_s(6)` across all three noise levels).
- **H2:** As `kappa` increases from `0.0` to `1.0`, `mean phi_s(7)` decreases monotonically and drops below `mean phi_s(6)` by `kappa = 1.0` (coercive cooptation splinters the 7-unit whole while the 6-unit sub-org retains higher integration).
- **H3:** `main` (`bffcf18e`) and PR #185 (`20f48af6`) agree to within `1e-12` across all 120 SIA evaluations with 0/5 invariance failures, and PR #185 runs faster with lower peak memory.
