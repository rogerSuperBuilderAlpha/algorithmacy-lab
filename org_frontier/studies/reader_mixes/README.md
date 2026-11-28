# Mixed readers of the learner

`and_readers` backlog item 3. Latch learner L sets S's quota; each of the three parties is a copy (P' = S), an "and" reader
(P' = S AND L) or an "or" reader (P' = S OR L). All 10 mixes of the three types × quota pairs (3,1), (2,1) × r ∈ {0, 0.1}: 40 cases.
Exact IIT 4.0 φ (PyPhi pin `b78d0e342`) for every subset in every reachable state.

```
python org_frontier/studies/reader_mixes/run.py --quick   # CI: full-group φ in ONE state of two cases, ~10 s
python org_frontier/studies/reader_mixes/run.py --write   # full run, ~4 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in one state each for copy+copy+or at (2,1)
r = 0.1 (state 01110) and copy+or+or at (3,1) r = 0.1 (state 10000).

**Result: four of five predictions held; H4 refuted.** Any "and" reader zeroes whole Φ; mixes with only copies and "or" readers match
the all-"or" values. Only five distinct whole-Φ values occur in the 40 cases. The learner is alone as the strongest unit in 13 of 24
cells with an "and" reader (12 are the mixes that have both an "and" and an "or" reader).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
