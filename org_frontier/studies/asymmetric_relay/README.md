# One-way relay

One relay B1 between the mediator and three parties turns 1 into 0 with probability a and 0 into 1 with
probability b; (a, b) = (0.2, 0) and (0, 0.2). OR3, MAJ3, AND3 at r ∈ {0, 0.1}. Exact IIT 4.0 φ for every
subset in every reachable state.

```
python org_frontier/studies/asymmetric_relay/run.py --quick   # CI: full-group φ in the strongest state of two cases, seconds
python org_frontier/studies/asymmetric_relay/run.py --write   # full run, ~10 min
```

**Result: DIRECTION_OF_THE_FLIP_MATTERS.** OR3 r = 0 whole Φ 0.736966 (only 1 → 0) and 0.800000 (only 0 → 1),
against 0.763197 for symmetric q = 0.1; AND3 is the mirror. Noisy MAJ3 is unchanged at 0.026981 (H4 refuted).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
