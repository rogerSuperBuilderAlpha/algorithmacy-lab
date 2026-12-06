# Switch drivers: a census with the switch driven by R2 or C1

Fifth pre-registered explanation of the R1 gain from `gate_census_r1`: the gain appears whenever the switch is
no longer a twin of R1, so driving it from R2 or from C1 should give the same gain. 48 forms (the same gate
census as `gate_census`), exact IIT 4.0 whole Φ for each.

```
python org_frontier/studies/switch_drivers/run.py --quick   # CI subset: two forms, four drivers
python org_frontier/studies/switch_drivers/run.py --write   # full census, a few minutes
```

**Result: the candidate is REFUTED (H2–H5 all fail; 0 of 12 XOR forms reach 2.0 under R2 or C1).** The
12 XOR forms that were 0.5 under the platform driver are 2.0 under R1, 1.0 (10 forms) or 0 (2 forms) under R2,
and 0.5 (10 forms) or 0 (2 forms) under C1. The four single-odd AND/OR forms drop to 0 under both new drivers.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
