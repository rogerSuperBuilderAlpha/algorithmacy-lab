# Findings: when the other side of a one-person cut is also free

Official grid: 224 networks, eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, both the all-on and all-off states, a one-person outgoing cut looking backward. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at 0face6e6a8ed5eb4e2446f36f63fcf1e6ebad3eb. All bars held; no predictions refuted. Misses: none.

- C1: 64/64, in the two already-studied regimes the measured backward-looking cost matches the already-confirmed formula.
- H1: 80/80, in all-off networks where the hub does not need just one person, the measured backward-looking cost is 0.
- H2: 80/80, in all-on networks where the hub does not need everyone, the measured backward-looking cost is greater than 1e-9.

Worked example, even rates, four people, 0.13/0.13/0.11/0.11: when the hub needs everyone and everyone is on, the backward-looking cost is 0.246469, matching the earlier formula. When the quota is 3 and everyone is on, the cost is 0.120250, not free, and not equal to the earlier formula. When the quota is 3 and everyone is off, the cost is 0.

Worked example, uneven rates, four people, 0.07/0.19/0.06/0.25: in the already-studied all-off case where the hub needs one person, the cost is 0.383392. When the quota is 3 and everyone is off, the cost is 0. When the quota is 3 and everyone is on, the cost is 0.100473, not free.

The 224 official networks are the only official cases. The candidate was read off unofficial checks that used already-published rates, and those rows are not official cases here. `run.py` was written after the hypotheses commit and was not changed after the official run. No closed-form cost is claimed for the all-on cases that are not free.

`--quick` expect:

    p10=0.13 p01=0.13 q10=0.11 q01=0.11 m=4 k=4 on known=1 sys=0.710455 cau=0.246469 pred=0.246469
    p10=0.13 p01=0.13 q10=0.11 q01=0.11 m=4 k=3 on known=0 sys=0.000000 cau=0.120250 pred=0.246469
    p10=0.07 p01=0.19 q10=0.06 q01=0.25 m=4 k=3 off known=0 sys=0.000000 cau=0.000000 pred=0.383392
