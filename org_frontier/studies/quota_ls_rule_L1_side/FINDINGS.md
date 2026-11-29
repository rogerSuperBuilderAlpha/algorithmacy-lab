# At an L = 1 state the second quota matters even for partitions that never cut L → S; sharing the second quota is not enough for equality

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, one L = 1 state per cell (the first reachable one in the stored (2,1) row's order: state 00001 for "and" e = 0.0, 0.5 and "or" e = 0.5; state 01111 for "or" e = 0.0), every one of the 1,061 partitions evaluated for six quota pairs. Hypotheses committed first (`ecf90ffe74281f311cfa8f40620433eeb0f922be`).
Control passed: (2,1) "or" e = 0.0 at state 01110 reproduces the stored full-group φ 0.022785 (1e-6), and the repo's C1 gate passed.
Disclosure: before committing I read the stored states: no (2,1), (2,3), (3,1) or (3,2) cell has an L = 1 state with positive full-group φ (so H3 is partly known). No partition at an L = 1 state had been computed.

**Scores: H1 and H3 supported, H2 refuted.**

- **H1 SUPPORTED.** Among the 323 partitions that do not cut L → S, (2,1) vs (2,3) differ in 322, 322, 315, 322 partitions (cells "and" e = 0.0, 0.5, "or" e = 0.0, 0.5), and (3,1) vs (3,2) in the same numbers. The second quota is used without any cut.
- **H2 REFUTED.** (2,1) vs (3,1) (same second quota 1): the 323 uncut partitions differ in 322, 322, 200 and 0 partitions in the four cells. They are all equal in only one cell ("or" e = 0.5).
- **H3 SUPPORTED as worded.** Full-group φ is at most 1e-9 for all six pairs in all four cells. It is exactly 0 in some, and **negative** in others (for example (2,1): −0.162124 and (3,1): −0.178687 at state 00001; (3,2): −0.019342 for "and" and −0.004836 for "or" e = 0.5).

## Why (the reading)

At an L = 1 state S uses the second quota, so the effect side of uncut partitions depends on it. Equal second quotas do not give equal partitions: the cause side looks at past states, and a present L = 1 can come from a past L = 0 (the latch turns on when S and all parties are on), where the first quota applies. This reading was not tested.

## Post-hoc (not scored)

- In every cell exactly one of the 323 uncut partitions has the same φ for (2,1) and (2,3) (322 of 323 differ), apart from "or" e = 0.0 where 8 are equal. I did not look at which.
- "or" e = 0.5 is the only cell where the shared-second-quota pair is fully equal.

## Limits

One L = 1 state per cell, four cells, r = 0.1, six pairs; the state is not the best state (every L = 1 state has full-group φ at most 0).

## Reproduce

`python org_frontier/studies/quota_ls_rule_L1_side/run.py --quick`, then `run.py --write` (about 3 minutes).
