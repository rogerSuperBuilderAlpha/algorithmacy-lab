# Four parties: one run per class predicts the default verdict under all 24 numberings, including for classes with symmetry

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9. Hypotheses (`hypotheses.md`, first pushed as commit `c3a1a4a7` on
`study/default-flag`, together with `org_frontier/tie_aware/numbering.py` and `run.py`; none edited afterwards) were fixed before the
run. Disclosure: I knew the flag matched 1,152 of 1,152 stored tables for the 128 no-symmetry classes; I had not looked at the
548 other classes.

## Results

| Prediction | Result |
|---|---|
| H1 flag verdict equals direct verdict for 288 held-out tables | **held**: 288 of 288 |
| H2 flag default Φ equals direct phi_default to 1e-6 in 288 of 288 | **held**: 288 of 288 |
| H3 per-class sensitive label equals direct label in 12 of 12 | **held**: 12 of 12 |
| H4 share of the 676 classes flagged sensitive in [10%, 30%] | **held**: 104 of 676 (15.4%) |
| H5 0 of the 114 every-tie classes are flagged sensitive | **held**: 0 of 114 |
| H6 Part A over 676 classes under 60 minutes on 5 cores | **held**: 854 s (14.2 minutes) |

The 12 held-out classes were drawn from the 548 binder classes that have a symmetry (seed 2816); all 24 renamings of each were
scored directly with `classify_rules_ties`.

## After the fact (post hoc)

- Number of the 24 renamings that bind by default, over the 676 classes: 0 in 168, 4 in 22, 6 in 10, 8 in 26, 10 in 14, 12 in 18,
  14 in 6, 16 in 6, 20 in 2, 24 in 404. Every count is even, as in the 128 no-symmetry classes.
- 104 sensitive classes = the 26 no-symmetry ones plus 78 with a symmetry.
- Limits: the flag assumes no effect-side ties (it raises an error if any state has them) and that the renamed network is the
  original with its nodes relabelled. It has only been tested in this four-party family.
