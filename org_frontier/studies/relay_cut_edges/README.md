# Why a third relay doubles φ

`relay_control_diagnosis` backlog item. The "or" chain S → B1..Bk → P1–P3 → S (mediator quota 1, r = 0), all-zero state, k = 0..4 relays. Every cut's PyPhi φ is compared with the number of cut real edges (k = 1, 2, 3), the cut PyPhi would choose is predicted from a formula, and the formula's k = 4 prediction is tested against PyPhi.

```
python org_frontier/studies/relay_cut_edges/run.py --quick   # CI: formula only at k = 0, 1, 2, ~10 s
python org_frontier/studies/relay_cut_edges/run.py --write   # full run, ~35 min on a busy box
```

The CI quick check is narrower than the full run: it runs the controls (stored `delay_quorum` d = 0, 1, 2) and the formula minimiser at k = 0, 1, 2 only. It does not evaluate PyPhi partitions or run k = 3 and k = 4.

**Result: four of five predictions held, one refuted.** φ of every cut equals its number of cut real edges (0 mismatches in 70,845 cuts); PyPhi's k = 4 value is 2.0 as predicted (2 real edges cut, 36 cut-matrix entries). The edge table prediction failed at k = 4: the best one-edge cut has 16 entries, not 15.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
