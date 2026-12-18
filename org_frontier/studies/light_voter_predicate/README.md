# light_voter_predicate

Tests a written-down predicate for where the naive weighted ratio law (#1397) fails, on all 48 distinct
five-party weighted threshold rules with weights 1–3. The predicate caught all 8 rules it flagged, with
the predicted cut, but missed 4 more that also fail (36 of the 40 unflagged rules match).

- `hypotheses.md`: hypotheses, predicate and census (commit `2a2988c6`)
- `census.py`: the 48-rule census and the predicate (no PyPhi)
- `naive.py`: the naive law (copy from #1397)
- `run.py`: scored run (about 40 min for all 96 scores); `--quick` is the CI check (seconds)
- `results/eta0.1.log`, `results/eta0.2.log`: scored output; `results/summarize.py` builds `results/results.json`
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-13-light-voter-predicate.md`.
