# Findings — Multivalued (Ternary) Cooptation Triad under PyPhi 2.0 (n = 3, alphabet = (3, 3, 3))

**Study:** `org_frontier/studies/pyphi2_multivalued_triad_cooptation_n3/`
**Date:** 2026-12-28
**PyPhi targets:** `main` `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`) and PR #185 `20f48af6` (`2.0.0rc5.dev1306+g20f48af6b`).

## Hypothesis Verdicts

- **H1 (2026 deterministic collapse on ternary substrates):** CONFIRMED. At `eps = 0.0`, `mean phi_s = 0.0` across all four regimes under `IIT_4_0_2026`.
- **H2 (Ternary `reason_mod3` dominance at `eps = 0.10`):** CONFIRMED. Under `IIT_4_0_2026` at `eps = 0.10`, `reason_mod3` (`0.45600928`) > `inspiration_consensus` (`0.17904217`, 2.55x) > `blackmail_asymmetry` (`0.06318587`, 7.22x) > `threat_clamp` (`0.04721622`, 9.66x).
- **H3 (2026 compression on multivalued substrates):** CONFIRMED across all 16 ternary networks.
- **H4 (Ternary state-relabeling and unit-permutation invariance):** CONFIRMED. 0/32 cyclic state-relabeling failures (`0 -> 1 -> 2 -> 0`) and 0/32 unit-permutation failures on both `main` and PR #185; 0/32 grid discrepancies between `main` and PR #185.

## Performance Comparison (`main` vs PR #185)

| Target | Wall Time | Peak Traced Memory | Grid Diffs |
|---|---:|---:|---:|
| `main` (`bffcf18e`) | 83.296 s | 22.53 MB | baseline |
| PR #185 (`20f48af6`) | 35.863 s (2.32x faster) | 3.72 MB (6.06x lower) | 0 |
