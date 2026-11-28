# Only some parties read the learner, "and" version

`partial_readers` backlog item 2. Latch learner L sets S's quota; parties P1..Pk update as P' = S AND L, the other 3 − k copy S.
k ∈ {1, 2}, quota pairs (3,1) and (2,1), r ∈ {0, 0.1}: 8 cases, plus 8 controls (k = 0 and k = 3).
Exact IIT 4.0 φ (PyPhi pin `b78d0e342`) for every subset in every reachable state.

```
python org_frontier/studies/and_readers/run.py --quick   # CI: full-group φ in ONE state of two cases, ~10 s
python org_frontier/studies/and_readers/run.py --write   # full run, ~2 min
```

The CI quick check is narrower than the full run and checks single-state values, not whole Φ (which is 0 here): it recomputes
the full-group φ for (2,1) r = 0.1 k = 1 in state 10000 (−0.004836) and k = 2 in state 00001 (−0.162124). These are negative
numbers that PyPhi reports for those states; whole Φ takes the maximum over states.

**Result: four of five predictions held; H2 refuted.** Whole Φ is exactly 0 in all 8 cases, including (2,1) r = 0.1 where
the plain model gives 0.022626. The strongest unit is {S, P1, P2, P3} in all 8 cases and the learner is never alone at the top.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
