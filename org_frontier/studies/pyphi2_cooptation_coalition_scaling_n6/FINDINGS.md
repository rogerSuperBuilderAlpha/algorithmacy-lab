# Study 34 Findings: Progressive Platform Capture Scaling in a 6-Unit Deliberative Ring (n = 6)

**Completed:** 2026-12-29 03:00 EST
**Targets:** PyPhi 2.0 `main` (`bffcf18e`) vs PR #185 (`20f48af6`)

## Verification & Performance
- **Differential agreement:** 168/168 exact within `1e-12` (`max_diff = 3.47e-17`).
- **Bit-flip invariance:** 7/7 passed on both `main` (`max_diff = 0.00e+00`) and PR #185 (`max_diff = 0.00e+00`).
- **Runtime & memory:** PR #185 ran in `3.672s` vs `main` `11.465s` (3.12x faster); peak memory `3.514 MB` vs `21.296 MB` (6.06x lower).

## Mean phi_s Results under IIT_4_0_2026 (PR #185 = main)
| eps | k=0 | k=1 | k=2 | k=3 | k=4 | k=5 | k=6 | Drop k0->k1 | Drop k0->k6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.06 | 0.2678 | 0.0285 | 0.0056 | 0.0032 | 0.0019 | 0.0011 | 0.0013 | 89.4% | 99.5% |
| 0.12 | 0.2632 | 0.0180 | 0.0040 | 0.0024 | 0.0015 | 0.0009 | 0.0011 | 93.1% | 99.6% |
| 0.2 | 0.1462 | 0.0091 | 0.0024 | 0.0016 | 0.0011 | 0.0007 | 0.0009 | 93.8% | 99.4% |

## Hypothesis Verdicts
- **H1:** Partially refuted (with a sharp structural surprise): `mean phi_s` drops steeply from `k=0` to `k=5` — with a massive **89%–94% single-point capture shock at `k=0 -> k=1`** (`0.2678 -> 0.0285` at `eps=0.06`, `0.2632 -> 0.0180` at `eps=0.12`, `0.1462 -> 0.0091` at `eps=0.20`) — and then ticks up very slightly from `k=5` to `k=6` (`0.0011 -> 0.0013`) once the last deliberative unit is replaced by uniform broadcast.
- **H2:** Confirmed: at `k = 6`, `mean phi_s` drops by **99.4%–99.6%** relative to `k = 0` across all three noise levels.
- **H3:** Confirmed: 0/168 diffs (`max_diff = 3.47e-17`), 0/7 invariance failures, **3.12x speedup**, **6.06x lower peak memory**.
