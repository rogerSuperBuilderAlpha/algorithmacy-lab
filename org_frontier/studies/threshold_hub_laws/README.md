# Threshold hubs (majority, "any yes") with two kinds of noise

Backlog item 4 of `conjunctive_cause_law/BACKLOG.md`: does the two-cut formula carry over to other hub rules?

```
python org_frontier/studies/threshold_hub_laws/run.py --quick   # CI subset
python org_frontier/studies/threshold_hub_laws/run.py --write   # full run
```

**Result: five of six hypotheses refuted.** Whole φ is zero in all 94 cells (the predicted values were positive). Each named cut has exactly its predicted value (44 of 44), but another cut, of a single person's links, costs nothing at the all-ones state when k < m. Post-hoc observations are labelled in FINDINGS.

Files: [hypotheses.md](hypotheses.md), [predictions.json](predictions.json), [laws.py](laws.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
