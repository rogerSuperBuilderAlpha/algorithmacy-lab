# Fresh holdout for the abstention formula: new rules, new η

Pre-registered test (hypotheses `453b9e1`) of the post-hoc formula from `abstention_floor_rule`: the all-yes state's φ follows
φ_top(0) · min(1, R (1 − a)^n), and whole Φ = max(that, floor φ). Eight new five-party rules at η = 0.1 (set X) and nine earlier
rules at η = 0.1 and 0.3 (set Y). Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).

```
python org_frontier/studies/floor_formula_holdout/run.py --quick                  # CI, ~10 s
python org_frontier/studies/floor_formula_holdout/run.py --phase sweep --write    # all cases, ~25 min on a busy box
python org_frontier/studies/floor_formula_holdout/run.py --phase score --write
python org_frontier/studies/floor_formula_holdout/posthoc.py --write
```

**Result:** H2 and H3 supported; H1, H4, H5, H6 refuted. The all-yes formula held at 56 of 56 points where the all-yes state is
a strongest state at a = 0, and failed at 13 of 13 points where it is not and the formula says the top state should fall (it
stayed exactly flat). Post-hoc: for the seven rules whose strongest state is all-off, whole Φ(a) = Φ(0) / (1 + a^n) at 35 of 35 points.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/sweep.json](results/sweep.json),
[results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
