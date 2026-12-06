# The ring's 13 cut matrices at k = 7

`ring_matrices` explained k = 3..6 after the fact. This study states the k = 7 (eight nodes) prediction first and checks it. Exact IIT 4.0.

```
python org_frontier/studies/ring_matrices_k7/run.py --quick   # CI subset: k = 3 control (about 1 s)
python org_frontier/studies/ring_matrices_k7/run.py --write   # full run (about 15 minutes; the reported cut scans all partitions)
```

**Result: H1-H6 all SUPPORTED.**
- 13 partitions, 13 distinct matrices; raw φ exactly 4, 5, 6, 7 with 2, 6, 3, 2 matrices; best pair counts 14, 20, 25, 26.
- One matrix has the lowest normalized φ: 0.24 = 6/25 (raw φ 6, 25 pairs cut, the k-form with row sums 7, 6, 2, 2, 2, 2, 2, 2). The next is 0.25 (two matrices with raw φ 5, 20 pairs).
- The cut `new_big_phi.sia` reports for the whole ring is that matrix.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
