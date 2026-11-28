# Abstention and the party-noise factor

Pre-registered test of whether a one-sided version of the factor from `factor_crossover` and `factor_branches`
(parties show "no" instead of copying S with probability a) follows 1/(1 + a^n) and the second curve R (1 − a)^n.
Six rules, n ≤ 4, η = 0.2, exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).

```
python org_frontier/studies/abstention_factor/run.py --quick       # CI subset, ~10 s
python org_frontier/studies/abstention_factor/run.py --write       # full run, ~2 min on 8 cores
python org_frontier/studies/abstention_factor/posthoc.py --write   # post-hoc counts
```

**Result:** H1 and H2 refuted (2 of 30 ratios predicted); H3 (a = 1 gives 0) and H4 (abstention is no worse than flips)
supported. **Post-hoc:** the ratio is exactly 1 in 24 of 30 points because the best state is all parties "yes",
which abstainers cannot fake; 1/(1 + a^4) appears for (1,1,1,2) q2, whose best state is all "no".

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
