# Does the fitted two-noise repair predict new cells?

Backlog item 1 of `two_noises_parity_hub/BACKLOG.md`: the candidate fitted there (effect φ = min(g(p)·a, (1 − p)·F), crossing 1 − (2(1 − p))^(1/m)/2) tested on cells it had not seen.

```
python org_frontier/studies/two_noises_repair/run.py --quick   # CI subset, ~4 s
python org_frontier/studies/two_noises_repair/run.py --write   # full run, ~5 min
```

**Result: six of six hypotheses supported.** The candidate matched effect, cause and system φ in 51 of 51 new cells, picked the predicted cut on both sides of 12 crossing cells, and each cut's value matched its own term in 24 of 24 values.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
