# Disjoint read and answer sets

One platform P with five parties (n = 6); the read set R and the answered set T overlap in different places
(including disjoint sets and partial overlaps). Tests the `who_hears_back` law (the bound unit is the closed
loop R ∩ T) out of sample: five parties instead of four, and sets that are not nested prefixes. 9 forms, exact
IIT 4.0 φ for every subset in every reachable state.

```
python org_frontier/studies/disjoint_read_answer/run.py --quick   # CI subset, ~10 s
python org_frontier/studies/disjoint_read_answer/run.py --write   # full run, ~2 min
```

**Result: all four predictions held.** Whole Φ is positive only when P reads and answers all five parties
(5.0, AND and OR). Otherwise the top unit is P plus the loop R ∩ T, at φ = 3.0 (loop of 3), 4.0 (loop of 4), or
2.0 (loop of 1 or 2, where the single-party pairs tie). With no loop, P is in no top unit and the top φ is 1.0.
Which parties form the loop does not depend on their position or on the read and answered sets being nested.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
