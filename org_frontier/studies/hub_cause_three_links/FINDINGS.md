# Findings: a three-link hub-to-people cut at every quota

Official grid: 192 networks, eight fresh 4-tuples, m = 3, 4, and 5, every quota k from 1 through m, both the all-on and all-off states, e = 1 and e = 3. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at 3385378eeb1cbdc37e73cdf616bb857c851a18f2. All bars held; no predictions refuted. Misses: none.

- C1: 48/48, in the two already-studied regimes the D used here equals the earlier D.
- C2: 192/192 measured forward-looking cost matches the already-confirmed quota-independent formula at e = 1 and at e = 3.
- C3: 48/48 known-regime cause at e = 1 and 48/48 at e = 3.
- H1: 192/192 one-link cause equals the forward-looking cost divided by D.
- H2: 192/192 three-link cause equals the forward-looking cost divided by D.
- H3: 192/192, the three-link cause is exactly three times the one-link cause.

Worked example, even rates, four people, 0.17/0.17/0.11/0.11: when the hub needs everyone and everyone is on, the one-link backward-looking cost is 0.204230 and the three-link cost is 0.612690, matching both the new formula and the earlier one. When the quota is 3 and everyone is on, the one-link cost is 0.114667 and the three-link cost is 0.344002, matching the new formula. The whole-network score is 0.484666 in the known case and 0 in the other.

Worked example, uneven rates, four people, 0.09/0.22/0.07/0.26: in the already-studied all-off case where the hub needs one person, the one-link cause is 0.318421 and the three-link cause is 0.955262. When the quota is 3 and everyone is off, the one-link cause is 0.075109 and the three-link cause is 0.225328, matching the new formula.

The 192 official networks are the only official cases. The formula was already confirmed at e = 1 and e = 2 on other rates; those rows are not official cases here. `run.py` was written after the hypotheses commit and was not changed after the official run.

`--quick` expect:

    p10=0.17 p01=0.17 q10=0.11 q01=0.11 m=4 k=4 on known=1 sys=0.484666 e1cau=0.204230 pred=0.204230 e3cau=0.612690 pred=0.612690
    p10=0.17 p01=0.17 q10=0.11 q01=0.11 m=4 k=3 on known=0 sys=0.000000 e1cau=0.114667 pred=0.114667 e3cau=0.344002 pred=0.344002
    p10=0.09 p01=0.22 q10=0.07 q01=0.26 m=4 k=3 off known=0 sys=0.000000 e1cau=0.075109 pred=0.075109 e3cau=0.225328 pred=0.225328
