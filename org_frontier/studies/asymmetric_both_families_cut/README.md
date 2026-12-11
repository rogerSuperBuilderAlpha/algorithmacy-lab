# How much a cut of both kinds of links costs when the two kinds of noise are uneven

Pre-registered in GitHub commit `d6129f8701323b3dce0b14c58f20c28e65f37a9b` (hypotheses, laws, predictions; before the grid ran). Pinned PyPhi b78d0e342. Extends `asymmetric_cut_value`, `asymmetric_cut_cause`, and `asymmetric_hub_cut` to a mixed cut of both link families, under even or uneven rates.

```
python org_frontier/studies/asymmetric_both_families_cut/run.py --quick           # CI: three named networks, about 6 seconds
python org_frontier/studies/asymmetric_both_families_cut/run.py --write --jobs 4  # full grid (64 networks), about 2–4 minutes
python org_frontier/studies/asymmetric_both_families_cut/gen_predictions.py       # regenerate predictions.json from laws.py (no PyPhi)
```

**Result: all two controls and all five hypotheses held in every cell. No bar was missed.**
- The mixed-cut effect is the hub-to-people effect plus the people-outgoing effect. The cause is that sum divided by D. When the rates are even this is `cause_effect_link_cuts.value` for Eh = the first e people and S = the first s people. The all-off k = 1 twin is the same formula with the four rates flipped. People-to-people cells do not change the value (exact 0.0).
- C1 24/24 effect and 24/24 cause (largest difference 2.2e-16). C2 64/64 (largest difference 2.2e-15).
- H1 32/32 (largest difference 4.4e-15). H2 32/32 (largest difference 4.4e-16).
- H3 32/32 effect and 32/32 cause for (2, 1) and for (1, 2) (largest differences 6.7e-15 and 6.7e-16). The hypotheses had worded these pairs as m >= 3; the runner also tested m = 2, and those cases held.
- H4 all-off is the rate flip: 32/32 for (1, 1) and 32/32 for each of the other pairs, both sides (largest differences 8.9e-16 and 2.0e-15).
- H5 exact 0.0 in 192 + 192 full versus hub-only comparisons.
- Smallest one-and-one effect 0.232371 (m = 5, 0.07 / 0.25 / 0.08 / 0.29, all-off). Largest 1.057866 (m = 2, 0.12 / 0.12 / 0.08 / 0.29, all-on). Smallest one-and-one cause 0.093538 (m = 5, 0.28 / 0.28 / 0.19 / 0.19, all-on). Largest 1.324769 (m = 2, 0.07 / 0.25 / 0.08 / 0.29, all-off).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [results/results.json](results/results.json), [FINDINGS.md](FINDINGS.md), [BACKLOG.md](BACKLOG.md).

<!-- nudge CI after snapshot pin b19ae65c -->

<!-- nudge CI after snapshot pin b185bc8f -->
