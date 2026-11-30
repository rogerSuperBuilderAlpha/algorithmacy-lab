# Findings: the seven-person two-relay group does not outscore every pair and every single person

Hypotheses were committed first at `ad23dc8984b9c845888a2dc611efde1be7e1f3b0` (`study/nov30-seven-chain-vs-parts-hyp`). The run used that text as written. H1, H2, H3, H4, and H5 SUPPORTED. PyPhi 1.2.1.dev1470+gb78d0e342. The `--quick` control is the published five-node (2,1) "and" e=0.0 cell.

## Method

The six `learner_two_relays` networks at states 0000000, 0000001, and 1111111 (18 cases). At each case, whole-group φ and φ for every pair and every single person (21 pairs and 7 singles) were computed. Controls passed: C1; the published five-node (2,1) "and" e=0.0 state 00001, whole-group φ = −0.16212407515427057, MIP `0000100001000010000111110`, incoming-only φ = 0; and at seven-node tight (2,1) "and" e=0.0, whole-group φ = 0.0 at 0000000 and −0.1313205008749592 at 0000001.

## Outcomes

- H1 SUPPORTED: in all 18 cases, the whole group does not strictly outscore every pair and every single person.
- H2 SUPPORTED: in all six cases at 0000001, some part is strictly greater than the whole group. In each case that part is the learner alone.
- H3 SUPPORTED: PyPhi built the full-group subsystem at all 18 cases.
- H4 SUPPORTED: at 0000000 in all three tight cells, whole-group φ is exactly 0.0.
- H5 SUPPORTED: at 1111111 in all six cells, whole-group φ is exactly 0.0.

## Featured numbers

All from the `--write` run.

At 0000000, the highest part is the learner alone:

| cell | whole | learner alone |
|---|---:|---:|
| (2,1) "and" e=0.0 | 0.0 | 0.9999999999999994 |
| (3,1) "and" e=0.0 | 0.0 | 0.9999999999999994 |
| (3,2) "and" e=0.0 | 0.0 | 0.9999999999999994 |
| (2,1) "or" e=0.5 | 0.009163362033187648 | 0.9999999999999994 |
| (3,1) "or" e=0.5 | 0.0005854643761658959 | 1.0000000000000004 |
| (3,2) "or" e=0.5 | 0.0005854643761658959 | 1.0000000000000004 |

At 0000001, the highest part is again the learner alone:

| cell | whole | learner alone |
|---|---:|---:|
| (2,1) "and" e=0.0 | −0.1313205008749592 | 0.9862551731798143 |
| (3,1) "and" e=0.0 | −0.1447364788474935 | 0.8821041818645922 |
| (3,2) "and" e=0.0 | −0.01566731956185386 | 0.9662724027855218 |
| (2,1) "or" e=0.5 | −0.1309538301505377 | 0.9929623370162279 |
| (3,1) "or" e=0.5 | −0.14091761157384225 | 0.9374649534265805 |
| (3,2) "or" e=0.5 | −0.0038904719430493027 | 0.9820366694733093 |

## Post hoc (not scored)

At 1111111 in all six cells, the whole-group score is 0.0 and every single person also scores 0.0, so the whole ties the parts rather than falling behind them. The 0000000 learner scores of 0.9999999999999994 and 1.0000000000000004 are 1 to within 4×10⁻¹⁶.
