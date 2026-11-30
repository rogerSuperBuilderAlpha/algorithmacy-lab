# Findings: a mixed cut's backward-looking cost is the two costs added together, at every quota

Official grid: 224 networks, eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, both the all-on and all-off states, a mixed cut of one hub-to-people link and a one-person outgoing cut. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at b37c5fcabc0fed45860ccefc5e35692335dee933. All bars held; no predictions refuted. Misses: none.

- H1: 224/224, the measured backward-looking mixed-cut cost equals the sum of the two measured separate backward-looking costs.

Worked example, even rates, four people, 0.20/0.20/0.14/0.14: when the hub needs everyone and everyone is on, the hub-cut cost is 0.164602, the people-outgoing cost is 0.142652, and the mixed cut costs 0.307254, which is the two added together. When the quota is 3 and everyone is on, the two pieces are 0.100885 and 0.087432, and the mixed cut costs 0.188317, again the two added together. The whole-network score is 0.368599 in the first case and 0 in the second.

Worked example, uneven rates, four people, 0.09/0.23 for the hub and 0.08/0.26 for the people: when the quota is 3 and everyone is off, the people-outgoing piece is free, the hub-cut cost is 0.073529, and the mixed cut costs the same 0.073529.

The 224 official networks are the only official cases. The candidate was read off unofficial checks that used other rates, and those checks are not official cases here. `run.py` was written after the hypotheses commit and was not changed after the official run. This study does not claim a closed-form formula for the people-outgoing piece of the mixed cut.

`--quick` expect:

    p10=0.2 p01=0.2 q10=0.14 q01=0.14 m=4 k=4 on sys=0.368599 hub=0.164602 people=0.142652 mixed=0.307254 sum=0.307254
    p10=0.2 p01=0.2 q10=0.14 q01=0.14 m=4 k=3 on sys=0.000000 hub=0.100885 people=0.087432 mixed=0.188317 sum=0.188317
    p10=0.09 p01=0.23 q10=0.08 q01=0.26 m=4 k=3 off sys=0.000000 hub=0.073529 people=0.000000 mixed=0.073529 sum=0.073529
