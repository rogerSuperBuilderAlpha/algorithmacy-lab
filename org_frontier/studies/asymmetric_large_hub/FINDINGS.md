# Findings: named-cut cost formulas at a hub with six people

Official grid: 16 networks, eight fresh 4-tuples, m = 6 only, the all-on case where the hub needs everyone (k = 6) and the all-off twin where the hub needs one person (k = 1). PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at 02a5118b00f79fda25f8214173ad51e36bf56d5e. All bars held; no predictions refuted. Misses: none.

- C1: even-rate predictions match the even-rate formulas already on the repo, including `cause_effect_link_cuts` where that applies (system 2/2, people effect 4/4 and cause 4/4, hub effect 4/4 and cause 4/4, mixed effect 2/2 and cause 2/2).
- C2: 16/16, the whole-network score equals `asymmetric_noise_law` at m = 6.
- H1: 16/16 people-outgoing effect and 16/16 cause at s = 1, and 16/16 effect and 16/16 cause at s = 2.
- H2: 16/16 hub-to-people effect and 16/16 cause at e = 1, and 16/16 effect and 16/16 cause at e = 2. The two-link values are twice the one-link values in all 16/16 networks, on both sides.
- H3: 16/16 mixed (1, 1) effect and 16/16 cause.
- H4: 48/48 effect and 48/48 cause, adding or removing the people-to-people cells leaves the people-outgoing and mixed-cut values unchanged (exact 0.0).

Smallest whole-network score: 0.057459 (even rates 0.27 and 0.22, all-on). Largest: 0.572731 (rates 0.24/0.06 for the hub and 0.14/0.14 for the people, all-on). Smallest one-link hub-to-people effect: 0.091706 (rates 0.24/0.06/0.28/0.07, all-on). Largest: 0.377246 (the all-off twin of that same setting).

Worked example, even rates, six people, 0.11/0.11/0.15/0.15: both states have whole-network score 0.326025, one-person outgoing effect 0.279230 and cause 0.094674, one-link hub-to-people effect 0.256962 and cause 0.087123, two-link hub-to-people effect 0.513923, and mixed (1, 1) effect 0.536192.

Worked example, uneven rates, six people, 0.06/0.24/0.07/0.28: all-on whole-network score 0.111437, one-person outgoing effect 0.408658, one-link hub-to-people effect 0.377246, mixed (1, 1) effect 0.785903. All-off whole-network score 0.362251, one-person outgoing effect 0.094272, one-link hub-to-people effect 0.091706, mixed (1, 1) effect 0.185978.

`run.py` was written after the hypotheses commit and was not changed after the official run, except for one later fix: the default cache directory was changed from `/workspace/large-hub-cache` to `/tmp/asymmetric-large-hub-cache` so the published `--quick` check can create the cache on GitHub Actions. The official results, scoring, and predictions were not changed. One exploratory six-person probe used other rates and is not an official case. A seven-person network was not part of the official grid.

`--quick` expect:

    p10=0.11 p01=0.11 q10=0.15 q01=0.15 m=6 k=6 on sys=0.326025 law=0.326025 s1eff=0.279230 pred=0.279230 e1eff=0.256962 pred=0.256962 e1s1eff=0.536192 pred=0.536192
