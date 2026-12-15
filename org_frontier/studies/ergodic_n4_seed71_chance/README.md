# Is seed 71's F4–F6 difference plausibly chance?

Calibration study closing the seed-71 line (#1494, #1497, #1499, #1501). Null simulation of seed-sized samples from the pooled seed units, a max-deviation statistic
that corrects for picking the outlier afterwards, a multiplicity note with Holm adjustment of the earlier headline p-values, and a leave-one-seed-out check on the
pooled results of #1482 and #1479. No node-level features are used.

**Status: RUN.** Primary max-deviation p = 0.0074 (stratified sensitivity 0.0056): NOT_CHANCE. Holm-adjusted headlines all 0.0220. Seed 71 does not drive the pooled masking.
8 of 8 hypotheses true. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `455c9987`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-seed71-chance.md`](../../../substack/experiments/2026-12-13-ergo-n4-seed71-chance.md).

## Files

- `study.py` — `--quick` (no new scoring; timing is not printed) runs the gate, 4 PyPhi spot recomputes, controls, the null simulations, the multiplicity note, the leave-one-seed-out checks and the tally.
- `results/seed71_stream.csv`, `seed89_stream.csv` (from #1469), `seed107_stream.csv` (from #1471), `seed131_stream.csv` (from #1477), copied unchanged.
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
