# The loose reader comes back from zero at 0.80 for (3,1) and 0.85 for (2,1), then declines toward 0.9

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state, r = 0.1. Hypotheses pushed in
`850566d0` before computation. Control passed: e = 0.9 reproduces `noisy_readers_beyond` in the four cells to 1e-6.

## Whole Φ

| readers | (q_c, q_t) | e = 0.7 | 0.75 | 0.80 | 0.85 | 0.90 |
|---|---|---:|---:|---:|---:|---:|
| and | (3,1) | 0.000805 | 0.000814 | 0.000820 | 0.000823 | 0.000825 |
| and | (2,1) | 0.025461 | 0.025461 | 0.025461 | 0.025461 | 0.025461 |
| or | (3,1) | 0 | 0 | 0.000561 | 0.000524 | 0.000489 |
| or | (2,1) | 0 | 0 | 0 | 0.017006 | 0.010443 |

## Strongest unit

The learner alone (1.000000) at e = 0.75 and 0.80 in all four cases, and for "and" (2,1) at every e. At e = 0.85 it is
{S, P1, P2, P3} (1.138937) for "and" (3,1), "or" (3,1) and "or" (2,1). The learner alone is the strongest unit in 9 of 12 cases.

## Scores

- **H1 SUPPORTED.** "Or" at e = 0.75 is 0 for both pairs.
- **H2 SUPPORTED.** "Or" at e = 0.85 is above 0 for both pairs (0.000524 and 0.017006).
- **H3 REFUTED.** I predicted "or" at e = 0.80 and 0.85 would be at most the e = 0.90 value. For (3,1) it is 0.000561 at 0.80
  against 0.000489 at 0.90, and for (2,1) it is 0.017006 at 0.85 against 0.010443 at 0.90.
- **H4 SUPPORTED.** "And" (2,1) is 0.025460564 at all three e.
- **H5 SUPPORTED.** "And" (3,1) rises strictly across 0.70, 0.75, 0.80, 0.85, 0.90.
- **H6 REFUTED.** The learner alone is the strongest unit in 9 of 12 cases (at most 6 predicted).

## Post-hoc reading (seen after the run, not predicted)

- "Or" (3,1) switches on at e = 0.80 and then falls steadily (0.000561, 0.000524, 0.000489); "or" (2,1) switches on later, at
  e = 0.85, at a higher value than at 0.90. Only the grid points tested are known; the switch-on points lie between 0.75 and
  0.80 for (3,1) and between 0.80 and 0.85 for (2,1).
- At e = 0.85 the strongest unit is {S, P1, P2, P3} in three of the four cases (all except "and" (2,1)); I did not test why.
- The CI quick states (01110) are the maximising states for the cells used, so the check reproduces the whole Φ.
- Some full-group φ values are negative in single states, as in the earlier reader studies; whole Φ takes the maximum over
  states. Not investigated.
