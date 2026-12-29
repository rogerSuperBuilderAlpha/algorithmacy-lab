# Findings — 6-Node Asymmetric Cooptation Spectrum under PyPhi 2.0 (n = 6)

**Study:** `org_frontier/studies/pyphi2_cooptation_asymmetry_n6/`
**Date:** 2026-12-28
**PyPhi targets:** `main` `bffcf18e` (`2.0.0rc5.dev338+gbffcf18ea`) and PR #185 `20f48af6` (`2.0.0rc5.dev1306+g20f48af6b`).

## Hypothesis Verdicts

- **H1 (2026 deterministic collapse):** CONFIRMED. At `eps = 0.0`, `mean phi_s = 0.0` across all four regimes under `IIT_4_0_2026`.
- **H2 (Monotonic cooptation spectrum at `eps = 0.10` under 2026):** CONFIRMED. Mean `phi_s` increases strictly along the four-step spectrum: `pure_threat` (`0.00042818`) < `threat_blackmail_blend` (`0.00583273`, 13.62x) < `inspiration_reason_blend` (`0.17162651`, 400.8x) < `pure_reason_parity` (`0.45600928`, 1,065.0x).
- **H3 (2026 compression):** CONFIRMED across all 16 networks (`mean phi_s(2026) <= mean phi_s(2023)`, 0 violations).
- **H4 (Invariance and PR #185 parity + speedup):** CONFIRMED. 0/24 unit-permutation failures and 0/24 binary state-relabeling failures on both `main` and PR #185; 0/32 grid discrepancies between `main` and PR #185.

## Performance Comparison (`main` vs PR #185)

| Target | Wall Time | Peak Traced Memory | Grid Diffs |
|---|---:|---:|---:|
| `main` (`bffcf18e`) | 294.523 s | 27.06 MB | baseline |
| PR #185 (`20f48af6`) | 230.959 s (1.28x faster) | 10.73 MB (2.52x lower) | 0 |
