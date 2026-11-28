# Do normalized-φ ties happen outside AND/AND?

`cut_catalogue` found that every partition of the complete AND/AND all-ones triangle ties at normalized φ 1.0. This study scores
every partition (150, 1061, 7896 at k = 3, 4, 5) for three more systems, all in the state where the full group's φ is positive:
complete OR/OR (all-zeros), complete AND/OR (all-ones) and the ring AND/AND (all-ones). Exact IIT 4.0.

```
python org_frontier/studies/cut_ties/run.py --quick   # CI subset: the k = 3 AND/AND control (1 s)
python org_frontier/studies/cut_ties/run.py --write   # full run (about 2 minutes)
```

**Result: all five predictions SUPPORTED.**
- Complete OR/OR: every partition ties (150 of 150, 1061 of 1061, 7896 of 7896); the reported φ is the largest raw φ, 12, 20, 30.
- Complete AND/OR: one partition is the unique minimum at every k (A alone against all the platforms); reported φ equals the lowest raw φ.
- Ring AND/AND: 6, 8 and 5 partitions tie at the minimum normalized φ; the reported φ (5, 5, 6) is the largest raw φ among them, while
  the lowest raw φ is 2.0 at every k.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
