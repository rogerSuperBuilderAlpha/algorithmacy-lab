# Where do effect-side ties occur?

In the four-party family no tie ever occurred on the effect side (0 of 2,704 states). This study asks whether noise
creates them. 200 random 3-node networks (seed 2815), each node a random Boolean rule of all three nodes, flipped with
probability e in {0, 0.1, 0.25}: 4,248 reachable states across the three levels.

```
python org_frontier/studies/effect_side_ties/run.py --quick       # setup only
python org_frontier/studies/effect_side_ties/run.py --write       # full run, under a minute
python org_frontier/studies/effect_side_ties/posthoc.py           # scores H1-H6
python org_frontier/studies/effect_side_ties/posthoc_coin.py      # post hoc: one fair-coin node
```

**Result: two of six pre-registered predictions supported, three refuted, one untestable.** Noise does not create
effect-side ties: 0 effect-tied states in all 4,248 reachable states at every noise level (H2, H3 refuted). Cause-side
ties are common (39% of states at e = 0, 50% at 0.1, 57.5% at 0.25) and the share rises with noise (H4 refuted).
Post hoc: replacing one node with a fair coin (p = 0.5, depends on nothing) gives an effect-tied state in 3,054 of
3,054 reachable states, and the tie choice never changes Φ (0 of 3,054).

Files: [hypotheses.md](hypotheses.md) (first pushed as commit `2ac85809`), [FINDINGS.md](FINDINGS.md),
[results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json),
[results/posthoc_coin.json](results/posthoc_coin.json), [BACKLOG.md](BACKLOG.md).
