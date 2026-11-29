# Why the best one-edge cut jumps by 4 at four relays

`relay_cut_edges` backlog item 1. For the "or" chain S → B1..Bk → P1–P3 → S (quota 1, r = 0), the largest cut-matrix size among cuts that cut exactly one real edge (L_1) is 3, 6, 9, 12, 16 at k = 0..4. This study tests that it is the largest |A|·|B| of a two-part split with exactly one real edge from A to B, which is floor((k + 4)² / 4) for k >= 1.

```
python org_frontier/studies/relay_one_edge_cuts/run.py --quick   # CI: two-part search at k = 0..4, ~3 s
python org_frontier/studies/relay_one_edge_cuts/run.py --write   # full run, ~25 min (k = 5 full enumeration saves progress and resumes)
```

The CI quick check is narrower than the full run: it runs the controls and the two-part search at k = 0..4 only. It does not run k = 5..10 or the k = 5 full enumeration.

**Result: all four predictions held.** The two-part search gives 20, 25, 30, 36, 42, 49 at k = 5..10, and a full enumeration of all 4,419,572 PyPhi partitions at k = 5 gives L_1 = 20.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
