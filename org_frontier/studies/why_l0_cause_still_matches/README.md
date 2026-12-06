# Why do the backward-looking lists still match when the learner is off?

`why_l0_incoming_match` backlog item 1. The (3,1) and (3,2) cause repertoires match at every L = 0 state even though every L = 1 TPM row differs. This study asks whether that is because a current L = 0 state cannot have come from a previous L = 1 state.

```
python org_frontier/studies/why_l0_cause_still_matches/run.py --quick   # CI: stored φ, MIP, incoming φ = 0 at 00001, and the published off-score at 00000, ~5 s
python org_frontier/studies/why_l0_cause_still_matches/run.py --write   # all reachable states of six networks, ~5 s after the control
```

The CI quick check is narrower than the full run: it recomputes the control cell ((2,1) "and" e = 0.0) only.

**Result: H1–H4 all held.** At every L = 0 state the cause repertoire, intact and after the incoming-only cut, has mass 0 on previous L = 1 states. At every L = 1 state that mass is strictly positive, and the (3,1) and (3,2) lists differ.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
