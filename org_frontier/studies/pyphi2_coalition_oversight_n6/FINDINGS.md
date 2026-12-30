# Findings — 6-Node Platform Oversight and Coalition Governance under PyPhi 2.0 (n = 6)

**Study:** `org_frontier/studies/pyphi2_coalition_oversight_n6/`
**Date:** 2026-12-28
**PyPhi targets:** `main` `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`) and PR #185 `20f48af6` (`2.0.0rc5.dev1306+g20f48af6b`).

## Hypothesis Verdicts

- **H1 (2026 deterministic collapse at n = 6):** CONFIRMED. At `eps = 0.0`, `mean phi_s = 0.0` across all four regimes under `IIT_4_0_2026`.
- **H2 (2026 regime ordering at `eps = 0.10`):** CONFIRMED. Under `IIT_4_0_2026` at `eps = 0.10`, `deliberative_parity` (`0.45600928`) exceeds `quorum_coalition` (`0.07413649`, 6.15x), `split_blackmail` (`0.00819030`, 55.68x), and `captured_hub` (`0.00042818`, 1,065.0x).
- **H3 (2026 compression):** CONFIRMED across all 16 networks (`mean phi_s(2026) <= mean phi_s(2023)`).
- **H4 (Invariance and PR #185 parity + speedup):** CONFIRMED. 0/32 unit-permutation failures and 0/32 binary state-relabeling failures on both `main` and PR #185; 0/32 grid discrepancies between `main` and PR #185.

## Performance Comparison (`main` vs PR #185)

| Target | Wall Time | Peak Traced Memory | Grid Diffs |
|---|---:|---:|---:|
| `main` (`bffcf18e`) | 318.304 s | 28.94 MB | baseline |
| PR #185 (`20f48af6`) | 256.428 s (1.24x faster) | 11.04 MB (2.62x lower) | 0 |
