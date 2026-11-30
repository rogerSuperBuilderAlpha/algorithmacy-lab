# Findings: a mixed cut's forward-looking cost at every quota

Official grid: 224 networks, eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, both the all-on and all-off states, a mixed cut of one hub-to-people link and one people-outgoing link, plus the two matching one-family cuts. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at f1ed9f609423219b15d6111d243802ce51cc4741. All bars held; no predictions refuted. Misses: none.

- C1: 64/64 known-regime hub-cut forward-looking cost, and 64/64 known-regime people-outgoing forward-looking cost, match the already-confirmed formulas.
- C2: 64/64, in those same networks the measured mixed forward-looking cost matches the sum of the two already-confirmed formulas.
- H1: 224/224, the measured mixed forward-looking cost equals the measured hub-cut cost plus the measured people-outgoing cost, at every quota.

Worked example, even rates, four people, 0.18/0.18/0.12/0.12: when the hub needs everyone and everyone is on, the hub-cut cost is 0.401059, the people-outgoing cost is 0.350960, and the mixed cost is 0.752019, the sum of the two. When the quota is 3 and everyone is on, the people-outgoing cut is free, and the mixed cost is 0.401059, equal to the hub-cut cost alone. The whole-network score is 0.442023 in the known case and 0 in the other.

Worked example, uneven rates, four people, 0.10/0.23/0.09/0.28: in the already-studied all-off case where the hub needs one person, the hub-cut cost is 0.171766, the people-outgoing cost is 0.170477, and the mixed cost is 0.342243. When the quota is 3 and everyone is off, the people-outgoing cut is free, and the mixed cost is 0.171766, equal to the hub-cut cost alone.

The 224 official networks are the only official cases. Earlier official rows, and the rates used there, are not official cases here. `run.py` was written after the hypotheses commit and was not changed after the official run. This study does not claim a backward-looking formula for a mixed or people-outgoing cut at every quota.

`--quick` expect:

    p10=0.18 p01=0.18 q10=0.12 q01=0.12 m=4 k=4 on known=1 sys=0.442023 hub=0.401059 people=0.350960 mixed=0.752019 sum=0.752019
    p10=0.18 p01=0.18 q10=0.12 q01=0.12 m=4 k=3 on known=0 sys=0.000000 hub=0.401059 people=0.000000 mixed=0.401059 sum=0.401059
    p10=0.1 p01=0.23 q10=0.09 q01=0.28 m=4 k=3 off known=0 sys=0.000000 hub=0.171766 people=0.000000 mixed=0.171766 sum=0.171766
