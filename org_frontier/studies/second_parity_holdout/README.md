# Holdout: does a second parity node rescue a strongly connected form?

`parity_nonbinder_anatomy` found, post hoc, that strongly connected forms with two or more parity (XOR/XNOR)
nodes almost always bind (47 of 49) while forms with exactly one parity node often do not (25 fail of 108).
This study tests that on fresh random two-input samples (n = 4: 900 forms, seed 290; n = 5: 450 forms,
seed 291), scored with the tie-aware classifier (`org_frontier/tie_aware`, binds under some tie choice).

```
python org_frontier/studies/second_parity_holdout/run.py --quick   # CI subset (first 40 n=4 forms), ~6 s
python org_frontier/studies/second_parity_holdout/run.py --write   # full run, several minutes on 4 cores
```

**Result: four of five predictions supported; H2 refuted on its count condition.** Forms with two or more
parity nodes: 49 of 49 bind at n = 4 and 13 of 15 at n = 5 (62 of 64). Forms with exactly one: 116 of 130 at
n = 4 (0.8923) and 40 of 57 at n = 5 (0.7018). H2 asked for at least 20 multi-parity forms at n = 5; only 15
occurred (the share, 0.8667, met its 0.85 bar), so it is recorded as refuted.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).

CI check: `second-parity-holdout` in `ci/reproduce.json` re-derives the structure counts of the quick subset.
