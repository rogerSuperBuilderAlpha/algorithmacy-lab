# Why is the backward-looking score also 0 after the incoming-only cut?

`incoming_zero_other_states` backlog item 1. The incoming-only cut scores 0 at every reachable state where L is on, on both the cause side and the effect side. The effect-side account was already in place (those links only feed L, and when L is on, L's next state does not use them). This study asks what the cause-side score is actually using, and whether that object is unchanged by the cut.

```
python org_frontier/studies/why_incoming_zero_cause/run.py --quick   # CI: stored φ, MIP, incoming φ = 0, and published forward cause probability at 00001, ~5 s
python org_frontier/studies/why_incoming_zero_cause/run.py --write   # all reachable states of six networks, ~10 s after the control
```

The CI quick check is narrower than the full run: it recomputes the control cell ((2,1) "and" e = 0.0, state 00001) only.

**Result: H2, H3, and H5 held; H1 and H4 failed.** At all 60 reachable L = 1 states, the next-state list starting from that state is unchanged by the incoming-only cut, and so is the chance that this state follows itself. The specified cause state equals the current state at only 12 of those 60 states, and the 32-slot list of previous-state chances is unchanged at only 6 of them (01111 and 11111 in each "and" network).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
