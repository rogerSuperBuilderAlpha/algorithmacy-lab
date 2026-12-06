# Holdout test: do the three-node findings hold on fresh four- and five-node forms?

`three_node_orbits` found on all 4,096 three-node forms that no form binds unless its reads graph is strongly
connected, and, post hoc, that every strongly connected form with an XOR/XNOR node binds. This study tests
both on forms nobody had scored: the random two-input samplers of the n = 4 and n = 5 holistic-residual
panels with new seeds (n = 4: 600 forms, seed 280; n = 5: 300 forms, seed 281), scored with the tie-aware
classifier (`org_frontier/tie_aware`, binds under some tie choice).

```
python org_frontier/studies/holdout_connectivity_parity/run.py --quick   # CI subset (first 40 n=4 forms), ~5 s
python org_frontier/studies/holdout_connectivity_parity/run.py --write   # full run, several minutes on 4 cores
```

**Result: all five pre-registered predictions supported.** Strong connectivity is necessary in the new
samples too (0 of 370 n = 4 and 0 of 213 n = 5 non-strongly-connected forms bind). The three-node post-hoc
parity rule fails, as predicted: 12 of 105 (n = 4) and 15 of 52 (n = 5) strongly connected forms with a parity
node do not bind. Parity still helps: 0.8857 vs 0.5920 binding share at n = 4, 0.7115 vs 0.4571 at n = 5.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
