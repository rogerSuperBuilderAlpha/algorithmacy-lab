# If any party's reading of the learner is a gate, the whole group never binds

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses pushed in `c3eac45d`
before computation. Controls passed: k = 0 reproduces `learning_coordinator` (0, 0, 0.000826, 0.022626); k = 3 reproduces
`learner_readers` "and" (0, 0, 0, 0).

## Whole Φ

| (q_c, q_t) | r | k = 0 | k = 1 | k = 2 | k = 3 |
|---|---:|---:|---:|---:|---:|
| (3,1) | 0 | 0 | 0 | 0 | 0 |
| (2,1) | 0 | 0 | 0 | 0 | 0 |
| (3,1) | 0.1 | 0.000826 | 0 | 0 | 0 |
| (2,1) | 0.1 | 0.022626 | 0 | 0 | 0 |

## Strongest unit

For k = 1 and k = 2, in all 8 cases it is {S, P1, P2, P3}: φ 3.000000 at r = 0 and 1.854569 at r = 0.1. For k = 3 it was
different at r = 0.1: the learner alone (3,1) and three groups of S with two parties (2,1).

## Scores

- **H1 SUPPORTED.** r = 0: whole Φ is 0 for k = 1 and 2, both pairs.
- **H2 REFUTED.** I predicted whole Φ above 1e-9 for (2,1) r = 0.1 at k = 1 and 2. Both are 0.
- **H3 SUPPORTED.** {S, P1, P2, P3} is in the top tie set in all 4 r = 0 cases.
- **H4 SUPPORTED.** The learner alone is the strongest unit in 0 of 8 cases (at most 2 predicted).
- **H5 SUPPORTED.** Whole Φ never exceeds the k = 0 value.

## Post-hoc reading (seen after the run, not predicted)

- One AND-reader is enough to zero whole Φ, like all three (k = 3), at least in these cases. The "or" version also gave the same
  values for k = 1, 2, 3 (`partial_readers`). So the number of readers did not matter in either version, only the kind of reading.
  Eight cases each.
- With one or two AND-readers the strongest unit at r = 0.1 is the old one, {S, P1, P2, P3}; with all three it moves to the
  learner alone or to groups with two parties. I did not test why.
- Most full-group φ values are negative in individual states (for example −0.004836, −0.162124, −1.480357, listed in
  `results.json`). Whole Φ takes the maximum over states, which is 0, so none of these enter; I have not examined why PyPhi
  reports negative values there.

## Limits

One learner type, two quota pairs, r ∈ {0, 0.1}, "and" readers only. The CI check covers one negative-valued state in each
of two cases.
