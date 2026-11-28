# Only some parties read the learner

`learner_readers` backlog item 2. Latch learner L sets S's quota; parties P1..Pk read L ("or": P' = S OR L), the other 3 − k copy S.
k ∈ {1, 2}, quota pairs (3,1) and (2,1), r ∈ {0, 0.1}: 8 cases, plus 8 controls (k = 0 and k = 3).
Exact IIT 4.0 φ (PyPhi pin `b78d0e342`) for every subset in every reachable state.

```
python org_frontier/studies/partial_readers/run.py --quick   # CI: full-group φ in ONE state of two cases, ~10 s
python org_frontier/studies/partial_readers/run.py --write   # full run, ~2 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in one state each for (2,1) r = 0.1 k = 1
(state 01110) and (3,1) r = 0.1 k = 2 (state 10000).

**Result: three of five predictions held; H4 and H5 refuted.** One reader is as good as three: whole Φ for k = 1 and k = 2
equals the k = 3 value in all 8 cases (0, 0.005782, 0.022785). The learner is alone as the strongest unit in 6 of 8 cases.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
