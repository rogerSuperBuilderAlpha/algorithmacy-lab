# Study 47 Findings: Full Phi-Structure Across Oracy, Literacy, and Algorithmacy (n=5)

- PyPhi versions: main (2.0.0rc5.dev338+gbffcf18ea) vs PR #185 (2.0.0rc5.dev1306+g20f48af6b)
- Performance: PR #185 ran in 10.065s (peak 7.509 MB) vs main 32.037s (peak 38.781 MB): 3.18x faster, 5.16x less peak memory.
- Parity (36 full analyze()): max diff phi_s=0.00e+0, big_phi=1.82e-12, n_dist=0.
- Permutation invariance (6 checks): max diff main=8.88e-16, PR #185=8.88e-16 (0 failures).

| Regime | Mean phi_s | Mean n_dist | Mean big_phi |
|---|---:|---:|---:|
| ostensive_dyadic_oracy | 0.305789 | 11.00 | 923.3419 |
| symbolic_moderated_literacy | 0.390573 | 11.50 | 2733.9621 |
| opaque_cooptive_algorithmacy | 0.000000 | 2.75 | 5.2792 |

- H1: CONFIRMED
- H2: CONFIRMED
- H3: CONFIRMED
