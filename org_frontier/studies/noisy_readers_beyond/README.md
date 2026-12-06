# Past the guesswork point: flip probabilities above one half

`noisy_readers_edge` backlog item 1. Same model as `noisy_readers` (latch learner L sets S's quota; three parties read L, each
seeing it flipped with probability e), r = 0.1, quota pairs (3,1) and (2,1), "and" and "or" readers, with
e ∈ {0.55, 0.60, 0.70, 0.90}: 16 cases plus 4 controls at e = 0.5. Exact IIT 4.0 φ (PyPhi pin `b78d0e342`) for every subset in
every reachable state.

```
python org_frontier/studies/noisy_readers_beyond/run.py --quick   # CI: full-group φ in ONE state of two cases, ~6 s
python org_frontier/studies/noisy_readers_beyond/run.py --write   # full run, ~1 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in state 00000 only, for "and" (3,1) e = 0.90
(0.000825) and "and" (2,1) e = 0.70 (0.022035). These are single-state values; the second differs from that cell's whole Φ (0.025461).

**Result: three of six predictions held; H1, H2 and H5 refuted.** The "or" plateau does not come back above one half: whole Φ is
exactly 0 at e = 0.55, 0.60 and 0.70 for both pairs, and only returns at e = 0.90 (0.000489 and 0.010443). "And" (2,1) stops rising
at e = 0.60 and stays at 0.025461.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
