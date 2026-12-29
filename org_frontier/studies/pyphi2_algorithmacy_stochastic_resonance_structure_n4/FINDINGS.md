# Study 68 Findings: Full Phi-Structure Decomposition of IIT_4_0_2026 Stochastic Resonance (n=4)

- **Evaluations:** 64 full analyze() calls (2 topologies x 8 noise levels x 2 formalisms x 2 states)
- **Parity (main vs PR #185):** maxDiff phi_s = `1.893e+0`, big_phi = `1.776e-15`, n_rel diffs = 0
- **Performance:** PR #185 `5.323s / 3.636 MB` vs main `9.202s / 20.935 MB` (**1.73x faster**, **5.76x lower peak memory**)

## Curves (PR #185)
- IIT_4_0_2026 | parity_ring: phi_s peak eps=0.08 (0.4333 vs 0.01: 0.0580) | big_phi peak eps=0.01 (3.613 vs 0.01: 3.613)
- IIT_4_0_2026 | mobius_reason: phi_s peak eps=0.18 (1.1452 vs 0.01: 0.0580) | big_phi peak eps=0.01 (35.323 vs 0.01: 35.323)
- IIT_4_0_2023 | parity_ring: phi_s peak eps=0.01 (0.4926 vs 0.01: 0.4926) | big_phi peak eps=0.01 (3.613 vs 0.01: 3.613)
- IIT_4_0_2023 | mobius_reason: phi_s peak eps=0.01 (3.7867 vs 0.01: 3.7867) | big_phi peak eps=0.01 (35.323 vs 0.01: 35.323)
