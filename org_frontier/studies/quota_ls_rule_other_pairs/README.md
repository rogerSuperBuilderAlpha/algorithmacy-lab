# Does the learner-to-mediator rule explain other quota pairs?

`quota_equality_cause` backlog item 1. Group C: (2,1), (2,2), (2,3); group D: (1,2), (1,1), (1,3), with the equal pairs (2,2) and (1,1) where L does not change S's quota. r = 0.1, "and"/"or" readers, e = 0.0, 0.1, 0.5, 0.9. For the best state of each base pair, PyPhi's chosen cut and every one of the 1,061 partitions' φ are compared across the three pairs.

```
python org_frontier/studies/quota_ls_rule_other_pairs/run.py --quick   # CI: sia in ONE state of one cell for (2,2), ~10 s
python org_frontier/studies/quota_ls_rule_other_pairs/run.py --write   # full run, ~25 min (per-cell progress saved to /workspace/partials)
```

The CI quick check is narrower than the full run: it recomputes the full-group φ and whether the cut includes L → S in one state (10000) of one cell ("or" e = 0.1, pair (2,2)). It does not run the controls or the partition comparison.

**Result: H1–H3 held, H4 refuted.** 12 of 16 cells were analysed. Partitions that leave L → S alone have the same φ for every pair when L = 0; where φ differs, a chosen cut cuts L → S; partitions that differ only in the L → S entry of an equal pair have the same φ. The equal pair's chosen cut cuts L → S in only 5 of the 9 cells where it has one.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
