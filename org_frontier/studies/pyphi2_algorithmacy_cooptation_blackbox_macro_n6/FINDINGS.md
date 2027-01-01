# Study 44 Findings: Micro-to-Macro Cooptation Emergence (n=6)

- PyPhi versions: main (2.0.0rc5.dev338+gbffcf18ea) vs PR #185 (2.0.0rc5.dev1306+g20f48af6b)
- Performance: PR #185 ran in 3.367s (peak 6.05 MB) vs main 7.08s (peak 15.013 MB): 2.10x faster, 2.48x less peak memory.
- Exact parity (72 evaluations: 24 micro, 24 blackbox, 24 coarse-grain): max diff micro=5.55e-17, blackbox=0.00e+0, coarse-grain=5.55e-17.
- Permutation invariance (4 checks): max diff main=0.00e+0, PR #185=0.00e+0 (0 failures).

## Mean phi_s by Cooptation Mode
| Mode | Micro (n=6) | Macro Blackbox (n=3) | Macro Coarse-Grain (n=3) |
|---|---:|---:|---:|
| threat | 0.000000 | 0.000000 | 0.000000 |
| blackmail | 0.000000 | 0.000000 | 0.000000 |
| inspiration | 0.570115 | 0.000000 | 0.081192 |
| reason | 0.138774 | 0.000000 | 0.165446 |

## Hypothesis Verdicts
- H1 (micro reason > inspiration > blackmail > threat): REFUTED
- H2 (coarse-grain preserves reason > threat; blackbox <= micro across modes): CONFIRMED
- H3 (PR #185 parity <= 1e-12 and 4/4 invariance): CONFIRMED
