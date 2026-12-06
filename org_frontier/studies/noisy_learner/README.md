# Noise on the learner's own update

`noisy_readers` backlog item 1. The `noisy_readers` model with exact readers (e = 0): latch learner L sets S's quota; all three
parties read L ("and" readers P' = S AND L, "or" readers P' = S OR L). New: the learner's new value is flipped with probability
g ∈ {0.05, 0.1, 0.2}. Quota pairs (3,1), (2,1), r ∈ {0, 0.1}: 24 cases plus 8 controls at g = 0. Exact IIT 4.0 φ (PyPhi pin
`b78d0e342`) for every subset in every reachable state.

```
python org_frontier/studies/noisy_learner/run.py --quick   # CI: full-group φ in ONE state of two cases, ~6 s
python org_frontier/studies/noisy_learner/run.py --write   # full run, ~1 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in state 00000 only, for "or" (2,1) r = 0.1 at
g = 0.1 (0.020038) and g = 0.2 (0.016831); in both cases that state gives the whole Φ.

**Result: four of six predictions held; H2 and H6 refuted.** Whole Φ for the "and" readers is exactly 0 in all 12 cases, at r = 0
and at r = 0.1, so update noise does not lift them off zero. "Or" readers at r = 0.1 fall steadily with g (for (2,1): 0.021398,
0.020038, 0.016831). The learner alone is the strongest unit in 23 of 24 cases.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
