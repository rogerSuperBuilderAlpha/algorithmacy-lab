# Specified-state ties

The exact rule for which tied state PyPhi specifies (open item 1 of `system_phi_any_state`), tested on 384 new cells.

```
python org_frontier/studies/specified_state_ties/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/specified_state_ties/run.py --write --jobs 4   # full run (384 cells), under a minute
python org_frontier/studies/specified_state_ties/posthoc.py   # post-hoc split of H4, needs results/results.json
```

**Result: five of six hypotheses held, H4 refuted as written.** PyPhi's picked states were inside my tied sets in 384/384 cells, and equal to "the first state in PyPhi's order among those whose float equals the float maximum" in 768/768 (cause and effect). My simple pick (first tied state, node 0 varying fastest) matched in 269 of 324 tie cases (83%), system phi matched in 384/384 cells and the reported cut in every cell where the cause state was right (329/329). The 55 misses are exactly the 55 cases where last-bit float noise (largest spread 1.9e-15) splits the tied set; H4's extra claim that PyPhi's exact tie set then has one member was wrong (it has several).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [posthoc.py](posthoc.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
