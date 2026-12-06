# Findings: the hub-to-people cut does not depend on the quota

Official grid: 224 networks, eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, both the all-on and all-off states, e = 1 and e = 2. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at c6302f5a9dfd015ee52e6439f8830f1a75d6bfab. All bars held; no predictions refuted. Misses: none.

- C1: 16/16 even-rate effect predictions match `cause_effect_link_cuts` at k = m, and 16/16 all-off predictions equal the all-on predictions when the rates are even.
- C2: 64/64 known-regime cause at e = 1 and 64/64 at e = 2.
- H1: 112/112 all-on effect at e = 1 and 112/112 at e = 2, every k.
- H2: 112/112 all-off effect at e = 1 and 112/112 at e = 2, every k.
- H3: 224/224, the two-link effect is twice the one-link effect.

Smallest one-link effect: 0.099129 (m = 5, k = 1, all-off, 0.05/0.23/0.09/0.31). Largest: 0.525444 (m = 2, k = 2, all-off, 0.23/0.05/0.15/0.15).

Worked example, even rates, four people, 0.13/0.13/0.16/0.16: every quota and both states have one-link effect 0.324195 and two-link effect 0.648389. The whole-network score is 0.709687 only in the two already-studied cases (all-on with k = 4, and all-off with k = 1); it is 0 in the other six. The backward-looking cost matches the earlier formula only in those two cases (0.230605).

Worked example, uneven rates, four people, 0.05/0.23/0.09/0.31: every all-on quota has one-link effect 0.375931; every all-off quota has one-link effect 0.143665. The whole-network score is 0.381021 (all-on, k = 4) and 0.526902 (all-off, k = 1), and 0 otherwise.

`run.py` was written after the hypotheses commit and was not changed after the official run. Exploratory probes used other rates and are not official cases.

`--quick` expect:

    p10=0.13 p01=0.13 q10=0.16 q01=0.16 m=4 k=4 on sys=0.709687 e1eff=0.324195 pred=0.324195 e2eff=0.648389 pred=0.648389
    p10=0.13 p01=0.13 q10=0.16 q01=0.16 m=4 k=3 on sys=0.000000 e1eff=0.324195 pred=0.324195 e2eff=0.648389 pred=0.648389
    p10=0.05 p01=0.23 q10=0.09 q01=0.31 m=4 k=3 off sys=0.000000 e1eff=0.143665 pred=0.143665 e2eff=0.287330 pred=0.287330
