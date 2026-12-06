# Which cuts tie in the ring?

`cut_ties` found that the ring AND/AND all-ones system has 6, 8 and 5 partitions tied at the lowest normalized φ (k = 3, 4, 5).
This study lists them, with their cut matrices, and checks how they relate to the cut PyPhi reports. Exact IIT 4.0.

```
python org_frontier/studies/ring_ties/run.py --quick   # CI subset: the k = 3 control (about 1 s)
python org_frontier/studies/ring_ties/run.py --write   # full run (about 25 seconds)
```

**Result: H1, H2, H3, H5 and H6 SUPPORTED; H4 vacuous (there is nothing for it to test).**
- Every tied partition has three parts: two single platforms and the rest (with the shared node A). Shape (1, 1, k − 1).
- The tied groupings are exactly the k rotations of the reported grouping, "P_i | P_(i+1) | A and the other platforms".
- At k = 3 and 4 each grouping appears twice among the tied partitions, as two different cut matrices with the same φ (6 = 3 × 2, 8 = 4 × 2).
  At k = 5 each grouping appears once (5 = 5 × 1). Each grouping has 13 partitions in total (13 cut matrices) at every k.
- All tied partitions have the same raw φ (5, 5, 6). The reported cut is the first of them in PyPhi's enumeration order.
- The lowest-raw-φ cut (one platform against the rest, raw φ 2.0) is not tied.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
