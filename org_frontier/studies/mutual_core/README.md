# The mutual-read core

`platforms_read_each_other` found a three-member unit (two platforms plus the shared party, P1P2A2) at φ = 6.0
inside a five-member system. Here the exclusive parties A1 and A3 are removed one at a time and together, for
all six rule pairs (platform rule AND/OR, shared-party rule AND/OR/XOR). Exact IIT 4.0 φ for every subset in
every reachable state.

```
python org_frontier/studies/mutual_core/run.py --quick   # CI subset, ~10 s
python org_frontier/studies/mutual_core/run.py --write   # full run, ~25 s
```

**Result: H1–H5 all SUPPORTED.** The bare three-node core (P1' = op(A2, P2), P2' = op(A2, P1),
A2' = s(P1, P2)) has whole Φ exactly 6.0 for AND/AND and OR/OR. Adding either exclusive party drops the whole to
2.0 while the core stays the strongest unit at 6.0.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
