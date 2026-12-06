# Why do (3,1) and (3,2) have the same incoming-only score when the learner is off?

`why_incoming_zero_cause` backlog item 2. The incoming-only cut's small positive scores at L = 0 match exactly for (3,1) and (3,2) in both published cells. This study asks why, using the fact that the second quota is used only in TPM rows with L = 1.

```
python org_frontier/studies/why_l0_incoming_match/run.py --quick   # CI: stored φ, MIP, incoming φ = 0 at 00001, and the published off-score at 00000, ~5 s
python org_frontier/studies/why_l0_incoming_match/run.py --write   # all reachable L = 0 states of six networks, ~8 s after the control
```

The CI quick check is narrower than the full run: it recomputes the control cell ((2,1) "and" e = 0.0) only.

**Result: H1–H5 all held.** The L = 0 TPM rows, the next-state lists, the previous-state lists, and the incoming-only scores are identical for (3,1) and (3,2). The (2,1) scores differ.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
