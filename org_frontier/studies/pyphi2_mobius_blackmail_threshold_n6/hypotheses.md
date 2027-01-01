# Pre-registered Hypotheses — Mobius Blackmail-to-Reason Phase Transition (n = 6)

**Study path:** `org_frontier/studies/pyphi2_mobius_blackmail_threshold_n6/`
**Date:** 2026-12-29
**PyPhi targets:** `wmayner/pyphi` `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Design
A 6-unit Mobius-ring cooptation substrate interpolating continuously along a single control parameter `lam in {0.0, 0.25, 0.5, 0.75, 1.0}` from asymmetric blackmail/coercion (`lam = 0.0`, where one dominant hub forces asymmetric AND/threshold compliance on two subsets) to symmetric parity-reason coordination (`lam = 1.0`). We evaluate 3 noise levels (`eps in {0.05, 0.12, 0.22}`) x 4 canonical states under both `IIT_4_0_2023` and `IIT_4_0_2026` (120 SIA evaluations plus 10 bit-flip invariance checks on both `main` and PR #185).

## Hypotheses
- **H1 (Monotonic rise from blackmail to reason under IIT 4.0 2026):** At `eps = 0.12`, mean `phi_s` under `IIT_4_0_2026` increases monotonically as `lam` moves from `0.0` (pure blackmail) to `1.0` (pure reason).
- **H2 (Threshold sharpness):** The transition from `lam = 0.0` to `lam = 1.0` under `IIT_4_0_2026` spans at least an order of magnitude (>= 10x) in mean `phi_s` at `eps = 0.05`.
- **H3 (Cross-version parity, invariance, and PR #185 efficiency):** `main` and PR #185 agree on all 120 SIA evaluations (`max |diff| < 1e-12`), 0 / 10 bit-flip invariance failures occur, and PR #185 runs faster with lower peak traced memory.
