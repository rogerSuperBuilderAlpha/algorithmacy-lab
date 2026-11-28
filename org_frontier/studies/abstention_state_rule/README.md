# Second prospective test of the abstention state rule

Pre-registered test, on 14 rules not used to find it, of the post-hoc claims from `abstention_prospective`: the state
with S = "no" and every party "yes" has the same φ at every abstention rate, it is a floor for whole Φ, and rules
whose best state ties with it stay at ratio 1. η = 0.2, exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).

```
python org_frontier/studies/abstention_state_rule/run.py --quick   # CI, ~10 s
python org_frontier/studies/abstention_state_rule/run.py --write   # full run
python org_frontier/studies/abstention_state_rule/posthoc.py --write
```

**Result:** H1–H7 all supported (60/60, 60/60, 25/25, 4/4, 1/1, 6/6, 2 of 60 above 1). **Disclosed:** 8 of the 14
rules reproduce an earlier rule's numbers exactly, so only 6 are numerically new.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
