# Parties that read the learner through noise

`reader_mixes` backlog item 3. Latch learner L sets S's quota; all three parties read L, each seeing it flipped with probability
e ∈ {0.1, 0.2}: "and" readers (P' = S AND L seen) or "or" readers (P' = S OR L seen). Quota pairs (3,1), (2,1), r ∈ {0, 0.1}:
16 cases plus 8 controls at e = 0. Exact IIT 4.0 φ (PyPhi pin `b78d0e342`) for every subset in every reachable state.

```
python org_frontier/studies/noisy_readers/run.py --quick   # CI: full-group φ in ONE state of two cases, ~10 s
python org_frontier/studies/noisy_readers/run.py --write   # full run, ~3 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in one state each for "and" (2,1) r = 0.1 e = 0.1
(state 00000) and "or" (2,1) r = 0.1 e = 0.1 (state 01110).

**Result: two of five predictions held; H1, H4 and H5 refuted.** Noise on the reading does not make the group bind at r = 0
(whole Φ stays 0 in all 8 r = 0 cases). It does lift the "and" version off zero at r = 0.1 (0.000486 and 0.010431 at e = 0.1).
The learner is alone as the strongest unit in 6 of 16 cases.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
