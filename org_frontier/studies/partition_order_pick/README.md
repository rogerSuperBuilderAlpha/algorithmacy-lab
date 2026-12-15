# partition_order_pick

Shuffles the order in which PyPhi's `sia` walks the partitions, to see whether the reported MIP or
whole Φ depends on it (tie-break order and the early stop at the first non-positive cut).

- `hypotheses.md`: pre-registration (first `d4166d34` on 7 Dec; re-committed unchanged as `925fc3f2`)
- `run.py`: scored run (`--write` saves `results/results.json`; `--quick` runs cases A and B, for CI)
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-13-the-order-of-the-search-can-change-the-score.md`.
