# Low-F4 outlier calibration and rebuilt-unit robustness of #1505

Combines two backlog items of #1505: the same max-deviation calibration on the low-F4 side (F4 ≤ 5.75), asking whether any seed is an outlier there,
and a robustness check that rebuilds the seed-unit rule inside each null split. No node-level, loop-sign or basin statistic is used.

**Status: RUN.** Low-F4 max-deviation p = 0.0986 (stratified 0.1053): NO_OUTLIER. Rebuilt-unit p = 0.0073 vs #1505's 0.0074: NOT_CHANCE stands.
8 of 8 hypotheses true. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `1885741d`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-seed-outlier-lowf4-rebuilt-units.md`](../../../substack/experiments/2026-12-13-ergo-n4-seed-outlier-lowf4-rebuilt-units.md).

## Files

- `study.py` — `--quick` (no new scoring; timing is not printed) runs the gate, 4 PyPhi spot recomputes, controls, the low-F4 calibration, the rebuilt-unit nulls and the tally.
- `results/seed71_stream.csv`, `seed89_stream.csv` (from #1469), `seed107_stream.csv` (from #1471), `seed131_stream.csv` (from #1477), copied unchanged.
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
