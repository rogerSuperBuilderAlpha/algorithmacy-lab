# Pre-registered Hypotheses — Coalition Defection and Oversight Resilience (n = 6)

**Study path:** `org_frontier/studies/pyphi2_coalition_defection_resilience_n6/`
**Date:** 2026-12-29
**PyPhi targets:** `wmayner/pyphi` `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Design
A 6-unit platform-coalition oversight substrate consisting of 1 platform hub (`P`, unit 0), 2 oversight auditors (`O1, O2`, units 1, 2), and 3 coalition agents (`A1, A2, A3`, units 3, 4, 5). Cooperative agents coordinate via parity-reason coupling with the platform and auditors; defecting agents switch to unilateral self-preserving lock-in (copying their own state under threat). We sweep the number of defecting agents `d in {0, 1, 2, 3}`, oversight enforcement strength `gamma in {0.2, 0.5, 0.8}`, and 4 representative states under both `IIT_4_0_2023` and `IIT_4_0_2026` (96 SIA evaluations plus 16 binary bit-flip invariance checks on both `main` and PR #185).

## Hypotheses
- **H1 (Defection collapse of integrated coordination):** Under `IIT_4_0_2026` at moderate oversight (`gamma = 0.5`), mean `phi_s` decreases monotonically as the defection count `d` increases from `0` to `3`.
- **H2 (Oversight buffering under single-agent defection):** Under `IIT_4_0_2026` with `d = 1`, strong oversight (`gamma = 0.8`) maintains strictly higher mean `phi_s` than weak oversight (`gamma = 0.2`).
- **H3 (Cross-version parity, invariance, and PR #185 efficiency):** `main` and PR #185 agree on all 96 SIA evaluations (`max |diff| < 1e-12`), 0 / 16 bit-flip invariance failures occur, and PR #185 runs faster with lower peak traced memory.
