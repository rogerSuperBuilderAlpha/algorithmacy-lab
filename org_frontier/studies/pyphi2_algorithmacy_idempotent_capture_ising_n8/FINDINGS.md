# Study 63 Findings: 8-Unit Ising Idempotent Interface Resilience Against Platform Capture (n=8)

## Summary
- **Evaluations:** 24 (both `main` `bffcf18e` and PR #185 `20f48af6`)
- **Differential exactness (`main` vs PR #185):** max abs diff = `1.908e-17`
- **Permutation invariance:** PR #185 max diff = `0.00e+0` (3/3 pass); `main` max diff = `0.00e+0`
- **Performance:** PR #185 `1.021 s`, `11.384 MB` peak tracemalloc vs `main` `10.309 s`, `75.309 MB` (**10.1x faster**, **6.6x lower peak memory**)

## Key Measurements (PR #185)
- gamma=0_T=1: mean = 0.000000, min = 0.000000, max = 0.000000
- gamma=0_T=1.4: mean = 0.000000, min = 0.000000, max = 0.000000
- gamma=0.5_T=1: mean = 0.003600, min = 0.000000, max = 0.014399
- gamma=0.5_T=1.4: mean = 0.002406, min = 0.000000, max = 0.009624
- gamma=1_T=1: mean = 0.003594, min = 0.000000, max = 0.014377
- gamma=1_T=1.4: mean = 0.003189, min = 0.000000, max = 0.012754
