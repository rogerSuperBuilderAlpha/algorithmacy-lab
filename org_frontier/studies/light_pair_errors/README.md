# light_pair_errors

The (1, 1, 2) weighted hub, at quotas 2 and 3, with shared mistakes between its two light parties
(ρ from 0 to 1, η 0.1/0.2). It checks for a tie-break jump like #1370 and for the direction of
the change in whole Φ.

- `hypotheses.md`: pre-registration (commit `639c8f67`)
- `run.py`: scored run, also the CI check (`--write` saves `results/results.json`)
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-07-shared-mistakes-can-help.md`.
