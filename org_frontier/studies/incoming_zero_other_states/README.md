# Does the incoming-only cut score 0 at every state where the learner is on?

`incoming_cut_zero` backlog item 1. When L is already on, P(L_{t+1} = 1) is 1 regardless of the others. This study scores the incoming-only isolation at every reachable L = 1 state of the six published networks, with the reachable L = 0 states as a contrast.

```
python org_frontier/studies/incoming_zero_other_states/run.py --quick   # CI: stored φ, MIP, and incoming φ = 0 at 00001, ~5 s
python org_frontier/studies/incoming_zero_other_states/run.py --write   # all reachable states of six networks, ~10 s after the control
```

The CI quick check is narrower than the full run: it recomputes the control cell ((2,1) "and" e = 0.0, state 00001) only.

**Result: H1, H2, H3 all held.** Incoming-only φ is 0 at all 60 reachable L = 1 states. At every reachable L = 0 state the same cut scores a small positive number.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
