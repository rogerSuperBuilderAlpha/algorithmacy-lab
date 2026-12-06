# Why do some on-states put all of their weight on previous on-states?

`why_l0_cause_still_matches` backlog item 1. At some L = 1 states the cause repertoire has mass 1.0 on previous L = 1 states. This study asks whether that is because the only off-state that can turn the learner on, 11110, cannot produce those current states.

```
python org_frontier/studies/why_on_mass_is_one/run.py --quick   # CI: stored φ, MIP, incoming φ = 0 at 00001, and the published off-score at 00000, ~5 s
python org_frontier/studies/why_on_mass_is_one/run.py --write   # all reachable L = 1 states of six networks, ~5 s after the control
```

The CI quick check is narrower than the full run: it recomputes the control cell ((2,1) "and" e = 0.0) only.

**Result: H1–H3 all held.** Only 11110 of the 16 off-rows can turn the learner on. A current on-state has mass 1.0 on previous on-states exactly when 11110 cannot produce it. In "and" that happens at 01111 and 11111; in "or" it happens at the other 14 on-states, and not at 01111 or 11111.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
