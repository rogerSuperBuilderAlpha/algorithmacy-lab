# Findings: one noisier reader

PyPhi pin `b78d0e342`; (2,1), r = 0.1; hypotheses committed in `7d8646ab` before the run. Controls passed (uniform e = 0.1: "and" 0.0104311, "or" 0.0227622).

| flip chances (P1, P2, P3) | "and" whole Φ | "or" whole Φ |
|---|---:|---:|
| 0.1, 0.1, 0.1 | 0.010431100 | 0.022762158 |
| 0.3, 0.3, 0.3 | 0.016877221 | 0.022625585 |
| 0.5, 0.5, 0.5 | 0.020127286 | 0.011312793 |
| 0.3, 0.1, 0.1 | 0.011504661 | 0.022716451 |
| 0.1, 0.1, 0.3 | 0.011504661 | 0.022716451 |
| 0.5, 0.1, 0.1 | 0.012824554 | 0.022670927 |
| 0.3, 0, 0 | 0.000000000 | 0.022785081 |
| 0.1, 0.2, 0.3 | 0.011984323 | 0.022648234 |

- H1 supported: the two orderings agree for both readings.
- H2 supported: "or" (0.3,0.1,0.1) lies strictly between the uniform 0.3 and 0.1 values.
- H3 supported: "or" (0.5,0.1,0.1) lies strictly between the uniform 0.5 and 0.1 values.
- H4 supported: "and" (0.3,0.1,0.1) is above uniform 0.1 and below uniform 0.3.
- H5 supported: "and" (0.5,0.1,0.1) is above uniform 0.1 and below uniform 0.5.
- H6 supported: "and" (0.3,0,0) is below uniform 0.3 (it is 0).

**Post hoc (not pre-registered, seen after the run).** With two perfectly clear readers (0.3,0,0): "and" is exactly 0 and "or" is
0.022785081, which matches the no-noise value in `noisy_readers` (0.0227850808) to the digits printed. In the "or" column a single
party at 0.5 moves the whole Φ from 0.022762 to 0.022671, much less than all three at 0.5 (0.011313). We did not test why.

Limits: one quota pair, one r, eight patterns.
