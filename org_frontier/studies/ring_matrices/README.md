# The 13 cut matrices of the ring's tied grouping

Each rotation grouping of the ring's tied cut, "P1 | P2 | A and the other platforms", has 13 partitions (13 different cut matrices).
This study scores all 13 at k = 3, 4, 5, 6 and shows why two of them tie at k = 3, 4 and one at k = 5, 6. Exact IIT 4.0.

```
python org_frontier/studies/ring_matrices/run.py --quick   # CI subset: the k = 3 control (about 1 s)
python org_frontier/studies/ring_matrices/run.py --write   # full run (about 3 minutes, mostly enumerating k = 6)
```

**Result: H1, H2, H3, H4, H6 SUPPORTED; H5 REFUTED.**
- 13 distinct matrices at every k; their raw φ is always one of 4, 5, 6, 7 (2, 6, 3, 2 matrices).
- The tied matrices are alone at the lowest normalized φ; the runner-up is 0.667, 0.4615, 0.3571, 0.2941 against 0.625, 0.4545, 0.3529, 0.2857.
- The two tied matrices at k = 3, 4 are not exchanged by swapping P1 and P2 (H5 refuted).
- Post hoc: the winner is the matrix with the best raw-φ-per-cut-pair among raw φ 5 (max 3n − 4 pairs cut, two matrices) at k = 3, 4 and among
  raw φ 6 (max 4n − 7 pairs, one matrix) at k = 5, 6. 5/(3n − 4) = 0.625, 0.4545, 0.3571, 0.2941 against 6/(4n − 7) = 0.6667, 0.4615, 0.3529, 0.2857.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
