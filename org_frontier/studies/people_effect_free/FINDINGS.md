# Findings: when a one-person outgoing cut is free

Official grid: 224 networks, eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, both the all-on and all-off states, a one-person outgoing cut. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at 85a8f640af7c1df0b577d182e2930efafa93c125. All bars held; no predictions refuted. Misses: none.

- C1: 64/64, in the two already-studied regimes the measured forward-looking cost matches the already-confirmed formula.
- H1: 160/160, outside those two regimes the measured forward-looking cost is 0.

Worked example, even rates, four people, 0.19/0.19/0.13/0.13: when the hub needs everyone and everyone is on, the one-person outgoing cost is 0.322974, matching the earlier formula. When the quota is 3 and everyone is on, the same cut is free. The whole-network score is 0.403504 in the known case and 0 in the other.

Worked example, uneven rates, four people, 0.11/0.21/0.05/0.29: in the already-studied all-off case where the hub needs one person, the cost is 0.162996. When the quota is 3 and everyone is off, the cut is free.

The 224 official networks are the only official cases. The candidate was read off already-published mixed-cut rows that used other rates, and those rows are not official cases here. `run.py` was written after the hypotheses commit and was not changed after the official run. This study does not claim a backward-looking formula for a people-outgoing cut at every quota.

`--quick` expect:

    p10=0.19 p01=0.19 q10=0.13 q01=0.13 m=4 k=4 on known=1 sys=0.403504 people=0.322974 pred=0.322974
    p10=0.19 p01=0.19 q10=0.13 q01=0.13 m=4 k=3 on known=0 sys=0.000000 people=0.000000 pred=0.322974
    p10=0.11 p01=0.21 q10=0.05 q01=0.29 m=4 k=3 off known=0 sys=0.000000 people=0.000000 pred=0.162996
