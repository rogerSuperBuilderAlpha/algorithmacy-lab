# Triangle k = 6: do k(k + 1) and the halving of the mismatched value continue?

`triangle_k5` confirmed k(k + 1) = 30.0 at five platforms. This study predicted six platforms ahead of time
(n = 7 nodes, exact IIT 4.0, three systems), including the halving of the mismatched-rule value.

```
python org_frontier/studies/triangle_k6/run.py --quick   # CI subset: AND/OR k = 6, all-ones state, the six platforms (30.0)
python org_frontier/studies/triangle_k6/run.py --write   # full run (about 10 minutes)
```

**Result: all six predictions SUPPORTED.** Complete wiring with matching rules scores exactly **42.0** (6 × 7).
The mismatched pair scores **0.022720**, a ratio of 0.4960 to the k = 5 value, inside the sharp range I wrote down.
Its top φ is 30.0 (k(k − 1)) on the six platforms.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
