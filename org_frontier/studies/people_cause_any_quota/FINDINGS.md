# Findings: a backward-looking formula for the all-on people-outgoing cut, at every quota

Official grid: 112 all-on networks, eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, a one-person outgoing cut. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at ae013a2e2834024f6c21a57d18cbc8be7fe177b6. All bars held; no predictions refuted. Misses: none.

- C1: 32/32, in the already-studied all-on case where the hub needs everyone, the new formula equals the already-confirmed backward-looking people-outgoing formula. This is a formula-to-formula check and did not use a new official run.
- H1: 112/112, in every official all-on network, at every quota, the measured backward-looking cost matches the candidate.

Worked example, even rates, four people, 0.21/0.21/0.10/0.10: when the hub needs everyone, the backward-looking one-person outgoing cost is 0.132300, matching both the new formula and the earlier one. When the quota is 3, the same cut costs 0.083269, matching the new formula. The whole-network score is 0.337148 in the first case and 0 in the second.

Worked example, uneven rates, four people, 0.08/0.24 for the hub and 0.06/0.27 for the people: when the quota is 1 and everyone is on, the cost is 0.043319, matching the new formula.

The 112 official all-on networks are the only official cases. The candidate was read off official `people_cause_mid` all-on rows that used other rates, and those rows are not official cases here. `run.py` was written after the hypotheses commit and was not changed after the official run. This study does not claim a formula for a two-person outgoing cut, or for the all-off state outside the already-studied case.

`--quick` expect:

    p10=0.21 p01=0.21 q10=0.1 q01=0.1 m=4 k=4 on sys=0.337148 cau=0.132300 pred=0.132300
    p10=0.21 p01=0.21 q10=0.1 q01=0.1 m=4 k=3 on sys=0.000000 cau=0.083269 pred=0.083269
    p10=0.08 p01=0.24 q10=0.06 q01=0.27 m=4 k=1 on sys=0.000000 cau=0.043319 pred=0.043319
