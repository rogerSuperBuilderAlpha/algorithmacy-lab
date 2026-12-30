# Pre-registered Hypotheses — Platform Capture and Regulatory Asymmetry (n = 7)

**Study path:** `org_frontier/studies/pyphi2_platform_capture_asymmetry_n7/`
**Date:** 2026-12-29
**PyPhi targets:** `wmayner/pyphi` `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Design
A 7-unit platform-governance substrate with 1 platform hub (`P`, unit 0), 2 regulators (`R1, R2`, units 1, 2), and 4 platform users (`U1..U4`, units 3..6). We compare three governance regimes:
1. `symmetric_reason`: bidirectional parity-reason coordination among platform, regulators, and users.
2. `regulatory_capture`: regulators mirror the platform hub while users retain parity coupling with peers and the platform.
3. `coercive_lockin`: platform enforces unilateral threshold/AND lock-in over regulators and users.

We evaluate 3 noise levels (`eps in {0.06, 0.14, 0.24}`) x 4 representative states under `IIT_4_0_2026` (36 `n = 7` SIA evaluations plus 6 bit-flip invariance checks on both `main` and PR #185).

## Hypotheses
- **H1 (Governance ordering under IIT 4.0 2026):** Mean `phi_s` follows `symmetric_reason > regulatory_capture > coercive_lockin` across all noise levels.
- **H2 (Noise degradation of integrated governance):** Under `symmetric_reason`, mean `phi_s` decreases monotonically as noise `eps` increases from `0.06` to `0.24`.
- **H3 (Cross-version parity, invariance, and PR #185 scaling at n = 7):** `main` and PR #185 agree on all 36 evaluations (`max |diff| < 1e-12`), 0 / 6 bit-flip invariance failures occur, and PR #185 runs faster with lower peak traced memory.
