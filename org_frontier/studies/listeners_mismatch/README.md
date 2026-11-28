# Private listeners on the mismatched-rule triangle

For matching rules, private listeners cut the three-platform triangle's whole Φ from 12.0 to 2.0 (and 3.0 at three
listeners). This study attaches one, two and three listeners to the mismatched pairs AND/OR and OR/AND (n = 5, 6, 7,
exact IIT 4.0, six systems plus the bare control).

```
python org_frontier/studies/listeners_mismatch/run.py --quick   # CI subset: m = 0 control and m = 1 AND/OR
python org_frontier/studies/listeners_mismatch/run.py --write   # full run (a few minutes)
```

**Result: four of five predictions SUPPORTED, one REFUTED.** Whole Φ is **exactly 0.192645 in all six systems**, the
same as the bare triangle, so listeners change nothing here. The three platforms still score 6.0. I predicted a rise
at m = 3 (H4) and there is none.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
