# Is the specified cause state just the most likely previous state?

`why_incoming_zero_cause` backlog item 3. The specified cause state equals the current state at only 12 of 60 L = 1 states. This study asks whether that specified state is simply the previous state with the most mass in the intact cause repertoire.

```
python org_frontier/studies/specified_cause_mode/run.py --quick   # CI: stored φ, MIP, incoming φ = 0, and specified = mode = 00001, ~5 s
python org_frontier/studies/specified_cause_mode/run.py --write   # all reachable states of six networks, ~10 s after the control
```

The CI quick check is narrower than the full run: it recomputes the control cell ((2,1) "and" e = 0.0, state 00001) only.

**Result: H1 and H2 held; H3 and H4 failed.** At all 60 L = 1 states, the specified cause is the unique most likely previous state. At 4 of 54 L = 0 states there is a tie, so there is no unique most likely previous state.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
