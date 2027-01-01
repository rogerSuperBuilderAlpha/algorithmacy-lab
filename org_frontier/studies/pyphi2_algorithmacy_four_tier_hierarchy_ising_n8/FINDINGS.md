# Study 72 Findings: Four-Tier Platform-Mediator-Auditor-User Hierarchy (n=8 Ising)

- **Evaluations:** 32
- **Parity (main vs PR #185):** maxDiff phi_s = `1.041e-17`, norm_phi = `8.674e-19`
- **Performance:** PR #185 `1.33s / 11.31 MB` vs main `22.815s / 77.106 MB` (**17.15x faster**, **6.82x lower peak memory**)

## Measurements (PR #185)
- aud=0_T=1: mean = 0.000000, max = 0.000000
- aud=0_T=1.4: mean = 0.000000, max = 0.000000
- aud=0.3_T=1: mean = 0.001577, max = 0.006310
- aud=0.3_T=1.4: mean = 0.000826, max = 0.003305
- aud=0.6_T=1: mean = 0.001941, max = 0.007765
- aud=0.6_T=1.4: mean = 0.001066, max = 0.004264
- aud=0.9_T=1: mean = 0.002045, max = 0.008180
- aud=0.9_T=1.4: mean = 0.001203, max = 0.004813
