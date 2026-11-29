# Hubs that need only k of their m people (k < m): a twin symmetry and a zero rule

Pre-registered in commit `2b04ed5058cc822ff2fa85eb0d138b840454df30` (hypotheses, laws, predictions; before the grid ran). Pinned PyPhi b78d0e342. Builds on `system_phi_closed_form`, `triad_in_context` (PR #1170) and `threshold_hub_laws`.

```
python org_frontier/studies/threshold_below_m/run.py --quick           # CI: 2 cells, m = 4 only, about 8 seconds
python org_frontier/studies/threshold_below_m/run.py --write --jobs 7   # full grid (20 cells), about 3 minutes
python org_frontier/studies/threshold_below_m/gen_predictions.py        # regenerate predictions.json from laws.py (no PyPhi)
```

**Result: all three controls and hypotheses H1 to H5 held in all 20 fresh cells (every phi within 8.0e-15 of the prediction; every predicted zero within 3.2e-17).**
- In the all-on or all-off state, a threshold hub is a positive-phi system only for two of its rules: "needs all m people" with everyone on, and "needs any one person" with everyone off. These are 0/1 mirror images of each other, and the mirror (k = 1, off) has exactly the closed-form phi of the (k = m, on) hub, as a whole (m = 2..5) and in every part (m = 3, 4: the in-context laws, 740 of 740 subsystems).
- Every other (k, state) pair, 20 of 28 for m = 2..5, has phi 0 for the whole network (400 of 400 values) and for every one of its subsystems (4000 of 4000 values for m = 3 and 4), including the 12 pairs with 1 < k < m.
- So a majority-style hub has no complex at all in a uniform state: no group of it, large or small, scores above 0.

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [results/results.json](results/results.json), [FINDINGS.md](FINDINGS.md), [BACKLOG.md](BACKLOG.md).
