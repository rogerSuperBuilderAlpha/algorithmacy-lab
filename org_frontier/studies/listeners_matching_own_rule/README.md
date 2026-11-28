# Do own-rule listeners change the matching-rule triangle's whole-system score?

Copy listeners drop the k = 3 AND/AND triangle's whole Φ from 12.0 to 2.0, 2.0 and 3.0 for one, two and three listeners.
This study gives each listener a rule of its own, Ei' = AND(Pi, A) or OR(Pi, A), and analyses all six systems over all reachable
states. Exact IIT 4.0.

```
python org_frontier/studies/listeners_matching_own_rule/run.py --quick   # CI subset: copy-listener control + m = 1 AND (about 10 s)
python org_frontier/studies/listeners_matching_own_rule/run.py --write   # full run (about 9 minutes with 6 processes)
python org_frontier/studies/listeners_matching_own_rule/post_hoc.py      # post hoc check on results.json
```

**Result: H5 SUPPORTED; H1, H2, H3, H4 REFUTED.**
- Whole Φ depends on the listener's rule here, unlike the mismatched triangle where it never moved: AND-rule listeners 1.0, 2.0, 3.0;
  OR-rule listeners 0.415037, 0.830075, 1.245112 for m = 1, 2, 3.
- The top subsystem is always P1 P2 P3 A at φ 12.0, so the triangle itself is unchanged; only the whole system's score falls.
- Post hoc: whole Φ = m for AND-rule listeners and m × log2(4/3) for OR-rule listeners, in all six systems.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [post_hoc.py](post_hoc.py),
[BACKLOG.md](BACKLOG.md).
