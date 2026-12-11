# Multi-homing platforms

Two platforms P1, P2, three parties: A1 belongs to P1, A3 belongs to P2, and A2 multi-homes (both platforms
read it and both answer it). Platform rule AND or OR; the shared party combines the two answers by AND, OR,
XOR, "P1 only" or "keep its own state". 10 forms, exact IIT 4.0 φ for every subset in every reachable state.

```
python org_frontier/studies/multihoming_platforms/run.py --quick   # CI subset, ~10 s
python org_frontier/studies/multihoming_platforms/run.py --write   # full run, ~45 s
```

**Result: whole Φ is positive in only 3 of 10 forms.** The whole five-node group binds (Φ = 2.0) when the
shared party uses the same rule as the platforms, AND with AND and OR with OR (H1, H2 SUPPORTED). It never
binds when the shared party ignores one platform or keeps its own state (H4 SUPPORTED, H3 REFUTED on the tie
set only). XOR is not symmetric: whole Φ is 1.0 with OR platforms and 0 with AND platforms (H5 REFUTED).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
