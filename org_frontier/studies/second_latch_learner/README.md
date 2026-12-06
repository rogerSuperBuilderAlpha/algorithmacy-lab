# A second, easier-to-trigger learner

A new coordination-over-time question after `why_cut_opens_off_path`. The published one-learner model is extended by a second latch L2 that turns on when S and at least two parties are on. L1 remains the unanimous latch. S uses the second vote-count when either learner is on. Parties still read only L1.

```
python org_frontier/studies/second_latch_learner/run.py --quick   # CI: published five-node control only, ~5 s
python org_frontier/studies/second_latch_learner/run.py --write   # full run, ~2 min after the control
```

The CI quick check is narrower than the full run: it recomputes the published five-node control cell only. It does not score H1–H5.

**Result: four of five predictions held; H1 refuted.** PyPhi will analyze some states with L1 on and L2 off (they have themselves as predecessors), though none of them can be reached from everyone-off. Cutting only the links into a learner still scores 0 when that learner is on. The whole group never outscores the strongest pair or single.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
