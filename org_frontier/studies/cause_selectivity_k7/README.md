# Cause selectivity at k = 7 (1/247) and k = 8 (1/502)

`cause_selectivity_derivation` explained the cause selectivity 1/(2^n − n − 1) of AND/AND all-zeros and OR/OR all-ones. Here the next sizes are tested ahead of the data: n = 8 (k = 7) with every one of 510313
partitions, and n = 9 (k = 8) in the whole-system repertoire only (a full partition check at n = 9 was estimated at over an hour and a half and not run). Exact IIT 4.0.

```
python org_frontier/studies/cause_selectivity_k7/run.py --quick   # CI subset: k = 3 AND/AND all-ones control (about 2 s)
python org_frontier/studies/cause_selectivity_k7/run.py --write   # full run (about 20 minutes, six processes)
```

**Result: H1 to H5 all SUPPORTED.**
- The cause repertoire is 0 on the n + 1 impossible states and exactly 1/247 (k = 7) and 1/502 (k = 8) on the rest, in both systems.
- The specified cause state is all zeros / (1, 1, 0, ..., 0) at both sizes.
- All 510313 k = 7 partitions of each system have selectivity 0.004048583 = 1/247, and cause value = selectivity × log2(unpartitioned / partitioned).
- In AND/AND all-zeros the cause value never exceeds the effect value (post hoc finding of the previous study, now confirmed ahead of the data). In OR/OR all-ones it does in 44990 of 510313 partitions; no claim was made about that system.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/](results/), [BACKLOG.md](BACKLOG.md).
