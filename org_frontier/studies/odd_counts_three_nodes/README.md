# odd_counts_three_nodes: why do so many 3-node networks bind under exactly 3 of the 6 renamings?

In `flag_beyond_family`, six of nine renaming-sensitive random 3-node networks bound under 3 of 6 renamings. Reading tested: PyPhi's lowest-index tie pick, applied to
states that differ in two nodes, depends only on which of the two nodes is numbered first (a 3-versus-3 split), and applied to states that differ in all three nodes depends on which
node is numbered last (3 classes of 2).

```
python org_frontier/studies/odd_counts_three_nodes/run.py --write      # 1,000 tie tables (~35 s with 2 workers; chunked, cached)
python org_frontier/studies/odd_counts_three_nodes/score.py --write
python org_frontier/studies/odd_counts_three_nodes/posthoc.py          # post hoc widening of the "top" pattern
```

**Result: five of seven pre-registered predictions held; two were refuted.** Of 1,000 new random 3-node networks, 58 are numbering-sensitive. The count of binding renamings is
2 (15 networks), 3 (29), 4 (13), 5 (1). All 29 networks with count 3 follow the "order of two nodes" pattern (29 of 29). H1 (counts only 2, 3, 4) was refuted by one network with count 5.
H4 (at least 90% of the count-2 and count-4 networks follow the "last-numbered node" pattern) was refuted narrowly: 25 of 28 (89.3%).
Post hoc: the three misses are "first-numbered node" patterns; with any single node's position allowed, 57 of 58 networks fit a pair or position pattern.

Files: [hypotheses.md](hypotheses.md) (commit `d612da5c`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [posthoc.py](posthoc.py), [BACKLOG.md](BACKLOG.md).
