# Does the quorum ratio law hold with six voters?

Fixed before this study's computation (committed before `run.py` existed).

## Gap

`quorum_ratio_law` found, on equal-weight counting quotas under independent input noise, that the largest subset φ
equals R × the whole group's Φ, where R counts the groups of voters (including the empty group) too small to
settle the vote alone: a group settles "yes" if it has at least q members and "no" if it has at least n − q + 1.
It held at n = 3, 4 and 5 (R = 4, 5, 6, 16 and 1 in the cases run). Nothing larger than five voters has been
computed: six voters means a seven-node system.

## Values already seen (disclosed)

`quorum_ratio_law` and `five_six_node_quorum_ties`: ratio exactly 4 (3 voters, quota 2), 5 (4 voters, quota 2 and 3),
6 (5 voters, quotas 2 and 4), 16 (5 voters, quota 3), 1 (quota 1 and n), at two or three input-noise rates each.
A timing check of one six-voter, quota-3, η = 0.2 case (all-zero state) gave a whole-group φ of 0.004173 and a
six-node φ of 0.010010 (that single state only; not scored).

## Model

n = 6 voters, probe 464 `input_tpm` (parties copy S), no party-side flips (ε = 0). Every reachable subset in every
reachable state, exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Ratio = largest subset φ over states ÷ largest full-group
φ over states. R is computed from the definition above:

| rule | n | q | R |
|---|---:|---:|---:|
| 2-of-6 | 6 | 2 | 7 (nobody and six single voters) |
| 3-of-6 | 6 | 3 | 22 (nobody, 6 singles, 15 pairs) |
| 4-of-6 | 6 | 4 | 22 (the mirror of 3-of-6: "no" needs 3) |

## Outcomes (relative tolerance 1e-6)

- H1: 2-of-6 has ratio 7 at η = 0.2.
- H2: 3-of-6 has ratio 22 at η = 0.2 and at η = 0.05.
- H3: 4-of-6 has ratio 22 at η = 0.2, and the same whole Φ and the same top φ as 3-of-6 at η = 0.2.
- H4: the full group is not in the top tie set for any of the four cases.
