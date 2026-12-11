# vote_ratio_test

An out-of-sample test of the k-of-n closed form spotted in #1390, Φ = φ_e / Σ_{j<k} C(n, j), on nine
new cases up to 3-of-6.

- `hypotheses.md`: conjecture, predictions, hypotheses (commit `dd74285d`)
- `run.py`: scored run, also the CI check (about 3 min; `--write` saves `results/results.json`)
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-07-the-vote-formula-holds-up.md`.
