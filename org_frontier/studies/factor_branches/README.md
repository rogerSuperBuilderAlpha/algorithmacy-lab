# Prospective test of the two-curve rule

Follow-up to `factor_crossover`. Its post-hoc rule, ratio = min(1 / (1 + (ε/(1 − ε))^n), R (1 − ε)^n) with R the
counting-law number, was written down with every predicted number before computing nine rules it was not fitted
to (59 cases, exact IIT 4.0 Φ, PyPhi pin `b78d0e342`).

```
python org_frontier/studies/factor_branches/run.py --quick       # CI subset, ~10 s
python org_frontier/studies/factor_branches/run.py --write       # full run, ~7 min on 8 cores
python org_frontier/studies/factor_branches/posthoc.py --write   # post-hoc table
```

**Result:** H1, H2, H4, H5 supported (all 32 non-extreme ratios predicted, errors ≤ 4.1e-15); H3 refuted: the
extreme rules (1-of-4, OR3, AND3) match only at ε = 0.1 and 0.2 and fall below the rule from ε = 0.3.
**Post-hoc:** for those three rules the ratio / (1 − ε)^n is the same number, for n = 3 and n = 4.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
