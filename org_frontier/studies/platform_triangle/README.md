# Platform triangle: three or four platforms that all read each other

Follows `mutual_core`, whose BACKLOG item 4 asked whether the three-node mutual core extends to a triangle of
platforms. k platforms plus one shared party A (k = 3 and 4), two wirings: `triangle` (every platform reads A and
all the other platforms) and `ring` (every platform reads A and the next platform), six rule pairs each, exact
IIT 4.0 φ for every subset in every reachable state.

```
python org_frontier/studies/platform_triangle/run.py --quick   # CI subset, ~10 s
python org_frontier/studies/platform_triangle/run.py --write   # full run, ~2 min
```

**Result: all six pre-registered predictions SUPPORTED.** With matching AND/AND or OR/OR rules the complete
wiring has whole Φ 12.0 at k = 3 and 20.0 at k = 4 (6.0 at k = 2 in `mutual_core`), and the whole group is the
strongest unit; the ring scores 5.0 at both k = 3 and k = 4. Post hoc: 6, 12, 20 is k(k + 1) for k = 2, 3, 4.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
