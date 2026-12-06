# Parties that read the learner through heavy noise

`noisy_readers` backlog item 3. Same model (latch learner L sets S's quota; three parties read L, each seeing it flipped with
probability e; "and" readers P' = S AND L seen, "or" readers P' = S OR L seen) with e ∈ {0.3, 0.5}. Quota pairs (3,1), (2,1),
r ∈ {0, 0.1}: 16 cases plus 8 controls at e = 0.1. Exact IIT 4.0 φ (PyPhi pin `b78d0e342`) for every subset in every reachable state.

```
python org_frontier/studies/noisy_readers_wide/run.py --quick   # CI: full-group φ in ONE state of two cases, ~6 s
python org_frontier/studies/noisy_readers_wide/run.py --write   # full run, ~2 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in one state each for "and" (2,1) r = 0.1 e = 0.3
(state 00000) and "or" (2,1) r = 0.1 e = 0.5 (state 00000).

**Result: five of six predictions held; H1 refuted.** "Or" (3,1) r = 0.1 stays at 0.0057823642 up to e = 0.3 and then falls to
0.000723 at e = 0.5 (exactly one eighth). H3 holds only as worded: the e = 0.3 value equals the e = 0.2 value to full precision.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
