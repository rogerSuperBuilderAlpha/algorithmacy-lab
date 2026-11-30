# Findings: a mixed cut with a two-person outgoing piece still adds backward, at every quota

Official grid: 224 networks, eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, both the all-on and all-off states, a mixed cut of one hub-to-people link and a two-person outgoing cut. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at c8839a85913c999734a878f1d305ca3acbe49d97. All bars held; no predictions refuted. Misses: none.

- H1: 224/224, the measured backward-looking mixed-cut cost equals the sum of the two measured separate backward-looking costs. The largest difference was 2.22e-16. That includes every all-on network at quota 1, every all-on network at a higher quota, and all 112 all-off networks.

Worked example, even rates, four people, 0.16/0.16/0.10/0.10: when the hub needs everyone and everyone is on, the hub-cut cost is 0.219818, the two-person outgoing cost is 0.349408, and the mixed cut costs 0.569226, which is the two added together. When the quota is 3 and everyone is on, the two pieces are 0.119498 and 0.189947, and the mixed cut costs 0.309445, again the two added together. The whole-network score is 0.532040 in the first case and 0 in the second.

Worked example, uneven rates, four people, 0.12/0.22 for the hub and 0.07/0.25 for the people: when the quota is 3 and everyone is off, the two-person outgoing piece is free, the hub-cut cost is 0.074024, and the mixed cut costs the same 0.074024.

The 224 official networks are the only official cases. The candidate was read off unofficial checks that used already-published `mixed_cause_any_quota` rates, and those checks are not official cases here. `run.py` was written after the hypotheses commit and was not changed after the official run. This study does not claim a closed-form formula for the two-person outgoing piece of the mixed cut.

`--quick` expect:

    p10=0.16 p01=0.16 q10=0.1 q01=0.1 m=4 k=4 on sys=0.532040 hub=0.219818 people=0.349408 mixed=0.569226 sum=0.569226
    p10=0.16 p01=0.16 q10=0.1 q01=0.1 m=4 k=3 on sys=0.000000 hub=0.119498 people=0.189947 mixed=0.309445 sum=0.309445
    p10=0.12 p01=0.22 q10=0.07 q01=0.25 m=4 k=3 off sys=0.000000 hub=0.074024 people=0.000000 mixed=0.074024 sum=0.074024
