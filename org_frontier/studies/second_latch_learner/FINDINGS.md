# A second, easier-to-trigger learner

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, six new six-node networks: pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and "or" e = 0.5, with a unanimous latch L1 and a majority latch L2. Hypotheses committed first (`bbfc1c3ecb18a4286d9fae4273202e908ff46c30`). Control passed: the published five-node (2,1) "and" e = 0.0 network at state 00001 recovers the stored whole-group φ −0.16212407515427057 (1e-9) and the published MIP cut string `0000100001000010000111110`; incoming-only φ is 0 (1e-12) at that on-state; at 00000, incoming-only φ recovers the published 0.011352526476231807 (1e-12). The repo's C1 gate passed.

The first run crashed before scoring: some 1-node and 2-node subsystems raised `StateUnreachableError` even when the full group at the same state was accepted by PyPhi. `run.py` was then changed in two ways, with no change to the hypotheses: a state is counted as reachable only if PyPhi will build a full-group subsystem there, and `VALIDATE_SUBSYSTEM_STATES` is turned off only while scoring the 21 one-node and two-node subsets, then restored. The study was re-run with those method changes.

## Scores

- **H1 REFUTED.** In every network, some states that PyPhi will analyze have L1 = 1 and L2 = 0: 4 of 12 reachable states in each "and" network, and 16 of 64 in each "or" network. The prediction was that no such state would be reachable, because L1 turns on only when S and all three parties are on, which also turns L2 on, and neither learner forgets.
- **H2 SUPPORTED.** In every network, at least one reachable state has L2 = 1 and L1 = 0: 2 of 12 in each "and" network, and 16 of 64 in each "or" network.
- **H3 SUPPORTED.** At every reachable state with L1 = 1, cutting only the links into L1 scores 0 (exactly 0 at all 8 such states in each "and" network and all 32 in each "or" network).
- **H4 SUPPORTED.** At every reachable state with L2 = 1, cutting only the links into L2 scores 0 (exactly 0 at all 6 such states in each "and" network and all 32 in each "or" network).
- **H5 SUPPORTED.** At every reachable state of every network, the whole-group φ is less than or equal to the strongest 1-node or 2-node subset. The gap (best subset minus whole) ranges from 0.0057823642090458855 to 1.4264376630257232.

A second, easier-to-trigger learner does not make the whole group stronger than every pair and every single. Each learner still scores 0 when you cut only the links into it, once that learner is already on.

## Featured numbers

"and" e = 0.0, (2, 1):

| state | L1, L2 | whole-group φ | strongest 1- or 2-node φ |
|---|---|---:|---:|
| 000000 | both off | 0.0 | 1.0 |
| 000001 | only L2 | 0.0 | 0.9999999999999994 |
| 000010 | only L1 | −0.08418289149913348 | 1.0 |
| 000011 | both on | −0.08418289149913338 | 0.9335922042235931 |
| 111111 | both on | 0.0 | 0.0057823642090458855 |

"or" e = 0.5, (2, 1), all-off whole-group φ is 0.011312792633564996 against a strongest subset of 1.0. The same 000010 only-L1 score as in "and", −0.08418289149913348, appears again, with strongest subset 1.0.

## Post hoc (not scored)

The L1-on, L2-off states that refuted H1 all have themselves as predecessors (once L1 is on and L2 is off, they can stay that way). None of them can be reached from the all-off state 000000: 0 of those states appear in the forward trajectory from 000000 in any of the six networks. In "and", that trajectory contains only 2 both-off states. In "or", it contains 16 both-off, 16 only-L2, and 16 both-on states, and still 0 only-L1 states. So you cannot get L1 on and L2 off starting from everyone off, because the moment L1 turns on, L2 turns on too. PyPhi will still analyze those only-L1 states because they have a predecessor.

## Limits

Six networks, one error rate (0.1), three vote-count pairs, two setups. Parties read only L1. S switches to the second vote-count when either learner is on.

```
python org_frontier/studies/second_latch_learner/run.py --quick
python org_frontier/studies/second_latch_learner/run.py --write
```

`--quick` is the published five-node control cell only (about 5 seconds). The full run is about 2 minutes after the control.
