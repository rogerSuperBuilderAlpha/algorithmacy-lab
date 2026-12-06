# Why does cutting only the links into the learner score exactly 0?

`why_the_cuts_tie` backlog item 1. After the incoming-only isolation of L, the partitioned probability equals the forward probability and the score is 0. This study asks whether the full repertoires match, and whether that is because L's next state does not use the other units when L is already on.

```
python org_frontier/studies/incoming_cut_zero/run.py --quick   # CI: stored φ, MIP, and incoming φ = 0, ~5 s
python org_frontier/studies/incoming_cut_zero/run.py --write   # six cases, about 5 s after the control
```

The CI quick check is narrower than the full run: it recomputes the control cell ((2,1) "and" e = 0.0, state 00001) and checks that `sia` recovers φ −0.162124 and MIP cut `0000100001000010000111110`, and that the incoming-only cut has φ = 0 with equal forward and partitioned probabilities at the specified state.

**Result: H1, H2, H3, H4 all held.** The incoming-only cut's full forward and partitioned repertoires are identical on both sides (difference 0). The outgoing-only cut's are not. When L is on, P(L_{t+1} = 1) does not depend on the other units; when L is off, it does.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
