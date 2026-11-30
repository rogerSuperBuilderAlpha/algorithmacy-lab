# When the on-list stays the same after the cut

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, the six published networks from `why_l0_cause_still_matches` (pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and "or" e = 0.5; every reachable L = 1 state). Hypotheses committed first (`db961a8e14498f4381c9de2e0c4c0a6029b95346`). Control passed: at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 (1e-9) and the published MIP cut string `0000100001000010000111110`; incoming-only φ is 0 (1e-12) at that on-state; at 00000, incoming-only φ recovers the published 0.011352526476231807 (1e-12). The repo's C1 gate passed.

Some L = 1 inputs are not reachable in the "and" networks, and PyPhi will not build a subsystem there. For H1, the next-state lists were read from one intact subsystem and one incoming-cut subsystem started at the reachable state 00001, with `mechanism_state` set to each of the 16 L = 1 inputs. At reachable inputs this matches the ordinary effect repertoire (and the published "lists unchanged at 01111 and 11111 in each 'and' network" finding).

## Scores

- **H1 SUPPORTED.** In all six networks, for every one of the 16 input states with L = 1, the full next-state repertoire is identical after the incoming-only cut (maximum absolute difference 0).
- **H2 SUPPORTED.** At every reachable L = 1 state where the after-the-cut cause mass on previous L = 1 states is exactly 1.0, the intact and after-the-cut cause repertoires are identical (difference 0). Those states are exactly 01111 and 11111 in each of the three "and" networks (6 states). In the "or" cell, no reachable L = 1 state has after-the-cut mass 1.0, so H2 had no "or" cases to fail.
- **H3 SUPPORTED.** At every reachable L = 1 state where the after-the-cut cause mass is not exactly 1.0, the two cause repertoires differ. That is all 6 remaining "and" on-states and all 48 "or" on-states. In the "and" cell the differences range from 0.05997682341852325 (at (3,2) 00001) to 0.22314396887159593 (at (2,1) 00001, matching the published figure). In the "or" cell they range from 0.00645132743362832 (at (3,1) 10001, matching the published minimum) to 0.22186956521739165 (at (3,1) 01101, matching the published maximum).

The previous-state list stays the same after the cut precisely when the after-the-cut list still uses only previous on-states. Those on-rows do not change, because from L = 1 the learner stays on with or without the links into L.

## Featured cell: "and" e = 0.0, (2,1)

| current | intact mass on previous L = 1 | after-cut mass | cause-list difference |
|---|---:|---:|---:|
| 01111 | 1.0 | 1.0 | 0 |
| 11111 | 1.0 | 1.0 | 0 |
| 00001 | 0.972762645914397 | 0.6666666666666663 | 0.22314396887159593 |
| 10001 | 0.8780732563973909 | 0.9333333333333335 | 0.11382674360260914 |

## Post hoc (not scored)

In the "or" cell, many on-states have intact mass 1.0 (14 of 16 per pair, as reported by `why_on_mass_is_one`), but after the cut that mass is never 1.0. The cut therefore brings some previous off-state into the list in every "or" on-state, which is why those lists all change even though the on-rows themselves do not. Why the cut can do that in "or" and not at "and" 01111 and 11111 is left open.

## Limits

Six networks, one error rate (0.1), three vote-count pairs, two setups. Only the incoming-only cut was applied.

```
python org_frontier/studies/why_cut_on_lists_hold/run.py --quick
python org_frontier/studies/why_cut_on_lists_hold/run.py --write
```

`--quick` is the control cell only (about 5 seconds). The full run is about 5 seconds after the control.
