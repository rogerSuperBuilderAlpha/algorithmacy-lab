# (3,2) equals (3,1) because the cut PyPhi picks never cuts the learner-to-mediator link; where it does, the quotas differ

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, for the state with the largest full-group φ in each of 16 cells ((3,1)/(3,2) and (1,2)/(1,3) × "and"/"or" × e = 0.0, 0.1, 0.5, 0.9), every one of the 1,061 partitions evaluated for both quotas. Hypotheses committed first (`c28d84ffc8151d2afc5f3efb25628c4e641063c9`).
Control passed: PyPhi `sia` reproduces the stored `other_quota_pairs` full-group φ in all 12 analysed cells to 1e-9. Four "and" cells and (3,x) "and" at e = 0 have no positive state and are skipped (4 of 16 cells; the other 12 are analysed).
Disclosure: before committing I ran the `--quick` code once on "or" e = 0.1 (state 10000); that cell was not blind for H1.

**Scores: H1–H5 all supported.**

- **H1 SUPPORTED.** In all 7 positive (3,1)/(3,2) cells the cut PyPhi picks does not cut L → S, for both quotas, and it is the same cut.
- **H2 SUPPORTED.** In those 7 cells all 323 partitions that do not cut L → S have the same φ in both quotas (to 1e-12).
- **H3 SUPPORTED.** In all 7 cells at least one of the 738 partitions that cut L → S has a different φ, so the quotas are not irrelevant; the picked cut simply never uses them.
- **H4 SUPPORTED.** For (1,2) versus (1,3): in the 3 positive cells with equal whole Φ ("and" 0.9: 0.008816; "or" e = 0.0: 0.067877; e = 0.1: 0.049482) neither picked cut cuts L → S. In "or" e = 0.5 (0.009333 vs 0.007694) and e = 0.9 (0.005780 vs 0.006604) the (1,2) cut cuts L → S and the (1,3) cut does not.
- **H5 SUPPORTED.** In all 12 analysed cells the 323 partitions that do not cut L → S have equal φ across the two quotas.

## Why (the reading)

At a state with L = 0 the mediator uses the first quota, which is the same in both pairs. The second quota only matters when a cut turns L into a coin, i.e. cuts L → S. For (3,1) and (3,2) PyPhi's chosen cut never does, so the values are equal. (1,2) and (1,3) agree when that also holds and differ when the (1,2) cut does cut L → S.

## Post-hoc (after seeing results.json; not scored)

- In every analysed cell the same counts appear: 1,061 partitions, 323 not cutting L → S, 738 cutting it.
- At "or" e = 0.5 and 0.9 the (1,3) cut avoids L → S while the (1,2) cut uses it, and the (1,3) φ is lower at 0.5 and higher at 0.9. I did not test why.

## Limits

r = 0.1 only, one state per cell (the one with the largest φ for the first quota of each pair), four e values. The cause is shown for these cells; I did not test other quota pairs ((2,1) versus (2,2), (2,3), …).

## Reproduce

`python org_frontier/studies/quota_equality_cause/run.py --quick`, then `run.py --write` (about 12 minutes on a busy box).
