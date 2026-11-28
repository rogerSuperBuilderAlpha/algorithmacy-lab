# Heavy noise on the reading: a plateau up to e = 0.3, then a clean halving (or an eighth) at e = 0.5 for "or" readers

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses pushed in `3c8d8c05`
before computation. Control passed: e = 0.1 reproduces the `noisy_readers` whole Φ in the four r = 0.1 cells to 1e-6.

## Whole Φ (r = 0.1; all r = 0 cells are 0 at every e)

| readers | (q_c, q_t) | e = 0.2 (`noisy_readers`) | e = 0.3 | e = 0.5 |
|---|---|---:|---:|---:|
| and | (3,1) | 0.000554 | 0.000621 | 0.000737 |
| and | (2,1) | 0.014999566 | 0.016877 | 0.020127 |
| or | (3,1) | 0.0057823642 | 0.0057823642 | 0.000723 |
| or | (2,1) | 0.0226255853 | 0.0226255853 | 0.011313 |

## Strongest unit

e = 0.3: "and" r = 0 {S, P1, P2, P3} (1.815448); "and" (3,1) r = 0.1 the learner alone (1.000000); "and" (2,1) r = 0.1
{S, P1, P2, P3} (1.281848); "or" (3,1) {S, P1, P2, P3} (1.815448 at r = 0, 1.323462 at r = 0.1); "or" (2,1) the learner alone.
e = 0.5: "and" r = 0 {S, P1, P2, P3} (1.106767); both "and" r = 0.1 cases and "or" (3,1) r = 0.1 the learner alone (1.000000);
"or" (3,1) r = 0 {S, P1, P2, P3} (1.106767); "or" (2,1) the learner alone at both r. The learner alone is the strongest unit
in 8 of 16 cases.

## Scores

- **H1 REFUTED.** "Or" (3,1) r = 0.1 is 0.0057823642 at e = 0.3 but 0.000723 at e = 0.5.
- **H2 SUPPORTED.** "And" (2,1) r = 0.1: 0.020127 (e = 0.5) > 0.016877 (e = 0.3) > 0.015000.
- **H3 SUPPORTED as worded, with a caveat.** "Or" (2,1) r = 0.1: 0.011313 < 0.0226255853 < 0.022626. I wrote the bound as the rounded
  0.022626; the e = 0.3 value is 0.02262558526713, identical to the e = 0.2 value to full precision, so Φ did not fall between
  e = 0.2 and e = 0.3. The intent ("falls with e") is only met at e = 0.5.
- **H4 SUPPORTED.** Whole Φ is 0 in all 8 r = 0 cases.
- **H5 SUPPORTED.** The learner alone is the strongest unit in 8 of 16 cases (at most 8 predicted), exactly at the limit.
- **H6 SUPPORTED.** "And" (3,1) r = 0.1 at e = 0.5: 0.000737 > 0.000554.

## Post-hoc reading (seen after the run, not predicted)

- At e = 0.5 the "or" whole Φ is the plateau value divided by 8 for (3,1) (0.0057823642 / 8 = 0.00072279553) and by 2 for (2,1)
  (0.0226255853 / 2 = 0.0113127926); the ratios are 8.0 and 2.0000000000000004. Two cells; not a rule.
- At e = 0.5 the "and" and "or" readers give nearly equal values for (3,1) (0.000737 vs 0.000723) but not for (2,1)
  (0.020127 vs 0.011313).
- Some full-group φ values are negative in single states, as in the earlier reader studies; whole Φ takes the maximum over
  states, so they do not enter. Not investigated.
