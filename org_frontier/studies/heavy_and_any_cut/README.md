# heavy_and_any_cut

Tests whether #1397's failure of the naive weighted ratio law is tied to "heavy AND any light" rules.
It is: two more such rules fail the same way, with a cut that isolates every light voter, while a
"heavy AND two lights" rule follows the law.

- `hypotheses.md`: hypotheses (commit `44437138`)
- `naive.py`: the naive law (copy from #1397)
- `run.py`: scored run, also the CI check (about 30 s; `--write` saves `results/results.json`)
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-07-when-any-helper-will-do.md`.
