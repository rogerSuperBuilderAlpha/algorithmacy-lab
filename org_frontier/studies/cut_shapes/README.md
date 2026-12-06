# What the minimum cut looks like in the ring and the complete wiring

The ring's whole Φ is 5.0, 5.0, 6.0, 6.0 at k = 3..6 and the complete wiring's is k(k + 1). This study records the
minimum-information partition of the full group in the all-ones state for both wirings, k = 3..6 (eight exact
computations, AND/AND).

```
python org_frontier/studies/cut_shapes/run.py --quick   # CI subset: controls and the ring k = 5 cut
python org_frontier/studies/cut_shapes/run.py --write   # full run (a few minutes)
```

**Result: four of five predictions SUPPORTED, one REFUTED.** In the ring the cut has the same shape at every k: platforms
P1 and P2 each alone and everything else together, so the value changes (5, 5, 6, 6) without the shape changing. In the
complete wiring the cut is not a two-way split (H4 refuted): it is the finest possible, every node alone, k + 1 parts.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
