# Study 49 Findings: Mobius Feedback Inversion Across Four Cooptation Modes (n=7 Ising)

- PyPhi versions: main (2.0.0rc5.dev338+gbffcf18ea) vs PR #185 (2.0.0rc5.dev1306+g20f48af6b)
- Performance: PR #185 ran in 1.392s (peak 18.894 MB) vs main 3.404s (peak 33.236 MB): 2.45x faster, 1.76x less peak memory.
- Parity (48 n=7 Ising SIA evals): max diff phi_s=8.33e-17.
- Permutation invariance (4 checks): max diff main=0.00e+0, PR #185=0.00e+0 (0 failures).

| Mode | Mean phi_s |
|---|---:|
| threat | 0.000000 |
| blackmail | 0.000000 |
| inspiration | 0.006509 |
| reason | 0.007419 |

- H1: CONFIRMED
- H2: CONFIRMED
- H3: CONFIRMED
