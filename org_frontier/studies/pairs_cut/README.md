# Is k(k + 1) just the number of ordered node pairs?

In the complete AND/AND and OR/OR triangle, every partition has raw φ equal to the number of connections it cuts. So the reported φ,
the largest raw φ, is the largest possible cut: every ordered pair of distinct nodes, n(n − 1) = k(k + 1). Exact IIT 4.0.

```
python org_frontier/studies/pairs_cut/run.py --quick   # CI subset: the k = 3 AND/AND control (about 1 s)
python org_frontier/studies/pairs_cut/run.py --write   # full run (about 5 minutes with 6 processes)
```

**Result: all five predictions SUPPORTED.**
- In both systems and for k = 2 to 6 (22, 150, 1061, 7896, 61888 partitions), every partition's raw φ equals its cut-matrix count.
- The largest count is k(k + 1) = 6, 12, 20, 30, 42, reached by exactly one partition, every node alone, which PyPhi reports.
- The smallest count, hence the smallest raw φ, is k.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
