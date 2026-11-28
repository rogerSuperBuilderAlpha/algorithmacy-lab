# Partial synchrony with mediator noise

The 26 of 75 update schedules in which the mediator acts in the last block, on OR3, MAJ3, AND3, with the
mediator misreading each party with probability r ∈ {0, 0.05, 0.1, 0.2}. Exact IIT 4.0 φ for every subset
in every reachable state.

```
python org_frontier/studies/partial_sync_noise/run.py --quick   # CI subset, ~4 s
python org_frontier/studies/partial_sync_noise/run.py --write   # full run, ~21 s
```

**Result: NOISE_DOES_NOT_RESCUE_TURNS.** Whole Φ is 0 in all 225 non-synchronous cases; the noise-free
{S, one party} bond (Φ 2.0) drops to {S} alone (0.853953 at r = 0.05).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
