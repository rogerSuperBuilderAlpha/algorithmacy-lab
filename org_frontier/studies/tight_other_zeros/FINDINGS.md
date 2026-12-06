# Findings: the other tight-cell zeros are named; the all-parties-off pattern is wrong

Hypotheses were committed first at `f98a3036f9c71975e7bccdcf6ffa49f58d9aa661` (`study/nov30-tight-other-zeros-hyp`). The run used that text as written. H1, H3, H4, and H5 SUPPORTED. H2 REFUTED. PyPhi 1.2.1.dev1470+gb78d0e342. The `--quick` control is the published five-node (2,1) "and" e=0.0 cell.

## Method

The three tight `learner_two_relays` cells (pairs (2,1), (3,1), (3,2) with "and" e = 0.0). Every 7-bit state with L = 1 was offered to PyPhi; 16 states were buildable in each cell (48 cases). Whole-group φ was computed at each buildable state. Controls passed: C1; the published five-node (2,1) "and" e=0.0 state 00001, whole-group φ = −0.16212407515427057, MIP `0000100001000010000111110`, incoming-only φ = 0; and at seven-node tight (2,1) "and" e=0.0 state 1111111, whole-group φ = 0.0.

## Outcomes

- H1 SUPPORTED: in all three tight cells, the four named states 1111001, 1111101, 1111011, and 1111111 have whole-group φ exactly 0.0.
- H2 REFUTED: not every buildable learner-on state with all three parties off scores 0. In every tight cell, all four states 0000xx1 score below 0, and two of the four states 1000xx1 also score below 0.
- H3 SUPPORTED: in all three tight cells, every buildable learner-on state with the mediator off and all three parties on (0111001, 0111011, 0111101, 0111111) has whole-group φ exactly 0.0.
- H4 SUPPORTED: no buildable learner-on state in which the three parties disagree scored exactly 0. In fact, PyPhi could not build any tight learner-on state in which the parties disagree: every one of the 16 buildable states in each cell has unanimous parties.
- H5 SUPPORTED: the set of tight learner-on states that score exactly 0 is the same in all three tight cells.

## Featured numbers

All from the `--write` run. In each tight cell, 10 of the 16 buildable learner-on states score exactly 0.0. The ten zeros, the same in every tight cell, are:

0111001, 0111011, 0111101, 0111111, 1000011, 1000111, 1111001, 1111011, 1111101, 1111111.

The four named states and the four 0111xx1 states are among them. The other two are 1000011 and 1000111 (mediator on, parties all off, and the second relay on).

The six non-zero scores, by cell:

| state | (2,1) | (3,1) | (3,2) |
|---|---:|---:|---:|
| 0000001 | −0.1313205008749592 | −0.1447364788474935 | −0.01566731956185386 |
| 0000011 | −0.1305892013474137 | −0.13729508522812883 | −0.0038644663711345875 |
| 0000101 | −0.1313205008749592 | −0.1447364788474935 | −0.01566731956185386 |
| 0000111 | −0.12501951720769178 | −0.09728221457688786 | −0.0034910913057297544 |
| 1000001 | −0.1313205008749591 | −0.14473647884749347 | −0.01566731956185397 |
| 1000101 | −0.1313205008749591 | −0.14473647884749347 | −0.01566731956185397 |

## Reading

The predicted all-parties-off pattern does not name the extra zeros. After the fact, the extra six zeros are the four 0111xx1 states (mediator off, parties all on) plus 1000011 and 1000111 (mediator on, parties all off, second relay on). Why those two 1000xx1 states score 0, and the other two do not, is still open. This study scored only tight cells, and only whole-group φ.
