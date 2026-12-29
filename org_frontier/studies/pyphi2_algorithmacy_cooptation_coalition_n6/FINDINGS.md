# Study 64 Findings: Coalition Size Threshold Against Platform Cooptation (n=6 Ising)

## Summary
- **Evaluations:** 36 (both `main` `bffcf18e` and PR #185 `20f48af6`)
- **Differential exactness (`main` vs PR #185):** max abs diff = `3.469e-17`
- **Permutation invariance:** PR #185 max diff = `0.00e+0` (3/3 pass); `main` max diff = `0.00e+0`
- **Performance:** PR #185 `1.465 s`, `12.196 MB` peak tracemalloc vs `main` `2.62 s`, `27.977 MB` (**1.8x faster**, **2.3x lower peak memory**)

## Key Measurements (PR #185)
- k=0: mean = 0.000000, min = 0.000000, max = 0.000000
- k=1: mean = 0.003036, min = 0.000000, max = 0.009109
- k=2: mean = 0.003017, min = 0.000000, max = 0.009050
- k=3: mean = 0.003026, min = 0.000000, max = 0.009078
- k=4: mean = 0.002950, min = 0.000000, max = 0.008849
- k=5: mean = 0.017844, min = 0.000000, max = 0.053532
