# Spare cause law

Prospective test of the after-the-fact cause formula for k-of-m threshold hubs with spare voters (2 ≤ k < m).

```
python org_frontier/studies/spare_cause_law/run.py --quick   # CI subset
python org_frontier/studies/spare_cause_law/run.py --write   # full run (86 cells)
```

**Result: six of six hypotheses supported.** Cause φ = g(p)·a/D in 78 of 78 cells (rules up to seven people, new p and q), the cause cut and effect cut are person 1's outgoing links, the cause state is the hub plus k people (86/86), effect and system φ are zero (86/86), and "any yes" has zero cause φ (8/8).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
