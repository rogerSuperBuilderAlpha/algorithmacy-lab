# Prospective test of the abstention state rule

Pre-registered test, on nine rules not used to find it, of the post-hoc rule from `abstention_factor`: ratio 1 when
the a = 0 maximum has all parties "yes", 1/(1 + a^n) when it has all parties "no". η = 0.2, exact IIT 4.0 Φ
(PyPhi pin `b78d0e342`).

```
python org_frontier/studies/abstention_prospective/run.py --quick            # CI, ~10 s
python org_frontier/studies/abstention_prospective/run.py --phase A --write  # a = 0 classes, ~1 min
python org_frontier/studies/abstention_prospective/run.py --phase B --write  # a > 0 scores, ~1 min
python org_frontier/studies/abstention_prospective/posthoc.py --write
```

**Result:** H0, H1, H2 refuted; H3, H4 supported. 4 of 16 predicted ratios hit; all 8 "all-yes" points missed (AND3
and 4of4 follow (1 − a)^n instead). **Post-hoc:** the all-yes rules follow R (1 − a)^n with R = 1 at 8 of 8 points.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/phase_a.json](results/phase_a.json),
[results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
