# Do the ring's tied cuts stay the rotations at six platforms?

`ring_ties` found that the ring AND/AND all-ones system's tied cuts at k = 3, 4, 5 are the k rotations of one grouping. This study
scores all 61,888 partitions of the k = 6 ring (n = 7). Exact IIT 4.0.

```
python org_frontier/studies/ring_k6_ties/run.py --quick   # CI subset: the k = 4 control (about 3 s)
python org_frontier/studies/ring_k6_ties/run.py --write   # full run (about 2 minutes with 6 processes)
```

**Result: all seven predictions SUPPORTED.**
- 6 partitions tie at the minimum normalized φ (2/7 = 0.285714): the 6 rotations of "P_i | P_(i+1) | A and the other four", one cut
  matrix each (as at k = 5), every one with raw φ 6.0 and 21 cut connections.
- The reported φ is 6.0; the reported cut is the first of them in enumeration order (order 17, as at k = 5).
- The lowest raw φ is 2.0 (P1 | rest) and is not tied. Each rotation grouping has 13 partitions in total.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
