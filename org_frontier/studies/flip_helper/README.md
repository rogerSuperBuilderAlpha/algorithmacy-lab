# flip_helper: a value-flip helper in numbering.py, checked against direct PyPhi runs

`flip_default_pick` and `flip_default_rest` showed that flipping every node's 0 and 1 reverses PyPhi's tie order, so the default of the flipped network is the HIGHEST-index
pick of the original tie table. This study puts that into `org_frontier/tie_aware/numbering.py` (`default_phi_under(..., flip=True)`, `numbering_flag(..., with_flips=True)`,
`form_numbering_flag(..., with_flips=True)`, `complement_rules`) and `cli.py` (`--numbering --flips`), with tests, and checks it on 245 networks against direct PyPhi runs.

```
python org_frontier/tie_aware/test_numbering.py                    # all tests, includes the new ones
python org_frontier/tie_aware/cli.py --form ats_triad_mediator --numbering --flips
python org_frontier/studies/flip_helper/run.py --write             # 245 tie tables + 2,190 direct runs (~8 min, 6 workers, shared machine)
python org_frontier/studies/flip_helper/score.py --write
```

**Result: all seven pre-registered predictions held.** Helper verdict = direct verdict and helper Φ = direct Φ (1e-6) in 30/30 (forms), 1,200/1,200 (random 3-node), 960/960 (random 4-node).
All 10 networks flagged sensitive by node renamings alone stay sensitive with flips (10/10); 11 more become sensitive only with flips (predicted 1 to 12). No effect-side ties (245/245 applicable).
Tie tables took 12 s and the direct phase 491 s (limits 5 and 30 min).

Files: [hypotheses.md](hypotheses.md) (commit `70bd1a20`; code and tests commit `092bc13a`, both before the run), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/score.json](results/score.json), [BACKLOG.md](BACKLOG.md).
