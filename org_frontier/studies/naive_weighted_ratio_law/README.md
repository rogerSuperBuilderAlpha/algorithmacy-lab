# weighted_ratio_law

This directory is `naive_weighted_ratio_law` because `weighted_ratio_law/` on main is a different study (one heavy voter, weights 1,1,1,2). The registered check is `naive-weighted-ratio-law`.

Tests a naive weighted version of the k-of-n all-off ratio law (#1391) on five weighted hubs at two
noise levels. It holds in 8 of 10 cases and fails for (2,1,1) with quota 3.

- `hypotheses.md`: conjecture, predictions, hypotheses (commit `e156453e`)
- `formulas.py`: the plain-Python predictions
- `run.py`: scored run, also the CI check (about 10 s; `--write` saves `results/results.json`)
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-07-the-vote-formula-mostly-survives-weighting.md`.
