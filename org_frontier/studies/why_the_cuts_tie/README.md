# Why do the two-way cut and the outgoing-only cut have the same score?

`second_negative_cut` backlog item 1. In six cases the outgoing-only isolation of L and the two-way isolation have exactly the same φ. This study asks whether the cause and effect repertoires themselves are the same, and whether the incoming-only isolation is a different computation.

```
python org_frontier/studies/why_the_cuts_tie/run.py --quick   # CI: stored φ, MIP, and both named cuts, ~5 s
python org_frontier/studies/why_the_cuts_tie/run.py --write   # six cases, about 5 s after the control
```

The CI quick check is narrower than the full run: it recomputes the control cell ((2,1) "and" e = 0.0, state 00001) and checks that `sia` and `evaluate_partition` on the two-way and outgoing-only cuts recover φ −0.162124 and MIP cut `0000100001000010000111110`.

**Result: H1, H2, H3, H4 all held.** The two-way and outgoing-only cuts have identical cause and effect repertoires and identical selectivity (difference 0). The incoming-only cut is a different computation: its partitioned repertoires differ, and its system φ is 0, not the MIP score.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
