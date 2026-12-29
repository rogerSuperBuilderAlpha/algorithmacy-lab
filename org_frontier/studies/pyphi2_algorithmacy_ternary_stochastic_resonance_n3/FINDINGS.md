# Study 69 Findings: Ternary (k=3) Cooptation Ring Stochastic Resonance Under IIT_4_0_2026 (n=3)

- **Evaluations:** 144 ternary SIA calls (2 modes x 9 noise levels x 2 formalisms x 4 states)
- **Parity (main vs PR #185):** maxDiff phi_s = `8.882e-16`, norm_phi = `1.110e-16`
- **Performance:** PR #185 `1.765s / 1.491 MB` vs main `6.078s / 15.88 MB` (**3.44x faster**, **10.65x lower peak memory**)

## Curves (PR #185)
- IIT_4_0_2026 | reason: peak eps=0.25 (1.2451 vs 0.01: 0.0435) | resonant=true | curve=[0.0435, 0.0874, 0.1767, 0.2678, 0.3609, 0.5533, 0.8589, 1.2451, 0.7938]
- IIT_4_0_2026 | inspiration: peak eps=0.25 (0.9871 vs 0.01: 0.0435) | resonant=true | curve=[0.0435, 0.0874, 0.1767, 0.2678, 0.3609, 0.5533, 0.8589, 0.9871, 0.5292]
- IIT_4_0_2023 | reason: peak eps=0.01 (4.5715 vs 0.01: 4.5715) | resonant=false | curve=[4.5715, 4.3930, 4.0505, 3.7269, 3.4216, 2.8633, 2.1481, 1.4807, 0.7938]
- IIT_4_0_2023 | inspiration: peak eps=0.01 (3.0476 vs 0.01: 3.0476) | resonant=false | curve=[3.0476, 2.9286, 2.7003, 2.4846, 2.2810, 1.9089, 1.4321, 0.9871, 0.5292]
