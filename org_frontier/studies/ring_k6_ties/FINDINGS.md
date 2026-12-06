# Findings: the k = 6 ring's tied cuts

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (a49f8c3c, branch `study/nov28-topo-batch6`) before any k = 6 ring
partition was scored. All numbers from `run.py --write` (results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9.
Control passed: the k = 4 ring has 1061 partitions, 8 tied, reported φ 5.0. The full run was done once (6 processes); no peek beforehand.

## Hypotheses

- H1 (every tied partition has sizes 1, 1, 5): **SUPPORTED**.
- H2 (tied groupings are exactly the 6 rotations of the reported grouping): **SUPPORTED**.
- H3 (one cut matrix per grouping, 6 tied in total): **SUPPORTED**.
- H4 (reported φ is 6.0 and all tied partitions share it): **SUPPORTED**.
- H5 (lowest raw φ is 2.0 and its partition is not tied): **SUPPORTED** (the lowest cut is P1 | A P2 P3 P4 P5 P6).
- H6 (minimum normalized φ below the k = 5 value 0.352941): **SUPPORTED**, it is 0.285714 (= 2/7).
- H7 (each rotation grouping has 13 partitions in total): **SUPPORTED**.

| k | n | partitions | tied | partitions per grouping, tied | min normalized φ | raw φ of tied | cut pairs |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 4 | 150 | 6 | 2 | 0.625 | 5.0 | 8 |
| 4 | 5 | 1061 | 8 | 2 | 0.454545 | 5.0 | 11 |
| 5 | 6 | 7896 | 5 | 1 | 0.352941 | 6.0 | 17 |
| 6 | 7 | 61888 | 6 | 1 | 0.285714 | 6.0 | 21 |

Rows k = 3, 4, 5 are from `ring_ties`; the k = 6 row is this study's run. The reported cut at k = 6 is
`P1 | P2 | A P3 P4 P5 P6`, the same shape as before.

## Post hoc (not pre-registered)

- The reported φ goes 5, 5, 6, 6 for k = 3, 4, 5, 6. The cut-connection counts go 8, 11, 17, 21. I did not find a rule that gives either
  sequence and make no claim about k = 7.
- The k = 3 and 4 double-matrix ties do not return at k = 5 or 6, so "two cut matrices per grouping" is a small-k feature in the four
  sizes seen so far.

## Not tested

k = 7 and above; why the reported φ steps from 5 to 6 between k = 4 and k = 5; XOR rules; other states.
