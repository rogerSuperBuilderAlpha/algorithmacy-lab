# Why the off lists still match

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, the six published networks from `why_l0_incoming_match` (pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and "or" e = 0.5; every reachable state). Hypotheses committed first (`a5ba15d0ae443836a0bd2acc26107c58ec66ce13`). Control passed: at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 (1e-9) and the published MIP cut string `0000100001000010000111110`; incoming-only φ is 0 (1e-12) at that on-state; at 00000, incoming-only φ recovers the published 0.011352526476231807 (1e-12). The repo's C1 gate passed.

## Scores

- **H1 SUPPORTED.** At every reachable L = 0 state (2 in each "and" network, 16 in each "or" network), in all six networks, the intact cause repertoire has mass 0 on previous states with L = 1.
- **H2 SUPPORTED.** The same is true after the incoming-only cut (mass 0 in every case).
- **H3 SUPPORTED.** At every reachable L = 1 state (4 in each "and" network, 16 in each "or" network), in all six networks, the intact cause repertoire has mass strictly greater than 0 on previous states with L = 1. In the "and" cell the masses range from 0.7867820613690008 (at (3,1) 00001) to 1.0. In the "or" cell they range from 0.8058739255014324 (at (3,1) 01111) to 1.0.
- **H4 SUPPORTED.** At every reachable L = 1 state, the intact cause repertoire of (3,1) differs from that of (3,2). This was the risky prediction; it held. In the "and" cell the maximum absolute differences range from 0.08253150762257563 at 10001 to 0.48600000000000065 at 01111. In the "or" cell they range from 0.07391730700446739 at 11111 to 0.48600000000000065 at 00001 and at 01101.

When the current state has L = 0, the backward-looking list puts no mass on previous states with L = 1, because those previous states never produce L = 0 (the learner stays on once it is on). Only the L = 0 TPM rows remain, and those are identical for (3,1) and (3,2). When the current state has L = 1, previous L = 1 states do carry mass, the differing L = 1 TPM rows are used, and the two lists differ.

## Featured cell: "and" e = 0.0

| current | L | mass on previous L = 1, (3,1) | mass on previous L = 1, (3,2) | (3,1) vs (3,2) cause diff |
|---|---|---|---|---|
| 00000 | 0 | 0 | 0 | (lists match; not scored here) |
| 10000 | 0 | 0 | 0 | (lists match; not scored here) |
| 00001 | 1 | 0.7867820613690008 | 0.936548817607118 | 0.3459827600594725 |
| 10001 | 1 | 0.9056799068443524 | 0.845844787481497 | 0.08253150762257563 |
| 01111 | 1 | 1.0 | 1.0 | 0.48600000000000065 |
| 11111 | 1 | 1.0 | 1.0 | 0.10028571428571437 |

At 10001 the intact masses are recorded in `results/results.json`; the featured contrast at that state is the cause-repertoire difference, which is the smallest in the "and" cell.

## Limits

Six networks, one error rate (0.1), three vote-count pairs, two setups. Only the incoming-only cut was used for the cut-side mass in H2. This does not yet explain the particular mass values at L = 1, or why some of those masses are exactly 1.0.

```
python org_frontier/studies/why_l0_cause_still_matches/run.py --quick
python org_frontier/studies/why_l0_cause_still_matches/run.py --write
```

`--quick` is the control cell only (about 5 seconds). The full run is about 5 seconds after the control.
