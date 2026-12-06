# The learner-to-mediator rule when the learner is on

`quota_ls_rule_other_pairs` backlog item 1. At an L = 1 state the mediator S uses the second quota, so partitions that do not cut L → S should already feel it. For one L = 1 state in each of 4 cells ("and"/"or" × e = 0.0, 0.5, r = 0.1) PyPhi's `sia` and all 1,061 partitions' φ are computed for six quota pairs and compared on the 323 partitions that do not cut L → S.

```
python org_frontier/studies/quota_ls_rule_L1_side/run.py --quick   # CI: the control cell and the L = 1 state choice, ~15 s
python org_frontier/studies/quota_ls_rule_L1_side/run.py --write   # full run, ~3 min
```

The CI quick check is narrower than the full run: it recomputes the control cell ((2,1) "or" e = 0.0, state 01110, φ 0.022785) and prints the L = 1 state chosen for "or" e = 0.0. It does not run the six-pair partition comparison.

**Result: H1 and H3 held, H2 refuted.** The second quota matters for uncut partitions (315 to 322 of 323 differ for (2,1) vs (2,3) and (3,1) vs (3,2)). Two pairs that share the second quota are equal in only one cell of four. The full-group φ is at most 0 everywhere, and negative in some cells.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
