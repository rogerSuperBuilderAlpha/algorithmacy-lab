# Why quota (3,2) gives exactly the same Φ as (3,1)

`other_quota_pairs` backlog items 1 and 2. For the state with the largest full-group φ in each of 16 cells, PyPhi's chosen cut and every partition's φ are compared between quota pairs (3,1)/(3,2) and (1,2)/(1,3), asking whether the cut includes the connection L → S (where the second quota enters). r = 0.1, "and"/"or" readers, e = 0.0, 0.1, 0.5, 0.9.

```
python org_frontier/studies/quota_equality_cause/run.py --quick   # CI: sia in ONE state of one cell for both quotas, ~40 s
python org_frontier/studies/quota_equality_cause/run.py --write   # full run, ~12 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ and whether the cut includes L → S in one state of one cell ("or" e = 0.1, state 10000, both quotas, 0.005782). It does not run the controls or the partition comparison.

**Result: all five predictions held.** The picked cut never cuts L → S for (3,1)/(3,2), so the second quota cannot matter; in two cells of (1,2)/(1,3) it does cut L → S and the values differ.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
