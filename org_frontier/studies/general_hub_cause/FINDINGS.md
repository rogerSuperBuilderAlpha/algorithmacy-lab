# Findings: a replacement backward-looking formula for a hub-to-people cut at every quota

Official grid: 224 networks, eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, both the all-on and all-off states, e = 1 and e = 2. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at ae0e1f5cc9ab6f6edd7bb9fdc8bab1b442527154. All bars held; no predictions refuted. Misses: none.

- C1: 64/64, in the two already-studied regimes the new D equals the earlier D.
- C2: 64/64 known-regime cause at e = 1 and 64/64 at e = 2.
- C3: 224/224 measured forward-looking cost matches the already-confirmed quota-independent formula at e = 1 and at e = 2.
- H1: 224/224 one-link cause equals the forward-looking cost divided by the new D.
- H2: 224/224 two-link cause equals the forward-looking cost divided by the new D.
- H3: 224/224, the two-link cause is twice the one-link cause.

Worked example, even rates, four people, 0.12/0.12/0.16/0.16: when the hub needs everyone and everyone is on, the one-link backward-looking cost is 0.245440 and the two-link cost is 0.490881, matching both the new formula and the earlier one. When the quota is 3 and everyone is on, the one-link cost is 0.114997 and the two-link cost is 0.229993, matching the new formula. The earlier D does not apply in that case. The whole-network score is 0.784841 in the known case and 0 in the other.

Worked example, uneven rates, four people, 0.08/0.25/0.08/0.27: in the already-studied all-off case where the hub needs one person, the one-link cause is 0.326866. When the quota is 3 and everyone is off, the one-link cause is 0.073687 and the two-link cause is 0.147373, matching the new formula.

The candidate was read off the official rows of `hub_cause_beyond_two` (and also matches the already-landed official rows of `hub_cut_any_quota`). Those rows and rates are not official cases here. `run.py` was written after the hypotheses commit and was not changed after the official run.

`--quick` expect:

    p10=0.12 p01=0.12 q10=0.16 q01=0.16 m=4 k=4 on known=1 sys=0.784841 e1cau=0.245440 pred=0.245440 e2cau=0.490881 pred=0.490881
    p10=0.12 p01=0.12 q10=0.16 q01=0.16 m=4 k=3 on known=0 sys=0.000000 e1cau=0.114997 pred=0.114997 e2cau=0.229993 pred=0.229993
    p10=0.08 p01=0.25 q10=0.08 q01=0.27 m=4 k=3 off known=0 sys=0.000000 e1cau=0.073687 pred=0.073687 e2cau=0.147373 pred=0.147373
