# five_party_weight_tie

Round 2 of the weighted hub track. Part 1: one heavy voter and four light ones, (2,1,1,1,1), at every
quota q = 1 … 6 and η ∈ {0.1, 0.2} (12 six-node cases). Part 2: the exact noise level where the
(2,1,1) hubs (q2, q3) change their weakest cut, on a nine-point grid with bisection. Same census as
`three_party_weight_sweep` (#1422) and `four_party_tie_census` (#1423).

- `hypotheses.md`: hypotheses (commit `5189d382`, first commit on the branch)
- `census.py`: census code copied from #1422/#1423, plus `census_at` (fixed state or symmetry-reduced max-φ search)
- `run.py`: scored run (`--jobs 2 --write`, about 20 min on two workers); `--quick` is the CI check (seconds)
- `results/run_output.txt`, `results/results.json`: scored run
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-13-five-party-weight-tie.md`.
