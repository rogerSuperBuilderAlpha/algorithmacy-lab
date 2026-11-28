# Where "or" readers switch on, on a 0.01 grid

`noisy_readers_fine` backlog items 1 and 2. Same model as `noisy_readers` (latch learner L sets S's quota; three parties read L, each
seeing it flipped with probability e), r = 0.1, "or" readers, quota pairs (3,1) and (2,1), e = 0.75 to 0.90 in steps of 0.01 (32 cases).
Exact IIT 4.0 φ (PyPhi pin `b78d0e342`) for every subset in every reachable state.

```
python org_frontier/studies/or_switch_on_grid/run.py --quick   # CI: full-group φ in ONE state of two cases, ~6 s
python org_frontier/studies/or_switch_on_grid/run.py --write   # full run, ~6 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in state 01110 only, for "or" (2,1) e = 0.85
(0.017006) and "or" (3,1) e = 0.80 (0.000561); in both cases that state gives the whole Φ. It does not check the new grid points.

**Result: six of six predictions held.** "Or" switches on at e = 0.78 for (3,1) and e = 0.82 for (2,1). The (2,1) peak is at 0.84
(0.023728), not 0.85 (0.017006).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
