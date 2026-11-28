# Noisy relay

One relay B1 between the mediator and the three parties flips the mediator's value with probability
q ∈ {0.05, 0.1, 0.2}. OR3, MAJ3, AND3 at r ∈ {0, 0.1}. Exact IIT 4.0 φ for every subset in every
reachable state.

```
python org_frontier/studies/noisy_relay/run.py --quick   # CI subset, ~2 min
python org_frontier/studies/noisy_relay/run.py --write   # full run, ~8 min
```

**Result: RELAY_NOISE_SCALES_PHI.** OR3 r = 0 whole Φ 1.0 → 0.879699, 0.763197, 0.542458; noisy MAJ3 is
exactly (1 − q) × 0.026981; relay noise does not rescue a majority (0 at r = 0).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
