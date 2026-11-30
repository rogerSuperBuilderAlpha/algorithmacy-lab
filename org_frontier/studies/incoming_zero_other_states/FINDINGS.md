# The incoming-only cut scores 0 at every reachable state where L is on, and not at the L-off states

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, the six networks from `incoming_cut_zero` (pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and "or" e = 0.5). Hypotheses committed first (`ee8bad20d878c4a41c27fca9d9244eab430a5b87`). Control passed: at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 (1e-9) and the published MIP cut string `0000100001000010000111110`; `evaluate_partition` on the incoming-only cut recovers system φ = 0 (1e-12); and the repo's C1 gate passed.

**Scores: H1, H2, H3 all supported.**

- **H1 SUPPORTED.** In all six networks, at every reachable state with L = 1, the incoming-only cut's system φ is 0. That is 4 such states in each "and" e = 0.0 network and 16 in each "or" e = 0.5 network (60 states in all).
- **H2 SUPPORTED.** In every such L = 1 state, on both the cause side and the effect side, the partitioned probability at the specified state equals the forward probability.
- **H3 SUPPORTED.** The incoming-only cut does not score 0 at every reachable L = 0 state. In every network, every reachable L = 0 state has a strictly positive incoming-only φ.

## Exact numbers

In the three "and" e = 0.0 networks, 6 of 32 states are reachable: L = 1 at 00001, 10001, 01111, 11111 (incoming φ = 0 at each); L = 0 at 00000 and 10000 (incoming φ > 0 at both). In the three "or" e = 0.5 networks, all 32 states are reachable: incoming φ = 0 at all 16 states with L = 1, and incoming φ > 0 at all 16 states with L = 0.

| cell | pair | reachable (L=1, L=0) | all L=1 incoming φ | L=0 incoming φ range |
|---|---|---|---|---|
| and e = 0.0 | (2,1) | 6 (4, 2) | 0 at all 4 | 0.011352526476231807 to 0.012877396281804211 |
| and e = 0.0 | (3,1) | 6 (4, 2) | 0 at all 4 | 0.00677516898441911 to 0.053404213848457886 |
| and e = 0.0 | (3,2) | 6 (4, 2) | 0 at all 4 | 0.00677516898441911 to 0.053404213848457886 |
| or e = 0.5 | (2,1) | 32 (16, 16) | 0 at all 16 | 0.009636823354518329 to 0.02262558526713 |
| or e = 0.5 | (3,1) | 32 (16, 16) | 0 at all 16 | 0.008484594475173749 to 0.06787675580138998 |
| or e = 0.5 | (3,2) | 32 (16, 16) | 0 at all 16 | 0.008484594475173749 to 0.06787675580138998 |

Featured contrast, (2,1) "and" e = 0.0: incoming-only φ = 0 at 00001 and the other three L = 1 states; at 00000 (L off) the same cut scores 0.011352526476231807.

## Why (the reading)

The zero is not special to state 00001. Whenever the learner is already on, cutting only the links into it scores 0, and the before- and after-the-cut probabilities at that state are equal. Whenever the learner is off, the same cut scores a small positive number. That matches the earlier finding that those links do not change L's next state once L is on, and do change it when L is off.

## Post-hoc (not scored)

In both "and" e = 0.0 and "or" e = 0.5, the incoming-only scores at the L = 0 states of pairs (3,1) and (3,2) are identical to each other (same values at the same states).

## Limits

Six networks, one error rate (0.1), three pairs, two cells. Only the incoming-only cut was scored at the other states.

## Reproduce

`python org_frontier/studies/incoming_zero_other_states/run.py --quick`, then `run.py --write` (about 10 seconds after the control).
