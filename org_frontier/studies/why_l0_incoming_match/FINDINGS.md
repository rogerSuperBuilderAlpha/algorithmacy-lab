# Why two quotas give the same score when the learner is off

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, the six published networks from `incoming_zero_other_states` (pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and "or" e = 0.5; every reachable L = 0 state). Hypotheses committed first (`e89ceea76e07a9dbe6e3e61d6a4e9a0df657ab5f`). Control passed: at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 (1e-9) and the published MIP cut string `0000100001000010000111110`; incoming-only φ is 0 (1e-12) at that on-state; at 00000, incoming-only φ recovers the published 0.011352526476231807 (1e-12). The repo's C1 gate passed.

## Scores

- **H1 SUPPORTED.** In both cells, the 16 TPM rows with L = 0 are identical for (3,1) and (3,2) (maximum absolute difference 0).
- **H2 SUPPORTED.** At every reachable L = 0 state (2 in each "and" network, 16 in each "or" network), the full next-state repertoire, intact and after the incoming-only cut, is identical for (3,1) and (3,2) (maximum absolute difference 0).
- **H3 SUPPORTED.** At every reachable L = 0 state, incoming-only φ is identical for (3,1) and (3,2) (absolute difference 0).
- **H4 SUPPORTED.** At every reachable L = 0 state, the full 32-slot cause repertoire, intact and after the incoming-only cut, is also identical for (3,1) and (3,2) (maximum absolute difference 0). This was the risky prediction; it held.
- **H5 SUPPORTED.** At every reachable L = 0 state, incoming-only φ for (2,1) differs from both (3,1) and (3,2). In the "and" cell the differences are 0.004577357491812697 at 00000 and 0.040526817566653675 at 10000. In the "or" cell the differences range from 0.00031424423982124965 at 00000 to 0.04525117053425998 at the eight states with S = 1 and L = 0 except 11110, where the difference is 0.00042646352892665787.

The second quota is not used in any TPM row with L = 0, so (3,1) and (3,2) are the same network for anything that only reads those rows. That is why the next-state lists match, and why the incoming-only scores match. The cause-side lists matched too.

## Featured cell: "and" e = 0.0, L = 0

| current | incoming φ (2,1) | incoming φ (3,1) = (3,2) | (2,1) minus (3,1) |
|---|---|---|---|
| 00000 | 0.011352526476231807 | 0.00677516898441911 | 0.004577357491812697 |
| 10000 | 0.012877396281804211 | 0.053404213848457886 | −0.040526817566653675 |

## Post hoc (not scored)

The 16 TPM rows with L = 1 are not identical for (3,1) and (3,2). In both cells, every one of those 16 rows differs (minimum absolute difference 0.026999999999999913, maximum 0.7470000000000002). So the backward-looking lists at L = 0 current states match even though the L = 1 input rows, which a backward-looking calculation can use, are different. Why those differing rows do not change the cause repertoire is left open.

## Limits

Six networks, one error rate (0.1), three vote-count pairs, two setups. Only the incoming-only cut was scored. Only L = 0 states were compared for the match.

```
python org_frontier/studies/why_l0_incoming_match/run.py --quick
python org_frontier/studies/why_l0_incoming_match/run.py --write
```

`--quick` is the control cell only (about 5 seconds). The full run is about 8 seconds after the control.
