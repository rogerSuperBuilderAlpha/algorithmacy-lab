# Above one half the loose reader's score goes to zero, then comes back at 0.9; the strict reader's score tops out

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state, r = 0.1. Hypotheses pushed in
`4cf28371` before computation. Control passed: e = 0.5 reproduces `noisy_readers_wide` in the four cells to 1e-6.

## Whole Φ

| readers | (q_c, q_t) | e = 0.5 | 0.55 | 0.60 | 0.70 | 0.90 |
|---|---|---:|---:|---:|---:|---:|
| and | (3,1) | 0.000737 | 0.000760 | 0.000778 | 0.000805 | 0.000825 |
| and | (2,1) | 0.020127 | 0.022016 | 0.025461 | 0.025461 | 0.025461 |
| or | (3,1) | 0.000723 | 0 | 0 | 0 | 0.000489 |
| or | (2,1) | 0.011313 | 0 | 0 | 0 | 0.010443 |

## Strongest unit

The learner alone (1.000000) in every case except e = 0.90 for "and" (3,1), "or" (3,1) and "or" (2,1), where it is
{S, P1, P2, P3} (1.351981 in all three). The learner alone is the strongest unit in 13 of 16 cases.

## Scores

- **H1 REFUTED.** "Or" at e = 0.55 is 0 for both pairs, not the plateau.
- **H2 REFUTED.** "Or" at e = 0.70 is 0 for both pairs; at e = 0.90 it is 0.000489 and 0.010443, not the plateau either.
- **H3 SUPPORTED.** "And" (2,1) at e = 0.55 is 0.022016 against 0.020127 at e = 0.5.
- **H4 SUPPORTED.** "And" (3,1) rises strictly across 0.5, 0.55, 0.60, 0.70, 0.90.
- **H5 REFUTED.** "And" (2,1) is 0.025461 at e = 0.60, 0.70 and 0.90 (equal to full precision), so it does not rise strictly.
- **H6 SUPPORTED.** The learner alone is the strongest unit in 13 of 16 cases (at least 8 predicted).

## Post-hoc reading (seen after the run, not predicted)

- "Or" whole Φ at e = 0.90 (0.000489 and 0.010443) is close to, but not equal to, "and" whole Φ at e = 0.1 (0.000486 and 0.010431).
  Not tested further.
- The e = 0.90 strongest unit {S, P1, P2, P3} has the same φ (1.351981) in three different cases.
- The single state 00000 used by the CI check for "and" (2,1) e = 0.70 gives 0.022035, which is not the whole Φ (0.025461).
- Some full-group φ values are negative in single states, as in the earlier reader studies; whole Φ takes the maximum over
  states. Not investigated.
