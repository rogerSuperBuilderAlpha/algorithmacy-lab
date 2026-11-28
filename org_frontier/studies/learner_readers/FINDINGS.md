# Letting the parties read the learner: the learner becomes its own island, and the group still does not bind at r = 0

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses pushed in `664f82d3`
before computation. Control passed: "copy" reproduces `learning_coordinator` (whole Φ 0, 0, 0.000826, 0.022626).

## Whole Φ (largest full-group φ over reachable states)

| (q_c, q_t) | r | copy (control) | and | or |
|---|---:|---:|---:|---:|
| (3,1) | 0 | 0 | 0 | 0 |
| (2,1) | 0 | 0 | 0 | 0 |
| (3,1) | 0.1 | 0.000826 | 0 | 0.005782 |
| (2,1) | 0.1 | 0.022626 | 0 | 0.022785 |

## Strongest unit

| (q_c, q_t) | r | and: strongest unit (φ) | or: strongest unit (φ) |
|---|---:|---|---|
| (3,1) | 0 | S P1 P2 P3 (3.000000) | L alone (1.000000) |
| (2,1) | 0 | S P1 P2 P3 (3.000000) | L alone (1.000000) |
| (3,1) | 0.1 | L alone (1.000000) | S P1 P2 P3 (1.854569) |
| (2,1) | 0.1 | three tied groups: S with any two parties (1.236379) | L alone (1.000000) |

## Scores

- **H1 SUPPORTED.** "and", r = 0: whole Φ is 0 for both pairs.
- **H2 REFUTED.** I predicted "or" at r = 0 would be above 1e-9 for both pairs. It is 0 for both.
- **H3 SUPPORTED.** The learner is in the strongest unit's tie set in 4 of 8 cases (the threshold was at least 4). In all four
  it is the learner by itself, not the learner with others.
- **H4 SUPPORTED.** "and", (2,1), r = 0.1: 0 against 0.022626.
- **H5 SUPPORTED.** The largest whole Φ is 0.022785.

## Post-hoc reading (seen after the run, not predicted)

- With "or" and misreading, whole Φ goes *up* against the plain learner: 0.005782 against 0.000826 for (3,1) (about 7 times),
  0.022785 against 0.022626 for (2,1) (0.7%). Two cases; not a rule.
- With "or", once L = 1 the parties are fixed at 1, so L is a one-way latch that nothing in the group can undo; its own
  φ of 1.000000 is that latch alone. I did not test that reading.
- One state in each "or" r = 0.1 case gives a negative full-group φ (−0.784873 and −0.004501, state 11110). Whole Φ takes the
  maximum over states, as in earlier studies, so these do not enter; I have not looked into why PyPhi reports a negative value there.

## Limits

One learner type (latch), two quota pairs, r ∈ {0, 0.1}. The CI check covers one state in each of two cases.
