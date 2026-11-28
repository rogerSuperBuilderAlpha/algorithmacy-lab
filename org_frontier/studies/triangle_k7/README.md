# Triangle with seven platforms (k = 7, eight nodes)

The fully connected platform triangle scored whole Φ = k(k + 1) at k = 2..6 (6, 12, 20, 30, 42), and the mismatched pair
AND/OR halved with every added platform. This study tests both at k = 7, the first eight-node system in this line. It
computes only the full-group φ in the one state that is positive at k = 3..6 (exact IIT 4.0, PyPhi `b78d0e342`), so it
says nothing about subsets or other states.

```
python org_frontier/studies/triangle_k7/run.py --quick   # CI subset: the k = 3 control only (2 s)
python org_frontier/studies/triangle_k7/run.py --write   # full run (about 20 CPU minutes per system, three in parallel)
```

**Result: all four predictions SUPPORTED.** AND/AND (all-ones) and OR/OR (all-zeros) have full-group φ exactly **56.0**
(7 × 8). AND/OR (all-ones) has **0.011315**, which is 0.49803 of the k = 6 value.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
