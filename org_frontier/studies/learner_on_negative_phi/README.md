# Why some whole-group scores are negative when the learner is on

`quota_ls_rule_L1_side` backlog item 3. At a published L = 1 state, some quota pairs have a negative whole-group φ. This study asks whether PyPhi's signed GID formula with no floor, already traced on a different system in `negative_phi_source`, accounts for those scores, and whether the minus sits only on the cause side.

```
python org_frontier/studies/learner_on_negative_phi/run.py --quick   # CI: the stored negative control, ~15 s
python org_frontier/studies/learner_on_negative_phi/run.py --write   # full run, ~3 min
```

The CI quick check is narrower than the full run: it recomputes the control cell ((2,1) "and" e = 0.0, state 00001, φ −0.162124). It does not decompose the other pairs or enumerate partitions.

**Result: H1, H3, H4, H5, H6 held; H2 refuted.** The no-floor formula accounts for the minus, and the whole-group score is the most negative of the 1,061 partitions. Both sides of the chosen cut are negative, so the guess that only the cause side would be negative failed. Pairs that scored zero at the same state have no negative partitions. At the matching state with L off, the scores are non-negative.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
