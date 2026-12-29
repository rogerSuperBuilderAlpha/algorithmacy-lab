# Study 52 Findings: Maximal Complex Fragmentation Across Four Cooptation Modes (n=5, 31 subsets)

- Performance: PR #185 5.157s (peak 5.932 MB) vs main 16.66s (peak 24.086 MB): 3.23x faster, 4.06x less peak memory.
- Parity (24x31=744 SIA evals): max diff max_phi_s=2.14e-1, complex_size=0.

| Mode | Mean Max phi_s | Mean Complex Size |
|---|---:|---:|
| threat | 0.182983 | 1.33 |
| blackmail | 0.420525 | 2.83 |
| inspiration | 0.590840 | 5.00 |
| reason | 0.082573 | 5.00 |

- H1: CONFIRMED
- H2: REFUTED
- H3: REFUTED

## Root Cause of Main vs PR #185 Difference (1/24 rows)
- On inspiration eps=0.08 state (0,1,0,1,0) full 5-unit complex, PR #185 finds a strictly lower normalized_phi=0.050123 (4-part partition, 12 cuts, phi_s=0.601471) that main's EXACT search misses (returning normalized_phi=0.064514, 2-part partition, 6 cuts, phi_s=0.387081). All other 23/24 rows match exactly.
