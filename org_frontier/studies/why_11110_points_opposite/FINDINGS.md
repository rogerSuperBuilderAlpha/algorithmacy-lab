# Why the one off-state points opposite ways

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, the six published networks from `why_on_mass_is_one` (pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and "or" e = 0.5). Hypotheses committed first (`7279d15e3a5d15bb44f7ba57be3a78072522cd04`). Control passed: at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 (1e-9) and the published MIP cut string `0000100001000010000111110`; incoming-only φ is 0 (1e-12) at that on-state; at 00000, incoming-only φ recovers the published 0.011352526476231807 (1e-12). The repo's C1 gate passed.

As in `why_on_mass_is_one`, the next-state list started from 11110 was read from a subsystem at the reachable state 00001 with `mechanism_state=11110`, because 11110 is unreachable in the "and" networks.

## Scores

- **H1 SUPPORTED.** In each "and" e = 0.0 network, at 11110, each of the three parties has P(next = 1) equal to 0.
- **H2 SUPPORTED.** In each "or" e = 0.5 network, at 11110, each of the three parties has P(next = 1) equal to 1.
- **H3 SUPPORTED.** In each "and" network, the next-state list started from 11110 puts mass 1.0 on {00001, 10001} and mass 0 on every other state. In each "or" network, it puts mass 1.0 on {01111, 11111} and mass 0 on every other state.
- **H4 SUPPORTED.** For each pair, P(S next = 1 | 11110) is identical in the "and" cell and the "or" cell, and equals the published chance of 10001 in "and" (and of 11111 in "or"): 0.9720000000000002 for (2,1) and 0.7290000000000001 for (3,1) and for (3,2).

So 11110 points opposite ways because the parties turn off in "and" and stay on in "or", while S does the same thing in both setups.

## Featured P(S next = 1 | 11110)

| pair | "and" e = 0.0 | "or" e = 0.5 |
|---|---:|---:|
| (2,1) | 0.9720000000000002 | 0.9720000000000002 |
| (3,1) | 0.7290000000000001 | 0.7290000000000001 |
| (3,2) | 0.7290000000000001 | 0.7290000000000001 |

## Limits

Six networks, one error rate (0.1), three vote-count pairs, two setups. Only the 11110 input was scored.

```
python org_frontier/studies/why_11110_points_opposite/run.py --quick
python org_frontier/studies/why_11110_points_opposite/run.py --write
```

`--quick` is the control cell only (about 5 seconds). The full run is about 5 seconds after the control.
