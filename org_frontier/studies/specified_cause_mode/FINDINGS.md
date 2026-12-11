# The past state PyPhi starts from is the most likely previous state

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, the six published networks from `why_incoming_zero_cause` (pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and "or" e = 0.5; every reachable state). Hypotheses committed first (`1e4bcfb443af627abac927f47cf96d4282d4859b`). Control passed: at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 (1e-9) and the published MIP cut string `0000100001000010000111110`; incoming-only φ is 0 (1e-12); the specified cause state is 00001; and the intact cause repertoire's unique maximizer is 00001. The repo's C1 gate passed.

## Scores

- **H1 SUPPORTED.** At all 114 reachable states, the unconstrained cause repertoire is uniform (every entry 1/32, maximum absolute difference 0).
- **H2 SUPPORTED.** At all 60 reachable L = 1 states, the specified cause state equals the unique most likely previous state in the intact cause repertoire.
- **H3 REFUTED.** This does not hold at every reachable L = 0 state. It holds at 50 of the 54 L = 0 states. It fails at the other 4, all of which are ties (see H4), so there is no unique most likely previous state to equal.
- **H4 REFUTED.** There is a tie for the most likely previous state at 4 of the 114 reachable states, all of them L = 0:
  - (2,1), (3,1), and (3,2) "and" e = 0.0 at 00000: 00000 and 10000 tie (mass 0.12192674360260913 for (2,1) and 0.07276567849078593 for (3,1) and for (3,2)).
  - (2,1) "or" e = 0.5 at 11110: 10110, 11010, and 11100 tie (mass 0.23469387755102042).

The "and" swap (10001 ↔ 01111) and the "or" clustering at L = 1 are therefore just which previous state is uniquely most likely. At 00001 in (2,1) "and" e = 0.0, that state is 00001 itself, with mass 0.7091439688715964; at 10001 it is 01111 (mass 0.12531359759157049); at 01111 it is 10001 (mass 0.7290000000000006); at 11111 it is 11111 (mass 0.14271428571428568).

## Post hoc (not scored)

At each of the 4 ties, the specified cause state is one of the tied maximizers: 00000 in the three "and" cases, and 11100 at (2,1) "or" 11110. There is no reachable state in these six networks where the specified cause state falls outside the set of most likely previous states.

## Limits

Six networks, one error rate (0.1), three vote-count pairs, two setups. This study reads the intact cause repertoire and the specified cause state; it does not explain why those particular previous states have the most mass.

```
python org_frontier/studies/specified_cause_mode/run.py --quick
python org_frontier/studies/specified_cause_mode/run.py --write
```

`--quick` is the control cell only (about 5 seconds). The full run is about 10 seconds after the control.
