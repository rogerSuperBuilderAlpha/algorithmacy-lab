# single_voter_cut

A closed form for the effect side of the single-voter cut in k-of-n threshold hubs, and which side sets
Φ. It follows #1389. It also reports an unregistered exact ratio, cause φ = effect φ / Σ_{j<k} C(n, j).

- `hypotheses.md`: formula, predictions, hypotheses (commit `59690033`)
- `run.py`: scored run, also the CI check (`--write` saves `results/results.json`)
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-07-the-vote-score-has-a-formula-too.md`.
