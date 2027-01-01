# Study 71 Findings: Four Cooptation Modes in 7-Unit Ising Networks

- **Evaluations:** 64
- **Parity (main vs PR #185):** maxDiff phi_s = `8.327e-17`, norm_phi = `3.469e-18`
- **Performance:** PR #185 `1.499s / 18.892 MB` vs main `19.404s / 40.285 MB` (**12.94x faster**, **2.13x lower peak memory**)

## Measurements (PR #185)
- threat_T=0.5: mean = 0.000000, max = 0.000000
- threat_T=0.9: mean = 0.000000, max = 0.000000
- threat_T=1.3: mean = 0.000000, max = 0.000000
- threat_T=1.8: mean = 0.000000, max = 0.000000
- blackmail_T=0.5: mean = 0.000000, max = 0.000000
- blackmail_T=0.9: mean = 0.000000, max = 0.000000
- blackmail_T=1.3: mean = 0.000000, max = 0.000000
- blackmail_T=1.8: mean = 0.000000, max = 0.000000
- inspiration_T=0.5: mean = 0.036226, max = 0.144902
- inspiration_T=0.9: mean = 0.010099, max = 0.040395
- inspiration_T=1.3: mean = 0.005291, max = 0.021165
- inspiration_T=1.8: mean = 0.002832, max = 0.011328
- reason_T=0.5: mean = 0.004304, max = 0.017216
- reason_T=0.9: mean = 0.025323, max = 0.101293
- reason_T=1.3: mean = 0.017627, max = 0.070509
- reason_T=1.8: mean = 0.011117, max = 0.044467
