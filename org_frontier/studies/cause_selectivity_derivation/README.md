# Why the cause selectivity is 1/(2^n − n − 1), and why the OR/OR all-ones cause state is (1, 1, 0, ...)

`cause_side_derivation` found the cause selectivity 1/4, 1/11, 1/26 (k = 2, 3, 4) in AND/AND all-zeros and OR/OR all-ones, and the specified cause state (1, 1, 0, ...), without explaining
either. Here a derivation from the PyPhi source is tested ahead of the data at k = 5 and k = 6 (n = 6 and 7). Exact IIT 4.0.

```
python org_frontier/studies/cause_selectivity_derivation/run.py --quick   # CI subset: k = 3 AND/AND all-ones control (about 2 s)
python org_frontier/studies/cause_selectivity_derivation/run.py --write   # full run (about 2 minutes, six processes)
python org_frontier/studies/cause_selectivity_derivation/post_hoc.py --write   # post hoc look at cause vs effect values (about 10 s)
```

**Result: H1, H2, H3 and H5 SUPPORTED; H4 REFUTED (second clause only).**
- The whole-system cause repertoire is 0 on n + 1 impossible states and exactly 1/(2^n − n − 1) on the rest, for k = 2..6 in both systems. At k = 5 that is 1/57, at k = 6 1/120.
- The specified cause state is the first possible state in PyPhi's order: all zeros for AND/AND all-zeros, (1, 1, 0, ..., 0) for OR/OR all-ones, k = 2..6.
- Every partition at k = 5 (7896) and k = 6 (61888) in both systems has the predicted selectivity, and every k = 5 cause value equals selectivity × log2(unpartitioned / partitioned).
- Refuted: in AND/AND all-zeros the cause value does not equal the effect value (it did not in the earlier k = 2..4 data either; I wrote a refuted claim into H4).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/](results/), [BACKLOG.md](BACKLOG.md).
