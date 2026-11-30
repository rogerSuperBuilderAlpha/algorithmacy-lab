# Findings: the two-person formula misses when the quota is one

Official grid: 112 all-on networks, eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, a two-person outgoing cut. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at 9bfb3bf1d260f91ca1085650b4b6e9df1895162e. All bars held; no predictions refuted. Misses: none.

- C1: 32/32, in the already-studied all-on case where the hub needs everyone, the new formula equals the already-confirmed backward-looking two-person formula. This is a formula-to-formula check and did not use a new official run.
- H1: 80/80, in every official all-on network where the quota is at least 2, the measured backward-looking cost matches the candidate. The largest difference was 4.44e-16.
- H2: 32/32, in every official all-on network where the quota is 1, the candidate misses. The smallest miss was 0.010986, and the largest was 0.372367. In every one of those 32 networks, the measured cost was smaller than the candidate.

Worked example, even rates, four people, 0.22/0.22/0.12/0.12: when the hub needs everyone, the backward-looking two-person outgoing cost is 0.213179, matching the candidate. When the quota is 3, the same cut costs 0.137622, again matching. When the quota is 1, the measured cost is 0.018669, but the candidate says 0.072967. The whole-network score is 0.308257 in the first case and 0 in the other two.

Worked example, uneven rates, four people, 0.10/0.22 for the hub and 0.07/0.28 for the people: when the quota is 1 and everyone is on, the measured cost is 0.019651, but the candidate says 0.078495.

The 112 official all-on networks are the only official cases. The candidate, and the predicted miss at quota 1, were read off unofficial checks on already-published `people_cause_mid` rates, and those checks are not official cases here. `run.py` was written after the hypotheses commit and was not changed after the official run. This study does not claim a replacement formula for the quota-1 cases.

`--quick` expect:

    p10=0.22 p01=0.22 q10=0.12 q01=0.12 m=4 k=4 on sys=0.308257 cau=0.213179 pred=0.213179
    p10=0.22 p01=0.22 q10=0.12 q01=0.12 m=4 k=3 on sys=0.000000 cau=0.137622 pred=0.137622
    p10=0.1 p01=0.22 q10=0.07 q01=0.28 m=4 k=1 on sys=-0.000000 cau=0.019651 pred=0.078495
