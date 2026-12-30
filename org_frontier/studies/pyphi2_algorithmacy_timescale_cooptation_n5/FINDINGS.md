# Study 51 Findings: Multi-Timescale Cooptation Emergence with Exact Rational Powers (n=5, t=1..3)

- Performance: PR #185 3.665s (peak 5.438 MB) vs main 8.101s (peak 22.895 MB): 2.21x faster, 4.21x less peak memory.
- Parity (48 SIA evals): max diff=3.55e-1; invariance (4 checks): main=0.00e+0, PR #185=0.00e+0.

| Mode | t=1 | t=2 | t=3 | Overall Mean |
|---|---:|---:|---:|---:|
| threat | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| blackmail | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| inspiration | 0.710462 | 0.000000 | 0.000000 | 0.236821 |
| reason | 0.062190 | 0.000000 | 0.000000 | 0.020730 |

- H1: REFUTED
- H2: REFUTED
- H3: REFUTED

## Root Cause of Main vs PR #185 Difference (1/48 rows)
- On inspiration t=1 state (0,1,0,1,0), main and PR #185 tie on normalized_phi=0.059205175623, but PR #185 finds the 4-part partition (12 cuts, phi_s=0.710462) whereas main misses it and returns the 2-part partition (6 cuts, phi_s=0.355231). All other 47/48 rows match to machine precision.
