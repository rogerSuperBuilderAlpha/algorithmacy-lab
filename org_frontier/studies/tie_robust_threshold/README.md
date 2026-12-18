# tie_robust_threshold

Checks that the tie-robust reporting rule R from `tie_robust_phi` (#1401) agrees with PyPhi on the
intermediate-threshold hubs, where #1373 found no tie inflation.

- `hypotheses.md`: pre-registration (commit `6e51b062`)
- `run.py`: scored run (`--write` saves `results/results.json`; `--quick` runs 2-of-3 only, for CI)
- `FINDINGS.md`, `BACKLOG.md`

Plain-language post: `substack/experiments/2026-12-13-the-tie-safe-score-changes-nothing-where-there-is-no-inflation.md`.
