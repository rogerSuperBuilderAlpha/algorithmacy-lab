# or_best_group_size_n6

Round 2 of the size-scaling track (FS-27), extending `or_best_group_size` (#1439). Two questions:
does the floor(1/η) best-size law for OR hubs reach six parties, and does it hold for hubs that need
two votes (k = 2)?

- `hypotheses.md`: hypotheses and controls (commit `3148fbda`, before any code)
- `run.py`: scored run; `--quick` runs control C1 only (CI, under 10 s); `--jobs 2 --write` runs
  everything (about 12 min) and saves `results/results.json`
- `FINDINGS.md`: results (H1, H2, H3, H6 supported; H4, H5 refuted)
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-13-or-best-group-size-n6.md`.
