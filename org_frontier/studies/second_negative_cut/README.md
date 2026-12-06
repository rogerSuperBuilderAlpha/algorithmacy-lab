# What is the other negative cut when the learner is on?

`learner_on_negative_phi` backlog item 1. In each of six cases with a negative whole-group φ, exactly two of 1,061 partitions are negative. This study identifies the second one.

```
python org_frontier/studies/second_negative_cut/run.py --quick   # CI: the stored negative control and MIP, ~15 s
python org_frontier/studies/second_negative_cut/run.py --write   # full run, ~2 min
```

The CI quick check is narrower than the full run: it recomputes the control cell ((2,1) "and" e = 0.0, state 00001, φ −0.162124, MIP cut `0000100001000010000111110`). It does not list the other negative partition.

**Result: H1, H2, H3, H5 held; H4 refuted.** The second negative cut is the outgoing-only isolation of L (every link from L to the others, including L → S), the same cut in all six cases. It is not the incoming-only isolation that was the MIP for the zero-scoring pairs. After seeing the numbers (not predicted): this cut has exactly the same φ as the published two-way MIP.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
