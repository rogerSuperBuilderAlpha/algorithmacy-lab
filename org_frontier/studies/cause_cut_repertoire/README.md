# Cause cut repertoire

Derives the cause value at single-node cuts of a threshold hub by hand from the cause repertoire, and tests the derivation in PyPhi.

```
python org_frontier/studies/cause_cut_repertoire/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/cause_cut_repertoire/run.py --write --jobs 4   # full run (48 cells)
```

**Result: four of five parts supported, one refuted.** The derived cause value at an on-person's cut, g(p)·a/D, held in 132/132 cuts, off-person cuts are exactly 0 (60/60), Cut P matched π*·log2((1 − p)/h) (48/48), and the cause state is the hub plus the first k people (48/48). The hub's cut was wrong in all 48 cells; the post-hoc form π*·log2(a·2^m) fits it in 48/48 (fitted, not tested).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
