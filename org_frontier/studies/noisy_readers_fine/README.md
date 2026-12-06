# Finer flip chances between 0.7 and 0.9

`noisy_readers_beyond` backlog item 1. Same model as `noisy_readers` (latch learner L sets S's quota; three parties read L, each
seeing it flipped with probability e), r = 0.1, quota pairs (3,1) and (2,1), "and" and "or" readers, with
e ∈ {0.75, 0.80, 0.85}: 12 cases plus 4 controls at e = 0.9. Values at e = 0.7 and 0.9 come from `noisy_readers_beyond`.
Exact IIT 4.0 φ (PyPhi pin `b78d0e342`) for every subset in every reachable state.

```
python org_frontier/studies/noisy_readers_fine/run.py --quick   # CI: full-group φ in ONE state of two cases, ~6 s
python org_frontier/studies/noisy_readers_fine/run.py --write   # full run, ~1.5 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in state 01110 only, for "or" (2,1) e = 0.85
(0.017006) and "or" (3,1) e = 0.80 (0.000561); in both cases that state gives the whole Φ.

**Result: four of six predictions held; H3 and H6 refuted.** "Or" comes back from zero at different flip chances for the two
pairs (e = 0.80 for (3,1), 0.85 for (2,1)) and does not rise smoothly: (2,1) is 0.017006 at e = 0.85 and 0.010443 at 0.90.
"And" (2,1) is flat at 0.025461 throughout.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
