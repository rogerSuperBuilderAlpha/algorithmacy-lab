# How does whole Φ of a majority vote depend on reading noise?

Pre-registered (hypotheses `f4868af`). MAJ3 (quota 2 of 3), (1,1,2) quota 2 and MAJ5 (quota 3 of 5): whole Φ on a grid of reading noise η, party flip rate ε = 0.31 (MAJ3 also 0.44).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).

```
python org_frontier/studies/majority_eta_curve/run.py --quick    # CI, ~5 s
python org_frontier/studies/majority_eta_curve/run.py --write    # ~1 min on 8 cores
python org_frontier/studies/majority_eta_curve/posthoc.py --write
```

**Result:** whole Φ is 0 at η = 0 and rises with η, peaking near η = 0.20 (MAJ3, ε = 0.31, 0.033579). H1, H3, H6 supported; H2, H4, H5 refuted.
Post-hoc: at ε = 0.44 the MAJ3 curve jumps between η = 0.15 and 0.20 (0.022776 → 0.073984); the ε = 0.44/0.31 ratio is 0.7344395061629 at every η ≤ 0.15.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
