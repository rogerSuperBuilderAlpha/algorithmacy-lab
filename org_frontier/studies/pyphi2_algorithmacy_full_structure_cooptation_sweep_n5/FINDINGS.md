# Study 84 Findings: Full n=5 Phi-Structure Decoupling (phi_s vs big_phi)

- **Evaluations:** 160 full n=5 analyze() | **main vs PR #185 rel_big_phi_diff:** `4.202e-16` | **n_rel_diffs:** 0 | **2026 vs 2023 big_phi maxDiff:** `0.000e+0`
- **Performance:** PR #185 `26.188s/7.947MB` vs main `62.096s/39.611MB` (**2.37x faster**, **4.98x less mem**)

## Curves (PR #185)
- threat (2026, eps=0.02..0.30): phi_s=[0.0000, 0.0000, 0.0000, 0.0000, 0.0000] | big_phi=[3.05, 2.75, 2.30, 1.74, 1.09]
- blackmail (2026, eps=0.02..0.30): phi_s=[0.0000, 0.0000, 0.0000, 0.0000, 0.0000] | big_phi=[7.66, 6.90, 5.80, 4.67, 2.94]
- inspiration (2026, eps=0.02..0.30): phi_s=[0.1457, 0.4463, 0.6455, 0.3934, 0.1591] | big_phi=[23.10, 19.51, 14.74, 9.49, 4.47]
- reason (2026, eps=0.02..0.30): phi_s=[0.0729, 0.1249, 0.1238, 0.1177, 0.0764] | big_phi=[1.32, 1.21, 1.03, 0.75, 0.43]
