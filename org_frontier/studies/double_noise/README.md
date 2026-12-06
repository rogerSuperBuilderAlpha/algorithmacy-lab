# Noise on the relay and the last hop together

`delay_quorum` d = 1 model (mediator S, parties P1–P3, relay B1). B1 flips S's decision with probability q, each
party flips B1's with probability p. OR3 and MAJ3, (q, p) ∈ {0.1, 0.2}². Exact IIT 4.0 φ for every subset in every
reachable state.

```
python org_frontier/studies/double_noise/run.py --quick   # CI: full-group φ in ONE state of two cases, ~1 min
python org_frontier/studies/double_noise/run.py --write   # full run (all subsets, all states, 12 cases + 13 controls), ~6 min
```

The CI quick check is narrower than the full run: the all-zero state, full group only, for OR3 r = 0 at
(q, p) = (0.1, 0.1) and MAJ3 r = 0.1 at (0.2, 0.2).

**Result: NOISES_MULTIPLY.** All five predictions held. For "any yes" (OR3 = AND3), whole Φ = (1 − p)³ × the
relay-only Φ at every (q, p), r = 0 and r = 0.1 (e.g. 0.556371 = 0.729 × 0.763197). For the majority the last-hop
factor does not depend on q. After the run: that factor is exactly (1 − p)³ / ((1 − p)³ + p³) (729/730 and 64/65).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
