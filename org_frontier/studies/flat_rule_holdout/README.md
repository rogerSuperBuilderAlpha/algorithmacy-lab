# Which rules stay flat under one-sided noise? A prospective test on 12 new five-party rules

Pre-registered (hypotheses `332272b`, committed with the a = 0 tie sets, before any a > 0 run). Classification fitted on the 11 four-party rules of `mirror_one_sided_noise`, tested at a = 0.3, η = 0.2, abstention and forced-yes, on 12 randomly drawn five-party rules.
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).

```
python org_frontier/studies/flat_rule_holdout/run.py --quick      # CI, ~1 min
python org_frontier/studies/flat_rule_holdout/run.py --phase1     # a = 0 tie sets (about 2 min)
python org_frontier/studies/flat_rule_holdout/run.py --write      # a = 0.3, both noises (about 15 min on 8 cores)
```

**Result:** 22 of 24 flags right; 10 of 12 rules classified exactly right, the same 10 are flat under both noises. H3, H4, H6 supported; H1, H2, H5 refuted (11 of 12 each; the two misses, R3 and R11, are each flat under exactly one noise type where "neither" was predicted).
In both misses whole Φ moves by only about 0.25% under the noise that does move it.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/phase1.json](results/phase1.json), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
