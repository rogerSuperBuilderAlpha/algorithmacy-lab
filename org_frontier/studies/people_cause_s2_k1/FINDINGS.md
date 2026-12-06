# Findings: the two-person formula at quota one uses the flipped mixture weights

Official grid: 32 all-on networks, eight fresh 4-tuples, m = 2, 3, 4, and 5, quota k = 1, a two-person outgoing cut. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at 0fae660f51a9eaeb96e1604a63b8e640a5004082. All bars held; no predictions refuted. Misses: none.

- C1: 32/32, for a one-person outgoing cut, the flipped-weight formula equals the already-confirmed backward-looking one-person formula at quota 1. This is a formula-to-formula check and did not use a new official run.
- H1: 32/32, in every official all-on network at quota 1, the measured backward-looking cost of a two-person outgoing cut matches the flipped-weight candidate. The largest difference was 1.53e-16.
- H2: 32/32, the old unflipped formula misses on every official network. The smallest miss was 0.010048, and the largest was 0.384542.

Worked example, even rates, four people, 0.18/0.18/0.11/0.11: when the quota is 1 and everyone is on, the measured cost is 0.020571, matching the flipped-weight candidate. The old unflipped formula says 0.083432. The whole-network score is 0.

Worked example, even rates, five people, 0.18/0.18/0.11/0.11: the measured cost is 0.010031, matching the candidate. The old formula says 0.040681.

Worked example, uneven rates, four people, 0.09/0.23 for the hub and 0.06/0.26 for the people: the measured cost is 0.019446, matching the candidate. The old formula says 0.077295.

The 32 official all-on quota-1 networks are the only official cases. The candidate was read off unofficial checks on already-published `people_cause_mid` rates and off the official `people_cause_s2` quota-1 rows, and those checks and rows are not official cases here. `run.py` was written after the hypotheses commit and was not changed after the official run. This study does not claim a formula for other quotas, or for the all-off state.

`--quick` expect:

    p10=0.18 p01=0.18 q10=0.11 q01=0.11 m=4 k=1 on sys=-0.000000 cau=0.020571 pred=0.020571 old=0.083432
    p10=0.18 p01=0.18 q10=0.11 q01=0.11 m=5 k=1 on sys=0.000000 cau=0.010031 pred=0.010031 old=0.040681
    p10=0.09 p01=0.23 q10=0.06 q01=0.26 m=4 k=1 on sys=0.000000 cau=0.019446 pred=0.019446 old=0.077295
