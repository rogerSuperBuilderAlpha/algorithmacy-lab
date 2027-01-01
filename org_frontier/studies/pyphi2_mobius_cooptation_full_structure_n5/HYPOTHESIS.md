# Study 33: Full Cause-Effect Structure of Stark's Möbius Cooptation Factors (n = 5)

**Pre-registered:** 2026-12-29 02:58 EST (written before execution)
**Targets:** PyPhi 2.0 `main` (`bffcf18e`) vs PR #185 (`20f48af6`)
**Formalisms:** `IIT_4_0_2023` and `IIT_4_0_2026`

## Design
Full `pyphi.analyze()` cause-effect structures (`phi_s`, `big_phi`, `n_dist`, `n_rel`) on a 5-unit mediated organization across 5 cooptation profiles (`pure_threat`, `pure_blackmail`, `pure_inspiration`, `pure_reason`, and `mobius_composite` = equal blend of all four), 2 noise levels (`eps in {0.08, 0.16}`), 4 stratified states (`0, 10, 21, 31`), and both formalisms (80 full `analyze()` evaluations + 5 bit-flip invariance checks).

## Pre-Registered Hypotheses
- **H1:** Under `IIT_4_0_2026`, `pure_reason` produces the largest mean `big_phi` and `n_dist`, while `pure_threat` collapses to `big_phi = 0` (or near-zero `phi_s < 0.01`).
- **H2:** `mobius_composite` sustains strictly positive `big_phi` and `n_dist` under `IIT_4_0_2026` (exceeding both `pure_threat` and `pure_blackmail`), demonstrating how cooptation preserves partial structural integration while diluting deliberative reason.
- **H3:** `main` (`bffcf18e`) and PR #185 (`20f48af6`) agree to within `1e-10` on `phi_s`, `big_phi`, `n_dist`, and `n_rel` across all 80 full-structure evaluations with 0/5 invariance failures, and PR #185 runs faster with lower peak memory.
