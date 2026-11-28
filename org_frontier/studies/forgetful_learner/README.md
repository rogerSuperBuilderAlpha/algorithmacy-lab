# A learner that can forget

`learning_coordinator` with a learner that resets: L' = 1 with probability (1 − f) when (L = 1 or S and all three parties
were 1), else 0. Quota pairs (3,1) and (2,1), r ∈ {0, 0.1}, f ∈ {0.1, 0.5}. Exact IIT 4.0 φ for every subset in every
reachable state (8 cases plus 4 controls at f = 0).

```
python org_frontier/studies/forgetful_learner/run.py --quick   # CI: full-group φ in ONE state of two cases, ~10 s
python org_frontier/studies/forgetful_learner/run.py --write   # full run, ~3 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in the all-zero state for (2,1) at
r = 0.1 with f = 0.1 and f = 0.5 only.

**Result: FORGETTING_DOES_NOT_HELP.** Four of five predictions refuted. Whole Φ is still 0 at r = 0 for every f; at
r = 0.1 forgetting only lowers it (0.000826 → 0.000814 → 0.000771 for (3,1); 0.022626 → 0.019801 → 0.009894 for (2,1)).
The learner is never in the strongest unit (0 of 8).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
