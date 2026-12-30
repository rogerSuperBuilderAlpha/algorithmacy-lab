# Study 70 Findings: Oracy-Literacy-Algorithmacy Regime-Ranking Crossover Under IIT_4_0_2026 Noise (n=6)

- **Evaluations:** 256 (4 regimes x 8 noise levels x 2 formalisms x 4 states)
- **Parity (main vs PR #185):** maxDiff phi_s = `4.441e-16`, norm_phi = `2.776e-17`
- **Performance:** PR #185 `7.991s / 4.423 MB` vs main `25.071s / 23.093 MB` (**3.14x faster**, **5.22x lower peak memory**)

## Curves (PR #185)
- IIT_4_0_2026 | oracy: peak eps=0.08 (0.2103 vs 0.01: 0.0435) | curve=[0.0435, 0.0874, 0.1767, 0.2103, 0.1829, 0.1362, 0.0823, 0.0271]
- IIT_4_0_2026 | literacy: peak eps=0.12 (1.1065 vs 0.01: 0.0870) | curve=[0.0870, 0.1749, 0.3534, 0.7218, 1.1065, 0.6509, 0.3123, 0.0856]
- IIT_4_0_2026 | algorithmacy_opaque: peak eps=0.01 (0.0000 vs 0.01: 0.0000) | curve=[0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000]
- IIT_4_0_2026 | algorithmacy_audited: peak eps=0.12 (1.1065 vs 0.01: 0.0870) | curve=[0.0870, 0.1749, 0.3534, 0.7218, 1.1065, 0.6509, 0.3123, 0.0856]
- IIT_4_0_2023 | oracy: peak eps=0.01 (0.2462 vs 0.01: 0.2462) | curve=[0.2462, 0.2421, 0.2328, 0.2103, 0.1829, 0.1362, 0.0823, 0.0271]
- IIT_4_0_2023 | literacy: peak eps=0.01 (2.7835 vs 0.01: 2.7835) | curve=[2.7835, 2.5801, 2.2100, 1.6002, 1.1363, 0.6509, 0.3123, 0.0856]
- IIT_4_0_2023 | algorithmacy_opaque: peak eps=0.01 (0.0000 vs 0.01: 0.0000) | curve=[0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000]
- IIT_4_0_2023 | algorithmacy_audited: peak eps=0.01 (2.7835 vs 0.01: 2.7835) | curve=[2.7835, 2.5801, 2.2100, 1.6002, 1.1363, 0.6509, 0.3123, 0.0856]
