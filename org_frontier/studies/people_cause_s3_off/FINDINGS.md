# Findings: when everyone is off, a three-person outgoing cut is free at quota four or more, and uses weights 1/8, 1/2, and 7/8 at quotas one, two, and three

Official grid: 96 all-off networks, eight fresh 4-tuples, m = 3, 4, and 5, every quota k from 1 through m, a three-person outgoing cut. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at ace5e148d20641d8425edab90b9880922d8b3919. All bars held; no predictions refuted. Misses: none.

- C1: 24/24, in every official all-off network where the quota is 1, the measured backward-looking cost matches the usual formula with mixture weight 1/8, divided by the general D at quota 1. The largest difference was 6.66e-16.
- H1: 24/24, in every official all-off network where the quota is at least 4, the three-person outgoing cut is free. The measured cost was exactly 0 in all 24 networks.
- H2: 24/24, in every official all-off network where the quota is 3, the measured cost matches the formula with mixture weight 7/8, divided by the general D at quota 3. The largest difference was 4.86e-17.
- H3: 24/24, in every official all-off network where the quota is 2, the measured cost matches the formula with mixture weight 1/2, divided by the general D at quota 2. The largest difference was 1.39e-16.

Worked example, even rates, four people, 0.15/0.15/0.11/0.11: when the quota is 1, the cost is 0.504271, matching the usual 1/8 formula. When the quota is 2, the cost is 0.110263, matching the 1/2 formula. When the quota is 3, the cost is 0.013187, matching the 7/8 formula. When the quota is 4, the cut is free.

Worked example, uneven rates, four people, 0.09/0.27 for the hub and 0.06/0.28 for the people: when the quota is 1, the cost is 0.737813. When the quota is 2, the cost is 0.130933. When the quota is 3, the cost is 0.014415. When the quota is 4, the cut is free.

The 96 official all-off networks are the only official cases. The candidate was read off unofficial checks on already-published `people_cause_s2_off` rates, and those checks are not official cases here. `run.py` was written after the hypotheses commit and was not changed after the official run. This study does not claim a formula for a two-person cut, or for the all-on state, and it does not claim that the forward-looking formula flips.

`--quick` expect:

    p10=0.15 p01=0.15 q10=0.11 q01=0.11 m=4 k=4 off sys=0.000000 cau=0.000000 pred=na
    p10=0.15 p01=0.15 q10=0.11 q01=0.11 m=4 k=3 off sys=0.000000 cau=0.013187 pred=0.013187
    p10=0.09 p01=0.27 q10=0.06 q01=0.28 m=4 k=2 off sys=0.000000 cau=0.130933 pred=0.130933
