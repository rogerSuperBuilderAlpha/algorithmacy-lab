# Findings: update noise and reading noise together

PyPhi pin `b78d0e342`; (2,1), r = 0.1; hypotheses committed in `8a43a2ba` before the run. Controls passed.

Whole Φ ("and" | "or"):

| g \ e | 0 | 0.1 | 0.3 | 0.5 |
|---|---|---|---|---|
| 0 | 0 \| 0.022785081 | 0.010431100 \| 0.022762158 | 0.016877221 \| 0.022625585 | 0.020127286 \| 0.011312793 |
| 0.1 | 0 \| 0.020038305 | 0.010262200 \| 0.020037541 | 0.014632977 \| 0.019994585 | 0.017342091 \| 0.009017237 |
| 0.2 | 0 \| 0.016830827 | 0.010058615 \| 0.016829384 | 0.011975940 \| 0.016748428 | 0.014088427 \| 0.006732331 |

- H1 supported: "and" at e = 0.1 is above 0 for g = 0.1 and g = 0.2.
- H2 supported: "and" at e = 0.3 is above e = 0.1 for g = 0.1 and 0.2.
- H3 supported: "or" at e = 0.1 falls across g = 0, 0.1, 0.2 (0.022762, 0.020038, 0.016829).
- H4 supported: "or" (0.1, 0.1) = 0.020037541 is below both (0.1, 0) = 0.020038305 and (0, 0.1) = 0.022762158. The first gap is small (7.6e-7).
- H5 supported: the product law holds within 1% in all four cells predicted (0.1%, 0.5%, 0.1%, 0.2% off).
- H6 supported: "or" (0.1, 0.5) = 0.009017 is below (0.1, 0.3) = 0.019995.

**Post hoc (not pre-registered).** At e = 0.5 the product law fails: actual 0.009017 vs 0.009949 predicted at g = 0.1 (9.4% below),
0.006732 vs 0.008357 at g = 0.2 (19.4% below). For "and", update noise lowers the value with reading noise present: at g = 0.2 the value is
0.96429, 0.70959 and 0.69997 of the g = 0 value at e = 0.1, 0.3, 0.5. We did not test why.

Limits: one quota pair, one r, three g and four e values.
