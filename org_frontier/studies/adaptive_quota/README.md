# Adaptive coordinator: the quota depends on S's last decision

All nine (q0, q1) ∈ {1,2,3}² quotas for a mediator over three parties, at r ∈ {0, 0.1}. Exact IIT 4.0 φ
for every subset in every reachable state.

```
python org_frontier/studies/adaptive_quota/run.py --quick   # CI subset, ~5 s
python org_frontier/studies/adaptive_quota/run.py --write   # full run, ~30 s
```

**Result: SIX_OF_NINE_BIND.** Whole Φ is 3.0 for six rules and 0 for (2,2), (2,1), (3,2); at r = 0.1 the
sticky majorities (2,1) and (3,2) reach 0.107922, 4.0 times MAJ3.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
