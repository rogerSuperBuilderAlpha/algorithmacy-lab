# Findings: the earlier backward-looking hub-cut formula outside the two already-studied cases

Official grid: 224 networks, eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, both the all-on and all-off states, e = 1 and e = 2. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered at 15956b743260a2c703d0e23fd718edecb58ecc7a. All bars held; no predictions refuted. Misses: none.

- C1: 16/16 even-rate cause predictions match `cause_effect_link_cuts` at k = m, and 16/16 all-off predictions equal the all-on predictions when the rates are even.
- C2: 64/64 known-regime cause at e = 1 and 64/64 at e = 2.
- H1: 160/160 other networks miss the earlier cause formula by more than 0.001 at e = 1, and 160/160 at e = 2. The smallest official miss was 0.006484.
- H2: 224/224, the two-link cause is twice the one-link cause.

Worked example, even rates, four people, 0.14/0.14/0.18/0.18: when the hub needs everyone and everyone is on, the one-link cause is 0.206877 and the two-link cause is 0.413754, matching the earlier formula. When the quota is 3 and everyone is on, the one-link cause is 0.104856 (the earlier formula still says 0.206877) and the two-link cause is 0.209711, exactly twice. The whole-network score is 0.642582 in the known case and 0 in the other.

Worked example, uneven rates, four people, 0.07/0.26/0.06/0.30: in the already-studied all-off case where the hub needs one person, the one-link cause is 0.364340 and the two-link cause is 0.728679. When the quota is 3 and everyone is off, the one-link cause is 0.076816 (the earlier formula still says 0.364340) and the two-link cause is 0.153632, exactly twice.

`run.py` was written after the hypotheses commit and was not changed after the official run. The post-hoc look at the already-landed `hub_cut_any_quota` rows used other rates and is not an official case. No replacement cause formula is claimed for the 160 other networks.

`--quick` expect:

    p10=0.14 p01=0.14 q10=0.18 q01=0.18 m=4 k=4 on known=1 sys=0.642582 e1cau=0.206877 pred=0.206877 e2cau=0.413754 pred=0.413754
    p10=0.14 p01=0.14 q10=0.18 q01=0.18 m=4 k=3 on known=0 sys=0.000000 e1cau=0.104856 pred=0.206877 e2cau=0.209711 pred=0.413754
    p10=0.07 p01=0.26 q10=0.06 q01=0.3 m=4 k=3 off known=0 sys=0.000000 e1cau=0.076816 pred=0.364340 e2cau=0.153632 pred=0.728679
