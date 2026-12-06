# Findings: the two-person formula at quota two, when everyone is off, uses the flipped mixture weights

Official grid: 32 all-off networks at quota 2, eight fresh 4-tuples, m = 2, 3, 4, and 5. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at fec299f3ba6b17bab8d471b0faa6b44a51c2ce8b. All bars held; no predictions refuted. Misses: none.

- C1: 32/32, for a one-person outgoing cut, the flipped-weight formula at quota 2 in the all-off state equals the usual one-person formula divided by the same D. The largest difference was 2.78e-17.
- H1: 32/32, in every official all-off network where the quota is 2, the measured backward-looking cost matches the flipped-weight candidate divided by the general D at quota 2. The largest difference was 1.25e-16.
- H2: 32/32, in every official all-off network where the quota is 2, the usual unflipped formula, divided by the same D, misses the measured cost. The measured cost was always smaller than that unflipped formula. The smallest miss was 0.010800, and the largest was 0.365661.

Worked example, even rates, four people, 0.13/0.13/0.10/0.10: the cost is 0.051908, matching the flipped-weight formula. The unflipped formula gives 0.220577. With five people, the cost is 0.034892; the unflipped formula gives 0.148268.

Worked example, uneven rates, four people, 0.10/0.26 for the hub and 0.07/0.29 for the people: the cost is 0.054180, matching the flipped-weight formula. The unflipped formula gives 0.232618.

The 32 official all-off quota-2 networks are the only official cases. The candidate was read off the official `people_cause_s2_off` quota-2 rows, and those rows are not official cases here. `run.py` was written after the hypotheses commit and was not changed after the official run. This study does not claim a formula for other quotas, or for the all-on state, and it does not claim that the forward-looking formula flips.

`--quick` expect:

    p10=0.13 p01=0.13 q10=0.1 q01=0.1 m=4 k=2 off sys=0.000000 cau=0.051908 pred=0.051908 old=0.220577
    p10=0.13 p01=0.13 q10=0.1 q01=0.1 m=5 k=2 off sys=0.000000 cau=0.034892 pred=0.034892 old=0.148268
    p10=0.1 p01=0.26 q10=0.07 q01=0.29 m=4 k=2 off sys=0.000000 cau=0.054180 pred=0.054180 old=0.232618
