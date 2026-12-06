# Which tied state does PyPhi's default pick, and does the default verdict depend on how parties are numbered?

PyPhi breaks ties between equally good cause/effect states arbitrarily. This study identifies which tied state its
default analysis uses (Part A, 676 four-party classes, 2,704 reachable states) and checks whether renumbering the
parties changes the default verdict while "binds under some / every tie choice" stays fixed (Part B, 48
no-symmetry classes x 24 renamings = 1,152 tables).

```
python org_frontier/studies/default_tie_rule/run.py --quick   # class counts only
python org_frontier/studies/default_tie_rule/run.py --write   # full run (checkpointed), ~35 min on 5 cores
python org_frontier/studies/default_tie_rule/posthoc.py --write
```

**Result: six of seven pre-registered predictions supported, one refuted.** In 2,704 of 2,704 reachable states the
default cause state is the first entry of PyPhi's tie list, which is the lowest-index tied state; the tie lists are
always in ascending index order. Φ under the luckiest and under every tie choice is identical across all 24 renamings
in 48 of 48 classes. The prediction that the default verdict would change with the numbering in at least 60% of the
classes (H6) is **refuted**: it does in 12 of 48 (25%).

Files: [hypotheses.md](hypotheses.md) (first pushed as commit `51dd5e1e`), [FINDINGS.md](FINDINGS.md),
[results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json),
[BACKLOG.md](BACKLOG.md).

CI check: `default-tie-rule` in `ci/reproduce.json` re-derives the class counts (676 and 128).
