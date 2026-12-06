# Where does the loose reader's plateau end?

`noisy_readers_wide` backlog item 1. Same model as `noisy_readers` (latch learner L sets S's quota; three parties read L, each
seeing it flipped with probability e), r = 0.1, quota pairs (3,1) and (2,1), "and" and "or" readers, with e ∈ {0.35, 0.40, 0.45}:
12 cases plus 4 controls at e = 0.3. Values at e = 0.3 and 0.5 come from `noisy_readers_wide`. Exact IIT 4.0 φ (PyPhi pin
`b78d0e342`) for every subset in every reachable state.

```
python org_frontier/studies/noisy_readers_edge/run.py --quick   # CI: full-group φ in ONE state of two cases, ~6 s
python org_frontier/studies/noisy_readers_edge/run.py --write   # full run, ~1 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in state 00000 only, for "or" (3,1) e = 0.45
(0.000826) and "and" (2,1) e = 0.40 (0.018630). The first is a single-state value, not the whole Φ (0.0057823642).

**Result: four of six predictions held; H2 and H6 refuted.** The "or" plateau does not fall anywhere on the grid: all eight
"or" values at e = 0.3 to 0.45 equal their plateau, and the fall to 1/8 and 1/2 happens only at e = 0.5, so it is a step at
the end of the range. "And" rises smoothly.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
