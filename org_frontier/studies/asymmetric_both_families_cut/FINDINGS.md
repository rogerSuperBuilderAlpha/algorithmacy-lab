# Findings: asymmetric_both_families_cut

Official 64-network grid. PyPhi 1.2.1.dev1470+gb78d0e342. Pre-registered in GitHub commit `d6129f8701323b3dce0b14c58f20c28e65f37a9b` before the grid ran. `run.py` was written after that commit and was not changed after the official run. Misses: none. No prediction was refuted.

Controls:
- C1 even-rate algebra vs `cause_effect_link_cuts.value` for Eh = first e, S = first s: 24/24 effect and 24/24 cause (largest difference 2.2e-16 on both sides). The 24 checks include the (2, 1) and (1, 2) pairs at m = 2, which the hypotheses had worded as m >= 3; those extra cases also held.
- C2 system phi vs `asymmetric_noise_law`: 64/64 (largest difference 2.2e-15).

Hypotheses:
- H1 one-and-one effect, all-on: 32/32 (largest difference 4.4e-15).
- H2 one-and-one cause, all-on: 32/32 (largest difference 4.4e-16).
- H3 other mixed pairs, all-on: 32/32 effect and 32/32 cause for (2, 1) and for (1, 2) (largest differences 6.7e-15 and 6.7e-16). Includes m = 2, as above.
- H4 all-off is the rate flip: 32/32 for (1, 1) on both sides, and 32/32 for (2, 1) and (1, 2) on both sides (largest differences 8.9e-16 and 2.0e-15).
- H5 full vs hub-only people-outgoing cells: exact 0.0 in 192 + 192 mixed cuts.

Smallest official one-and-one effect 0.232371 (m = 5, all-off, 0.07 / 0.25 / 0.08 / 0.29). Largest 1.057866 (m = 2, all-on, 0.12 / 0.12 / 0.08 / 0.29). Smallest one-and-one cause 0.093538 (m = 5, all-on, 0.28 / 0.28 / 0.19 / 0.19). Largest 1.324769 (m = 2, all-off, 0.07 / 0.25 / 0.08 / 0.29).

Worked examples, m = 4:
- even 0.12 / 0.12 / 0.17 / 0.17, both twins: sys 0.784493, (1,1) effect 0.645978 cause 0.506999, (2,1) effect 0.951344 cause 0.746667, (1,2) effect 0.934003 cause 0.733056.
- uneven 0.07 / 0.25 / 0.08 / 0.29 all-on: sys 0.328377, (1,1) effect 0.840278 cause 0.248176; all-off: sys 0.521632, (1,1) effect 0.327283 cause 0.715398.

`--quick` expect (CI "asymmetric-both-families-cut", timeout 300):

```
p10=0.12 p01=0.12 q10=0.17 q01=0.17 m=4 k=4 on sys=0.784493 law=0.784493 e1s1eff=0.645978 pred=0.645978 e1s1cau=0.506999 pred=0.506999 e2s1eff=0.951344 pred=0.951344 e1s2eff=0.934003 pred=0.934003
p10=0.07 p01=0.25 q10=0.08 q01=0.29 m=4 k=4 on sys=0.328377 law=0.328377 e1s1eff=0.840278 pred=0.840278 e1s1cau=0.248176 pred=0.248176 e2s1eff=1.243156 pred=1.243156 e1s2eff=1.166956 pred=1.166956
p10=0.07 p01=0.25 q10=0.08 q01=0.29 m=4 k=1 off sys=0.521632 law=0.521632 e1s1eff=0.327283 pred=0.327283 e1s1cau=0.715398 pred=0.715398 e2s1eff=0.488514 pred=0.488514 e1s2eff=0.474529 pred=0.474529
```
