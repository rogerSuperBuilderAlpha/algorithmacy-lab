# Findings: a longer relay chain with a learner

Hypotheses were committed first at `9d1375696930bd546e73c96925e2a798d6af6cc1` (`study/nov30-learner-two-relays-hyp`). The run used that text as written. H1, H2, H3, and H4 SUPPORTED. PyPhi 1.2.1.dev1470+gb78d0e342. The `--quick` control is the published five-node (2,1) "and" e=0.0 cell.

## Method

A state is scored only if PyPhi will build a full-group subsystem there. Only whole-group φ is computed (no pair or single-person scores, no incoming-only cuts in the new seven-node network). Controls passed: C1; and at the published five-node (2,1) "and" e=0.0 state 00001, whole-group φ = −0.16212407515427057, MIP `0000100001000010000111110`, incoming-only φ = 0, and at 00000 incoming-only φ = 0.011352526476231807. Those controls use the published five-node model, not the new seven-node TPM.

The new network has seven nodes in order S, P1, P2, P3, B1, B2, L. State bits below use that order.

## Outcomes

- H1 SUPPORTED: in all three "and" e=0.0 networks, no state on the forward path from 0000000 has L=1. That path has 8 states in each tight-cell network.
- H2 SUPPORTED: in all three "or" e=0.5 networks, the forward path from 0000000 contains 64 states with L=1 (of 128 states on the path).
- H3 SUPPORTED: in all six networks, at least one PyPhi-buildable state has L=1. In each tight-cell network there are 16 such states, all off the forward path. In each loose-cell network there are 64, all on the forward path.
- H4 SUPPORTED: at every PyPhi-buildable L=1 state in all six networks, whole-group φ is ≤ 0 (threshold 1e-12). No L=1 score was above zero.

## Featured numbers

All from the `--write` run. "Reachable" here means PyPhi-buildable.

Tight cell, "and" e=0.0, 24 PyPhi-buildable states, 16 with L=1 (all off the forward path), 8 on the forward path:

| pair | 0000000 whole | 1000000 whole | 0000001 whole | L=1 min (state) | L=1 scores exactly 0 |
|---|---:|---:|---:|---:|---:|
| (2, 1) | 0.0 | −0.0020071896538195466 | −0.1313205008749592 | −0.1313205008749592 (0000001) | 10 of 16 |
| (3, 1) | 0.0 | −0.04840702548180748 | −0.1447364788474935 | −0.1447364788474935 (0000001) | 10 of 16 |
| (3, 2) | 0.0 | −0.04117157193174057 | −0.01566731956185386 | −0.01566731956185397 (1000001) | 10 of 16 |

Loose cell, "or" e=0.5, 128 PyPhi-buildable states, 64 with L=1, all 128 on the forward path:

| pair | 0000000 whole | 0000001 whole | L=1 min (state) | L=1 max | L=1 scores exactly 0 |
|---|---:|---:|---:|---:|---:|
| (2, 1) | 0.009163362033187648 | −0.1309538301505377 | −0.34445004691946096 (0100001) | 0.0 | 4 of 64 |
| (3, 1) | 0.0005854643761658959 | −0.14091761157384225 | −0.17477617884990249 (0100001) | 0.0 | 4 of 64 |
| (3, 2) | 0.0005854643761658959 | −0.0038904719430493027 | −0.0916142068790971 (1010001) | 0.0 | 4 of 64 |

In each loose cell the four L=1 states that score exactly 0 are 1111001, 1111101, 1111011, and 1111111 (S and all three parties on; the two relays on or off). In each tight cell those same four states also score 0, along with six others.

## Post hoc (not scored)

I did not test whether the 1 − q step from `two_relays` appears in these scores. Some L=1 states score exactly 0; I have no formula for which ones do. This study does not ask whether the whole group outscores every pair.
