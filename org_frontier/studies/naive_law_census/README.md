# naive_law_census

Runs the naive weighted ratio law (#1397) on all 18 distinct weighted threshold rules on 3–4 parties
(weights 1–3) that are neither OR nor AND. It fails in 5, two more than predicted.

- `hypotheses.md`: hypotheses (commit `3cecb75f`)
- `census.py`: rule enumeration; `naive.py`: the naive law
- `run.py`: scored run, also the CI check (about 20 s; `--write` saves `results/results.json`)
- `FINDINGS.md`: results, including a scorer correction
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-07-five-votes-break-the-formula.md`.
