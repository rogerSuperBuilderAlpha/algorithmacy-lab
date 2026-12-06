# A fourth own-rule listener on the matching-rule triangle

`listeners_matching_own_rule` found whole Φ = m (AND-rule listeners) or m·log2(4/3) (OR-rule listeners) for m = 1, 2, 3, after the run. This study
adds a fourth listener, as the first out-of-sample test of that step. Exact IIT 4.0, the all-ones state only.

```
python org_frontier/studies/listeners_matching_four/run.py --quick   # CI subset: m = 2 AND-rule control (about 15 s)
python org_frontier/studies/listeners_matching_four/run.py --write   # full run (about 13 minutes, four processes)
```

**Result: H1 and H2 SUPPORTED, H3 REFUTED.**
- A second listener on P1 keeps the step exactly: whole Φ (all-ones state) 4.000000 with AND-rule listeners, 1.660150 = 4·log2(4/3) with OR-rule listeners.
- A listener of the shared party A, which nobody reads, gives whole Φ 0.000000 for both rules, not the predicted 4.0 and 2.245112.
- Not tested: the maximum over states at eight nodes (only the all-ones state, the maximizer for m = 1..3), other rules, other placements.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
