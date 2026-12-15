# Is any seed an outlier in the high-F4 F6 = 0 share?

Max-deviation calibration (as in #1505 and #1507) of the high-F4 (F4 ≥ 6.25) share of no-fixed-point forms, whose seed-71 gap #1501 put at +0.0842 [+0.0252, +0.1431].
Fixed units (primary), fixed units stratified by F4 (sensitivity), and rebuilt units. No node feature, function class, loop-sign or basin statistic is used.

**Status: RUN.** p = 0.0020 fixed primary, 0.0035 stratified, 0.0020 rebuilt: OUTLIER, seed 71. Secondary ρ(F4, F6) within high-F4 sets: p = 0.5649.
7 of 8 hypotheses true. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `8faa527a`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-seed-outlier-highf4.md`](../../../substack/experiments/2026-12-13-ergo-n4-seed-outlier-highf4.md).

## Files

- `study.py` — `--quick` (no new scoring; timing is not printed) runs the gate, 4 PyPhi spot recomputes, controls, the three nulls, the secondary outcome and the tally.
- `results/seed71_stream.csv`, `seed89_stream.csv` (from #1469), `seed107_stream.csv` (from #1471), `seed131_stream.csv` (from #1477), copied unchanged.
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
