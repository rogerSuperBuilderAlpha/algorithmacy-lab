# Why some on-states come only from on

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, the six published networks from `why_l0_cause_still_matches` (pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and "or" e = 0.5; every reachable L = 1 state). Hypotheses committed first (`1e496f20e55648b0cc1d31ad8022c369b8c3e0fa`). Control passed: at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 (1e-9) and the published MIP cut string `0000100001000010000111110`; incoming-only φ is 0 (1e-12) at that on-state; at 00000, incoming-only φ recovers the published 0.011352526476231807 (1e-12). The repo's C1 gate passed.

The state 11110 is not reachable in the "and" networks, and PyPhi will not build a subsystem there. P(current | 11110) was read as the current state's entry in the next-state (effect) repertoire of a subsystem started at the reachable state 00001, with `mechanism_state=11110`. That is the same 32-slot next-state list a subsystem at 11110 would return.

## Scores

- **H1 SUPPORTED.** In all six networks, among the 16 TPM rows with L = 0, P(L next = 1) equals 1 at 11110 and equals 0 at the other 15.
- **H2 SUPPORTED.** At every reachable L = 1 state, in all six networks, the intact cause mass on previous L = 1 states is exactly 1.0 if and only if P(current | 11110) is 0.
- **H3 SUPPORTED.** In all three "and" networks, P(current | 11110) is 0 at 01111 and at 11111, and is strictly greater than 0 at 00001 and at 10001.

In the "and" cell, mass is exactly 1.0 at 01111 and 11111 (2 of 4 on-states in each of the three pairs). In the "or" cell, mass is exactly 1.0 at 14 of 16 on-states in each pair, and is not 1.0 at 01111 and 11111 — the opposite pair of states.

## Featured P(current | 11110)

| cell | pair | 00001 | 10001 | 01111 | 11111 |
|---|---|---:|---:|---:|---:|
| and e = 0.0 | (2,1) | 0.027999999999999803 | 0.9720000000000002 | 0 | 0 |
| and e = 0.0 | (3,1) | 0.2709999999999999 | 0.7290000000000001 | 0 | 0 |
| and e = 0.0 | (3,2) | 0.2709999999999999 | 0.7290000000000001 | 0 | 0 |
| or e = 0.5 | (2,1) | 0 | 0 | 0.027999999999999803 | 0.9720000000000002 |
| or e = 0.5 | (3,1) | 0 | 0 | 0.2709999999999999 | 0.7290000000000001 |
| or e = 0.5 | (3,2) | 0 | 0 | 0.2709999999999999 | 0.7290000000000001 |

The masses at the states that can come from 11110 match the published values from `why_l0_cause_still_matches` (for example, (2,1) "and" 00001 has mass 0.972762645914397; (3,1) "and" 00001 has mass 0.7867820613690008).

## Post hoc (not scored)

The two "or" on-states that can come from 11110 are 01111 and 11111, and the chances 11110 assigns to them are the same numbers that, in "and", it assigns to 00001 and 10001. Why 11110 points at opposite states in the two setups is left open.

## Limits

Six networks, one error rate (0.1), three vote-count pairs, two setups. Only intact cause masses were used in H2 (not after-the-cut masses).

```
python org_frontier/studies/why_on_mass_is_one/run.py --quick
python org_frontier/studies/why_on_mass_is_one/run.py --write
```

`--quick` is the control cell only (about 5 seconds). The full run is about 5 seconds after the control.
