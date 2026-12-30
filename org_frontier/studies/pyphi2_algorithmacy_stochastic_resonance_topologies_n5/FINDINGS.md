# Study 66 Findings: IIT_4_0_2026 Stochastic Resonance Across Five n=5 Topologies

- **Evaluations:** 360 (5 topologies x 9 noise levels x 2 formalisms x 4 states) + 5 permutation invariance checks
- **Differential parity (main vs PR #185):** maxDiff phi_s = `4.875e-1`, maxDiff norm_phi = `3.244e-2` (5 norm diffs > 1e-12, all PW-12 main-only EXACT misses on mobius_inspiration)
- **Permutation invariance:** PR #185 maxDiff = `0.00e+0` (5/5 pass); main maxDiff = `0.00e+0`
- **Performance:** PR #185 `58.264s / 7.806 MB` vs main `91.73s / 24.767 MB` (**1.57x faster**, **3.17x lower peak memory**)

## Resonance Curves (PR #185)
- IIT_4_0_2026 | majority_mesh: peak at eps=0.01 (0.0000 vs eps=0.01: 0.0000) | resonant=false | curve=[0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000]
- IIT_4_0_2026 | bidir_ring_and: peak at eps=0.01 (0.0000 vs eps=0.01: 0.0000) | resonant=false | curve=[0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000]
- IIT_4_0_2026 | parity_ring: peak at eps=0.12 (0.3433 vs eps=0.01: 0.0362) | resonant=true | curve=[0.0362, 0.0729, 0.1472, 0.2232, 0.3007, 0.3433, 0.2389, 0.1346, 0.0438]
- IIT_4_0_2026 | mobius_reason: peak at eps=0.04 (0.1250 vs eps=0.01: 0.0362) | resonant=true | curve=[0.0362, 0.0729, 0.1250, 0.1249, 0.1247, 0.1238, 0.1201, 0.1010, 0.0508]
- IIT_4_0_2026 | mobius_inspiration: peak at eps=0.12 (0.6455 vs eps=0.01: 0.0725) | resonant=true | curve=[0.0725, 0.1457, 0.2945, 0.4463, 0.6015, 0.6455, 0.4532, 0.2613, 0.0871]
  -> IIT_4_0_2026 topologies showing stochastic resonance: 3/5
- IIT_4_0_2023 | majority_mesh: peak at eps=0.01 (0.0000 vs eps=0.01: 0.0000) | resonant=false | curve=[0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000]
- IIT_4_0_2023 | bidir_ring_and: peak at eps=0.01 (0.0000 vs eps=0.01: 0.0000) | resonant=false | curve=[0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000]
- IIT_4_0_2023 | parity_ring: peak at eps=0.01 (0.4922 vs eps=0.01: 0.4922) | resonant=false | curve=[0.4922, 0.4834, 0.4625, 0.4375, 0.4088, 0.3433, 0.2389, 0.1346, 0.0438]
- IIT_4_0_2023 | mobius_reason: peak at eps=0.01 (0.1848 vs eps=0.01: 0.1848) | resonant=false | curve=[0.1848, 0.1820, 0.1764, 0.1707, 0.1647, 0.1521, 0.1307, 0.1010, 0.0508]
- IIT_4_0_2023 | mobius_inspiration: peak at eps=0.01 (0.9750 vs eps=0.01: 0.9750) | resonant=false | curve=[0.9750, 0.9491, 0.8941, 0.8356, 0.7742, 0.6455, 0.4532, 0.2613, 0.0871]
  -> IIT_4_0_2023 topologies showing stochastic resonance: 0/5
