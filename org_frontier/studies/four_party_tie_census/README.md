# four_party_tie_census

A near-tie census of all 25 four-party weighted threshold rules (weights 1–6), at η = 0.1 and 0.2.
It follows `three_party_weight_sweep` and `weighted_hub_tie_split` (#1374).

- `hypotheses.md`: hypotheses (commit `8e2ac0d4`)
- `census.py`: shared census code
- `run.py`: full scored run (50 cases, about 5 min); `--quick` runs η = 0.1 only, for CI; `--write` saves results
- `FINDINGS.md`, `BACKLOG.md`

Plain-language post: `substack/experiments/2026-12-13-the-weakest-voters-can-break-off-together.md`.
