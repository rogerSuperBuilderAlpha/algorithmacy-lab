# symmetric_hub_near_ties

Scores every partition of the symmetric OR and AND hubs used as baselines in today's PRs, to see
whether the reported whole Φ is a tie pick and how large the tie spread is.

- `hypotheses.md`: pre-registration (commit `a4477de8`)
- `run.py`: scored run (`--write` saves `results/results.json`; `--quick` runs the three-party cases only, for CI)
- `posthoc.py`: post hoc look at the float values and at why `sia.ties` has length 1
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-07-the-score-picks-the-biggest-tie.md`.
