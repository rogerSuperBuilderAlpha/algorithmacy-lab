# The floor state and the abstention ratio: prospective test on 14 new rules

Pre-registered test (hypotheses `864935c4`, phase A classes committed as `fdfab1b8` before phase B) of the floor-state
explanation of the abstention ratio on 14 rules that are not in `abstention_factor`, `abstention_prospective` or
`abstention_state_rule` (duplicate check in `run.py --quick`). Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), η = 0.2.

```
python org_frontier/studies/abstention_floor_rule/run.py --quick              # CI, ~10 s
python org_frontier/studies/abstention_floor_rule/run.py --phase A --write    # a = 0, ~2 min
python org_frontier/studies/abstention_floor_rule/run.py --phase B --write    # a = 0.1 ... 0.5, ~15 min on a busy box
python org_frontier/studies/abstention_floor_rule/posthoc.py --write
```

**Result:** H1 (70 of 70) and H2 (25 of 25) supported; H4, H5, H6 refuted; H3 untestable (no floor-only rule).
Post-hoc: the all-yes state follows min(1, R (1 − a)^n), R = number of groups that cannot settle the vote.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/phase_a.json](results/phase_a.json),
[results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
