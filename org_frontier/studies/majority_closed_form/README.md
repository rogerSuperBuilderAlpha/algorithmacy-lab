# majority_closed_form

Tests whether the OR-hub closed form (#1388) carries over to k-of-n threshold hubs (2-of-3, 2-of-4 and
3-of-4). The intrinsic-information formula does; the Φ formula does not, because a single-party cut
is the weakest link.

- `hypotheses.md`: formulas, predictions, hypotheses (commit `e93cb0da`)
- `run.py`: scored run, also the CI check (`--write` saves `results/results.json`)
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-07-in-a-vote-the-weak-link-is-one-voter.md`.
