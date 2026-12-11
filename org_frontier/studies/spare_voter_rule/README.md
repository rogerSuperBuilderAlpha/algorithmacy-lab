# Spare voters

Backlog items 1–3 of `threshold_hub_laws/BACKLOG.md`: test its three after-the-fact observations on rules it did not run.

```
python org_frontier/studies/spare_voter_rule/run.py --quick   # CI subset
python org_frontier/studies/spare_voter_rule/run.py --write   # full run
```

**Result: five of six hypotheses supported, one refuted.** Whole φ is zero in all 24 spare cells (k < m, up to seven nodes); the cause state is the hub plus exactly k people (32/32); cause φ is positive exactly when k ≥ 2 (32/32); the controls replicate the conjunctive laws (24/24); the cause-formula ratio does not depend on q (8/8). The cut prediction failed for the dyad rule (2,1) (20/24).

Files: [hypotheses.md](hypotheses.md), [spec.py](spec.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
