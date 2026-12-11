# ratio_law_high_noise

Does the k-of-n all-off ratio law from #1391 survive high input noise (η = 0.35–0.49)? 15 of 16
runs follow it; 2-of-4 at η = 0.49 breaks it by flipping to a negative Φ.

- `hypotheses.md`: hypotheses (commit `ba29ce92`)
- `run.py`: scored run, also the CI check (about 1 min; `--write` saves `results/results.json`)
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-07-the-vote-formula-breaks-at-high-noise.md`.
