# One party reading the learner is enough

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses pushed in `dc681ed0`
before computation. Controls passed: k = 0 reproduces `learning_coordinator` (0, 0, 0.000826, 0.022626); k = 3 reproduces
`learner_readers` "or" (0, 0, 0.005782, 0.022785).

## Whole Φ

| (q_c, q_t) | r | k = 0 | k = 1 | k = 2 | k = 3 |
|---|---:|---:|---:|---:|---:|
| (3,1) | 0 | 0 | 0 | 0 | 0 |
| (2,1) | 0 | 0 | 0 | 0 | 0 |
| (3,1) | 0.1 | 0.000826 | 0.005782 | 0.005782 | 0.005782 |
| (2,1) | 0.1 | 0.022626 | 0.022785 | 0.022785 | 0.022785 |

## Strongest unit (k = 1 and k = 2, identical for both)

| (q_c, q_t) | r | strongest unit (φ) |
|---|---:|---|
| (3,1) | 0 | L alone (1.000000) |
| (2,1) | 0 | L alone (1.000000) |
| (3,1) | 0.1 | S P1 P2 P3 (1.854569) |
| (2,1) | 0.1 | L alone (1.000000) |

## Scores

- **H1 SUPPORTED.** r = 0: whole Φ is 0 in all four k = 1, 2 cases.
- **H2 SUPPORTED.** (2,1) r = 0.1: 0.022785 for both k, inside 0.0181 to 0.0272.
- **H3 SUPPORTED.** The learner alone is the strongest unit in 6 of 8 cases (at least 2 predicted).
- **H4 REFUTED.** {S, P1, P2, P3} is in the top tie set in 2 of 8 cases (the (3,1) r = 0.1 cases), at least 3 predicted.
- **H5 REFUTED.** I predicted for (3,1) r = 0.1 that whole Φ was non-decreasing in k and at most 0.005782. k = 1 and k = 2 are both
  0.0057823642 (equal, so non-decreasing), but that is above 0.005782 by 3.6e-7, more than the 1e-9 threshold. I wrote the
  bound as a rounded number; the reading that the values simply equal the k = 3 value is the substance.

## Post-hoc reading (seen after the run, not predicted)

- In every one of the 8 cases the whole Φ for k = 1 and k = 2 equals the k = 3 value to 6 decimals, and so does the strongest unit.
  Just one reader switches the whole behaviour. This is 8 cases in one model family; not a tested rule.
- Some full-group φ values are negative in individual states (for example −0.050946 and −0.157708 for (2,1) r = 0.1 k = 1).
  Whole Φ takes the maximum over states, so these do not enter; I have not examined why PyPhi reports negative values there.

## Limits

One learner type, two quota pairs, r ∈ {0, 0.1}, "or" readers only, the readers are always P1..Pk (parties are symmetric in
the model). The CI check covers one state of two cases.
