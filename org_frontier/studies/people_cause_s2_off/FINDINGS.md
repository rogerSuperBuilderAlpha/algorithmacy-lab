# Findings: when everyone is off, a two-person outgoing cut is free exactly when the quota is at least three

Official grid: 112 all-off networks, eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, a two-person outgoing cut. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at e9393b03a7eff3583cefd8a36c13a8da2e70e604. All bars held; no predictions refuted. Misses: none.

- C1: 32/32, in every official all-off network where the quota is 1, the measured backward-looking cost matches the already-confirmed two-person formula. The largest difference was 5.55e-16.
- H1: 48/48, in every official all-off network where the quota is at least 3, the two-person outgoing cut is free. The measured cost was exactly 0 in all 48 networks.
- H2: 32/32, in every official all-off network where the quota is 2, the two-person outgoing cut is not free. The smallest cost was 0.005373, and the largest was 0.108595.

Worked example, even rates, four people, 0.14/0.14/0.09/0.09: when the quota is 1, the cost is 0.414348, matching the already-confirmed formula, and the whole-network score is 0.644012. When the quota is 2, the cost is 0.049887, which is not free. When the quota is 3 or 4, the cut is free.

Worked example, uneven rates, four people, 0.11/0.25 for the hub and 0.08/0.30 for the people: when the quota is 1, the cost is 0.460525, matching the already-confirmed formula. When the quota is 2, the cost is 0.052336. When the quota is 3, the cut is free.

The 112 official all-off networks are the only official cases. The candidate was read off the two-person outgoing piece of already-published official `mixed_cause_s2` rows, and those rows are not official cases here. `run.py` was written after the hypotheses commit and was not changed after the official run. This study does not claim a closed-form formula for the non-free quota-2 cases.

`--quick` expect:

    p10=0.14 p01=0.14 q10=0.09 q01=0.09 m=4 k=4 off sys=0.000000 cau=0.000000 pred=na
    p10=0.14 p01=0.14 q10=0.09 q01=0.09 m=4 k=2 off sys=0.000000 cau=0.049887 pred=na
    p10=0.11 p01=0.25 q10=0.08 q01=0.3 m=4 k=1 off sys=0.418121 cau=0.460525 pred=0.460525
