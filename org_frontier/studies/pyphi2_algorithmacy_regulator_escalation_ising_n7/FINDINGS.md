# Study 62 Findings: Three-Tier Regulator Escalation Under Platform Capture (n=7 Ising)

## Summary
- **Evaluations:** 32 (both `main` `bffcf18e` and PR #185 `20f48af6`)
- **Differential exactness (`main` vs PR #185):** max abs diff = `1.214e-17`
- **Permutation invariance:** PR #185 max diff = `0.00e+0` (4/4 pass); `main` max diff = `0.00e+0`
- **Performance:** PR #185 `1.054 s`, `18.647 MB` peak tracemalloc vs `main` `4.246 s`, `33.172 MB` (**4.0x faster**, **1.8x lower peak memory**)

## Key Measurements (PR #185)
- independent_regulator_reg=0: mean = 0.000000, min = 0.000000, max = 0.000000
- independent_regulator_reg=0.3: mean = 0.003273, min = 0.000000, max = 0.013093
- independent_regulator_reg=0.6: mean = 0.002305, min = 0.000000, max = 0.009220
- independent_regulator_reg=0.9: mean = 0.002697, min = 0.000000, max = 0.010787
- coopted_regulator_reg=0: mean = 0.000000, min = 0.000000, max = 0.000000
- coopted_regulator_reg=0.3: mean = 0.000000, min = 0.000000, max = 0.000000
- coopted_regulator_reg=0.6: mean = 0.000000, min = 0.000000, max = 0.000000
- coopted_regulator_reg=0.9: mean = 0.000000, min = 0.000000, max = 0.000000
