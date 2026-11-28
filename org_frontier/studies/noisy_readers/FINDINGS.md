# Noise on the reading lifts the "and" readers off zero, but only when the coordinator also misreads

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses pushed in `ba651bd8`
before computation. Controls passed: e = 0 reproduces `reader_mixes` or+or+or (0, 0, 0.005782, 0.022785) and and+and+and (0, 0, 0, 0).

## Whole Φ

| readers | (q_c, q_t) | r | e = 0 | e = 0.1 | e = 0.2 |
|---|---|---:|---:|---:|---:|
| and | (3,1) | 0 | 0 | 0 | 0 |
| and | (2,1) | 0 | 0 | 0 | 0 |
| and | (3,1) | 0.1 | 0 | 0.000486 | 0.000554 |
| and | (2,1) | 0.1 | 0 | 0.010431 | 0.015000 |
| or | (3,1) | 0 | 0 | 0 | 0 |
| or | (2,1) | 0 | 0 | 0 | 0 |
| or | (3,1) | 0.1 | 0.005782 | 0.005782 | 0.005782 |
| or | (2,1) | 0.1 | 0.022785 | 0.022762 | 0.022626 |

## Strongest unit (e = 0.1 and 0.2)

"and": {S, P1, P2, P3} at r = 0 (2.584905 and 2.193350); at r = 0.1 the learner alone for (3,1) (1.000000), and for (2,1)
three groups of S with two parties at e = 0.1 (1.236379) but {S, P1, P2, P3} at e = 0.2 (1.518903).
"or": (3,1) {S, P1, P2, P3} at both r (2.584905 and 2.193350 at r = 0; 1.852717 and 1.598952 at r = 0.1); (2,1) the learner
alone at both r. The learner alone is the strongest unit in 6 of 16 cases.

## Scores

- **H1 REFUTED.** I predicted "or" at r = 0 would bind with noise. Whole Φ is 0 in all four cases.
- **H2 SUPPORTED.** "and" at r = 0.1 is above 1e-9 for both pairs and both e.
- **H3 SUPPORTED.** "or" (2,1) r = 0.1 e = 0.1: 0.022762 against 0.022785.
- **H4 REFUTED.** The learner alone is the strongest unit in 6 of 16 cases (at most 4 predicted).
- **H5 REFUTED.** I predicted e = 0.2 would differ from e = 0.1 by more than 1e-6 in every one of the 8 cells. It does not in
  the four cells where whole Φ is 0 at both e, nor for "or" (3,1) r = 0.1 (0.0057823642 at both, equal to the e = 0 value).

## Post-hoc reading (seen after the run, not predicted)

- Noise on the reading lifted "and" off zero only where the coordinator also misreads (r = 0.1), so two sources of randomness
  were needed in these cases, not one. Two cells; not a rule.
- The "or" (3,1) r = 0.1 whole Φ does not move with e at all; I did not test why.
- Some full-group φ values are negative in single states, as in the earlier reader studies; whole Φ takes the maximum over states
  and I have not explained the negative values.

## Limits

Independent flips on each party's view, e ∈ {0.1, 0.2}, one learner type, two quota pairs. The CI check covers one state in each of
two cases.
