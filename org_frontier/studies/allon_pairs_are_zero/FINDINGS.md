# Findings: at everyone-on, every pair also scores exactly 0

Hypotheses were committed first at `a9eaecddf57a9ab11b8c967a9d469e7dbbedfa7e` (`study/nov30-allon-pairs-are-zero-hyp`). The run used that text as written. H1, H2, H3, H4, and H5 SUPPORTED. PyPhi 1.2.1.dev1470+gb78d0e342. The `--quick` control is the published five-node (2,1) "and" e=0.0 cell.

## Method

The six `learner_two_relays` networks at state 1111111 only. At each cell, whole-group φ, φ for every single person, and φ for every pair (7 singles and 21 pairs) were computed. Controls passed: C1; the published five-node (2,1) "and" e=0.0 state 00001, whole-group φ = −0.16212407515427057, MIP `0000100001000010000111110`, incoming-only φ = 0; and at seven-node tight (2,1) "and" e=0.0 state 1111111, whole-group φ = 0.0.

## Outcomes

- H1 SUPPORTED: in all six cells at 1111111, every one of the 21 pairs scores exactly 0.0.
- H2 SUPPORTED: in all six cells at 1111111, whole-group φ is exactly 0.0.
- H3 SUPPORTED: in all six cells at 1111111, every single person scores exactly 0.0.
- H4 SUPPORTED: H1 holds in both the three tight cells and the three loose cells.
- H5 SUPPORTED: PyPhi built the full-group subsystem at 1111111 in all six cells.

## Featured numbers

All from the `--write` run. In every cell, whole-group φ is 0.0, every single-person score is 0.0, and every pair score is 0.0.

| cell | whole | all 7 singles 0? | all 21 pairs 0? |
|---|---:|---|---|
| (2,1) "and" e=0.0 | 0.0 | yes | yes |
| (3,1) "and" e=0.0 | 0.0 | yes | yes |
| (3,2) "and" e=0.0 | 0.0 | yes | yes |
| (2,1) "or" e=0.5 | 0.0 | yes | yes |
| (3,1) "or" e=0.5 | 0.0 | yes | yes |
| (3,2) "or" e=0.5 | 0.0 | yes | yes |

## Reading

At everyone-on the tie is broader than the single people alone: the whole group, every pair, and every single person all score 0, so the group still does not hang together. This study scored only 1111111, not other states. Why those scores are 0 is still open.
