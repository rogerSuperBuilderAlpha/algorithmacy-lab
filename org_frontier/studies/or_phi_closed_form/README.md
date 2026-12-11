# or_phi_closed_form

A closed form for the all-off Φ of symmetric OR hubs on both sides of the flip point. It is tested
on 13 new (n, η) points against exact PyPhi, and it explains the 1/(n + 1) tie rule from #1380.

- `hypotheses.md`: formula, predictions, hypotheses (commit `a044d1c4`)
- `run.py`: scored run, also the CI check (slow: about 9 min; `--write` saves `results/results.json`)
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-07-the-whole-score-in-one-line.md`.
