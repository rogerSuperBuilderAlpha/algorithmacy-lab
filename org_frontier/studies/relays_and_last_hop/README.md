# Two relays and the last hop together

Mediator S over three parties, chain S → B1 → B2 → parties. B1 and B2 flip their copy with probability q; each party flips its
copy of B2 with probability p. Six nodes. OR3 (r = 0, 0.1) and MAJ3 (r = 0.1), (q, p) ∈ {0.1, 0.2}²: 12 cases, plus controls.
Exact IIT 4.0 φ (PyPhi pin `b78d0e342`) for the full group in every reachable state.

```
python org_frontier/studies/relays_and_last_hop/run.py --quick   # CI: full-group φ in ONE state of two cases, ~15 s
python org_frontier/studies/relays_and_last_hop/run.py --write   # full run, tens of minutes on a busy machine
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in the all-zero state for OR3 r = 0 at
q = p = 0.1 and for MAJ3 r = 0.1 at q = p = 0.2 only.

**Result: all five predictions held.** For "any yes", whole Φ is the p = 0 two-relay value times (1 − p)³ to 9 decimals in all
8 cells; for the majority the factor is (1 − p)³ / ((1 − p)³ + p³) (0.998630 and 0.984615); relay noise costs more than
last-hop noise at the same size in all three rows.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
