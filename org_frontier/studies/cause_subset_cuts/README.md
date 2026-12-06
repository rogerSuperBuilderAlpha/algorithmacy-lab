# Cause subset cuts

Predicts the cause value at the cut of any group of people from the cause repertoire, and tests it on every group in PyPhi.

```
python org_frontier/studies/cause_subset_cuts/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/cause_subset_cuts/run.py --write --jobs 4   # full run (28 cells, 612 groups)
```

**Result: all six hypotheses held.** The derived closed form matched all 524 groups with an on person (largest difference 4.4e-16), off-only groups were exactly 0 (88/88), the hub-cut fit from the previous study held on a new grid (28/28), values rose with on people and fell with off people (1348/1348 pairs), and the largest group was the set of on people (28/28).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
