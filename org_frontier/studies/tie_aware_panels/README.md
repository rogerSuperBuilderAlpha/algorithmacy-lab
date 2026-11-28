# Tie-aware recount of the lab's random four- and five-node panels

The two random panels with published triadic counts (n = 4, N = 1000, seed 40: 297 triadic; n = 5, N = 500,
seed 50: 85 triadic) re-scored with the new tie-aware classifier option (`org_frontier/tie_aware/`): does each form bind under some /
every tie choice PyPhi could have made? Control: the 30 symmetric four-party hub rules reproduce
`four_party_ties` exactly.

```
python org_frontier/studies/tie_aware_panels/run.py --quick   # CI subset (40 forms + AND4 hub), ~10 s
python org_frontier/studies/tie_aware_panels/run.py --write   # full run, ~25 min on 4 cores
```

**Result: TIES_MOVE_THE_RANDOM_PANELS_BY_FEW_FORMS.** All six hypotheses supported. n = 4: 297 default,
300 under some tie choice, 291 under every (9 tie-dependent forms, 3.0% of the 300). n = 5: 85, 87, 84
(3 tie-dependent, 3.4%). Every default Φ reproduces the published value. Ties exist almost everywhere
(995 of 1,000 and 500 of 500 forms have a tied state) but almost never change a verdict.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
