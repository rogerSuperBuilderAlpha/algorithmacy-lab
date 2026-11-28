# Whole Φ depends on one thing: whether any party is an "and" reader

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses pushed in `6f979c63`
before computation. Controls passed: copy+copy+copy (0, 0, 0.000826, 0.022626), or+or+or (0, 0, 0.005782, 0.022785),
and+and+and (0, 0, 0, 0).

## Whole Φ by mix

| mix | (3,1) r=0 | (2,1) r=0 | (3,1) r=0.1 | (2,1) r=0.1 |
|---|---:|---:|---:|---:|
| copy+copy+copy | 0 | 0 | 0.000826 | 0.022626 |
| copy+copy+or, copy+or+or, or+or+or | 0 | 0 | 0.005782 | 0.022785 |
| any mix with an "and" party (6 mixes) | 0 | 0 | 0 | 0 |

## Strongest unit, mixes with an "and" party

| mix | strongest unit |
|---|---|
| copy+copy+and, copy+and+and | S P1 P2 P3 (3.000000 at r = 0, 1.854569 at r = 0.1) |
| and+and+and | S P1 P2 P3 at r = 0; learner alone (3,1) r = 0.1; three groups of S with two parties (2,1) r = 0.1 |
| copy+and+or, and+and+or, and+or+or | learner alone (1.000000) in all four cells |

## Scores

- **H1 SUPPORTED.** All 24 cells with an "and" party have whole Φ = 0.
- **H2 SUPPORTED.** All 12 cells of the three "or"-without-"and" mixes match the or+or+or values to 1e-6.
- **H3 SUPPORTED.** Whole Φ is 0 in all 20 r = 0 cases.
- **H4 REFUTED.** The learner alone is the strongest unit in 13 of 24 "and" cells (at most 4 predicted).
- **H5 SUPPORTED.** Exactly five distinct whole-Φ values: 0, 0.000826, 0.005782, 0.022626, 0.022785.

## Post-hoc reading (seen after the run, not predicted)

- Of the 13 cells, 12 come from the three mixes that contain both an "and" and an "or" reader; the 13th is and+and+and, (3,1) r = 0.1.
  So a pair of one "and" and one "or" reader seems to push the learner to the top by itself. Ten mixes, two pairs, two r; not a tested rule.
- Some full-group φ values are negative in single states, as in `and_readers`; whole Φ takes the maximum over states, and I have not
  explained the negative values.

## Limits

One learner type, two quota pairs, r ∈ {0, 0.1}, parties assumed symmetric (one ordering of each mix). The CI check covers one state
of two cases.
