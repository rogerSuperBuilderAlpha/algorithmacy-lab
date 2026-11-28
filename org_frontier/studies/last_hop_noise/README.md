# Noise on the last hop

Each of three parties copies an exact relay B1 but flips it independently with probability p ∈ {0.05, 0.1, 0.2}.
OR3, MAJ3, AND3 at r ∈ {0, 0.1}. Exact IIT 4.0 φ for every subset in every reachable state.

```
python org_frontier/studies/last_hop_noise/run.py --quick   # CI: full-group φ in the strongest state of two cases
python org_frontier/studies/last_hop_noise/run.py --write   # full run, ~10 min
```

**Result: LAST_HOP_NOISE_COSTS_ONE_MINUS_P_CUBED.** OR3 = AND3 at r = 0: whole Φ 0.857375, 0.729000, 0.512000
= (1 − p)³ (after the run); noisy MAJ3 barely moves (0.026566 at p = 0.2; H4 refuted); MAJ3 at r = 0 stays 0 for
the whole group while subsets bind (top φ 0.262857 at p = 0.05).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
