# three_party_weight_sweep

Every three-party weighted threshold rule (weights 1–3, all quotas: 60 pairs, 8 rules) at five noise
levels. This is a near-tie census, run the same way as `weighted_hub_tie_split` (#1374).

- `hypotheses.md`: hypotheses (commit `e4db77bf`)
- `census.py`: shared census code (max-φ state, every partition scored)
- `run.py`: scored run, also the CI check (about 3 min); `--write` saves `results/results.json`
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-13-heavy-noise-changes-the-weak-link.md`.
