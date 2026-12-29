# PyPhi 2.0 PR #187 (`404a74b81`) Round 27 Audit: Other Exact-Arithmetic Paths and `n=8..10` Memory

Reproducible verification study covering:

1. **Audit of other `exact_phi` / `Fraction` paths (`exp_246`):** Across 5 rotated interleaved runs of mechanism CES (`asym_n5_ces_x5`: +3.09%, `asym_n6_ces_x2`: -3.64%), `0.3`-rounding `analyze()` (`round03_n4_analyze_x12`: +5.80%), deterministic `maximal_complex()` (`det_n5_mc_x8`: -1.49%), and `EXACT` MIP `sia()` (`asym_n6_sia_exact_x4`: +8.21%, -0.68% with PW-16), no other `exact_phi` / `Fraction` path showed a >10% regression on PR #187.
2. **Memory profiling at `n=8..10` (`exp_247`):** Isolated subprocess `tracemalloc` and OS peak RSS measurements across symmetric rings (`n=8, 9, 10` `maximal_complex()`, where PR #187 uses up to 9.68% less tracemalloc memory at `n=10`) and asymmetric Ising networks (`n=8, 9, 10` `sia()` within +0.13% tracemalloc / +0.93% RSS of PR #185; `asym_n8_mc` +12.0% tracemalloc / +3.07% RSS on unpatched PR #187 due to PW-16's `Fraction` allocations).

Run:
```bash
python study.py
```
