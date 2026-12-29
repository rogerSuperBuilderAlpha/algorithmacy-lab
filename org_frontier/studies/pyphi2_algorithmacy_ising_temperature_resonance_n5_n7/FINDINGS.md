# Study 67 Findings: IIT_4_0_2026 Temperature Stochastic Resonance in Ising Cooptation Networks (n=5, 6, 7)

- **Evaluations:** 192 (3 sizes x 8 temperatures x 2 formalisms x 4 states)
- **Differential exactness (main vs PR #185):** maxDiff phi_s = `2.776e-16`, maxDiff norm_phi = `2.776e-17`
- **Performance:** PR #185 `3.149s / 19.921 MB` vs main `5.655s / 34.393 MB` (**1.80x faster**, **1.73x lower peak memory**)

## Temperature Curves (PR #185)
- IIT_4_0_2026 | n=5: peak at T=0.2 (0.1037 vs T=0.20: 0.1037) | resonant=false | curve=[0.1037, 0.0627, 0.0789, 0.0565, 0.0442, 0.0348, 0.0416, 0.0244]
- IIT_4_0_2026 | n=6: peak at T=0.35 (0.4311 vs T=0.20: 0.0777) | resonant=true | curve=[0.0777, 0.4311, 0.3250, 0.1674, 0.1025, 0.0586, 0.0307, 0.0168]
- IIT_4_0_2026 | n=7: peak at T=0.2 (0.1783 vs T=0.20: 0.1783) | resonant=false | curve=[0.1783, 0.1244, 0.1099, 0.0641, 0.0528, 0.0341, 0.0177, 0.0093]
- IIT_4_0_2023 | n=5: peak at T=0.2 (0.1179 vs T=0.20: 0.1179) | resonant=false | curve=[0.1179, 0.0737, 0.0789, 0.0565, 0.0442, 0.0348, 0.0416, 0.0244]
- IIT_4_0_2023 | n=6: peak at T=0.2 (0.9664 vs T=0.20: 0.9664) | resonant=false | curve=[0.9664, 0.5579, 0.3250, 0.1674, 0.1025, 0.0586, 0.0307, 0.0168]
- IIT_4_0_2023 | n=7: peak at T=0.2 (0.2208 vs T=0.20: 0.2208) | resonant=false | curve=[0.2208, 0.1616, 0.1099, 0.0641, 0.0528, 0.0341, 0.0177, 0.0093]
