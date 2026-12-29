# Study 34: Progressive Platform Capture Scaling in a 6-Unit Deliberative Ring (n = 6)

**Pre-registered:** 2026-12-29 02:58 EST (written before execution)
**Targets:** PyPhi 2.0 `main` (`bffcf18e`) vs PR #185 (`20f48af6`)
**Formalisms:** `IIT_4_0_2023` and `IIT_4_0_2026`

## Design
A 6-unit deliberative parity ring where `k in {0, 1, 2, 3, 4, 5, 6}` units are progressively captured by a coercive platform (shifting from 2-neighbor parity `b[(u-1)%6] ^ b[(u+1)%6]` to threat-biased broadcast `0.85 * eps + 0.15 * p(b[0])`). Evaluated across 3 noise levels (`eps in {0.06, 0.12, 0.20}`), 4 stratified states (`0, 21, 42, 63`), and both formalisms (168 SIA evaluations + 7 bit-flip invariance checks).

## Pre-Registered Hypotheses
- **H1:** Under `IIT_4_0_2026`, `mean phi_s` decreases monotonically as `k` increases from `0` to `6`.
- **H2:** At `k = 6` (full capture), `mean phi_s` drops by >95% relative to `k = 0` under `IIT_4_0_2026`.
- **H3:** `main` (`bffcf18e`) and PR #185 (`20f48af6`) agree to within `1e-12` across all 168 SIA evaluations with 0/7 invariance failures, and PR #185 runs faster with lower peak memory.
