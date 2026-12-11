# Do twin nodes create effect-side ties that change Φ?

`effect_side_ties` found effect-side ties only when a node was a fair coin, and there they never changed Φ. This study
tries twin nodes: A and B are both noisy copies of C, and C follows each of the 256 Boolean rules of (A, B, C), at flip
probabilities 0.1, 0.25 and 0.4 (768 runs, 6,144 reachable states).

```
python org_frontier/studies/twin_effect_ties/run.py --quick   # setup only
python org_frontier/studies/twin_effect_ties/run.py --write   # full run, under a minute
python org_frontier/studies/twin_effect_ties/posthoc.py       # scores H1-H6
python org_frontier/studies/twin_effect_ties/posthoc_conditional.py   # post hoc: a state-dependent coin
```

**Result: one of six pre-registered predictions supported, two refuted, three untestable.** There was not a single
effect-side tie in 6,144 states (H1, H2 refuted; H3-H5 untestable). Cause-side ties are common (74.6%, 85.9% and 85.9% of
states) and H6 held. Post hoc: a coin that only flips in some states also gives 0 effect ties in 2,048 states.

Files: [hypotheses.md](hypotheses.md) (first pushed as commit `c57438aa`), [FINDINGS.md](FINDINGS.md),
[results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json),
[results/posthoc_conditional.json](results/posthoc_conditional.json), [BACKLOG.md](BACKLOG.md).
