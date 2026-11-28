# Other quota pairs for the noisy readers

`or_switch_on_grid` and `noisy_readers_fine` backlog item 2. Same model as `noisy_readers` (mediator S needs q_c yes votes when the latch learner L is 0 and q_t when L is 1; three parties read L, each seeing it flipped with probability e), r = 0.1, "and" and "or" readers. New pairs (3,2), (1,2), (1,3), (2,3), (1,1), (2,2), (3,3), e ∈ {0.0, 0.1, 0.5, 0.9}: 56 cells plus 16 control cells of (3,1) and (2,1). Exact IIT 4.0 φ (PyPhi pin `b78d0e342`) for every subset in every reachable state.

```
python org_frontier/studies/other_quota_pairs/run.py --quick   # CI: full-group φ in ONE state of two cases, ~6 s
python org_frontier/studies/other_quota_pairs/run.py --write   # full run, ~9 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in one state for "or" (3,2) e = 0.0 (state 10000, 0.005782) and "or" (1,2) e = 0.0 (state 00000, 0.067877); in both cases that state gives the whole Φ. It does not run the controls or the other cells.

**Result: five of six predictions held; H5 refuted.** Quota (3,2) gives exactly the same whole Φ as (3,1) in all 8 cells. The largest value among the new cells is 0.067877 ("or", e = 0.0, quota (1,2) or (1,3)).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
