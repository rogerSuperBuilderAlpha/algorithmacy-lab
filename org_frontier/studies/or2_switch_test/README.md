# or2_switch_test: does the straight line in 1/x predict the two-voter switch?

Prospective test of a post-hoc line (`switch_point_fine`) that predicted the n = 2 quiet-state switch at 0.4022 to 0.4024. Hypotheses were committed first (`e7894acdf9cc4c8ba3c0fba57d8891e5377c189b`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), OR_n groups, reading noise x, no flip noise.

- `hypotheses.md` — seven predictions, written before any n < 3 Φ was computed.
- `run.py` — pre-registered grid (n = 2: x = 0.398 … 0.408; n = 1: x = 0.455 … 0.467). `--quick` is the CI check; `--write` writes `results/results.json`.
- `posthoc.py` — not pre-registered: where the n = 2 switch actually is.
- `FINDINGS.md`, `BACKLOG.md`.

```sh
python org_frontier/studies/or2_switch_test/run.py --quick
python org_frontier/studies/or2_switch_test/run.py --write
python -m org_frontier.studies.or2_switch_test.posthoc --write
```
