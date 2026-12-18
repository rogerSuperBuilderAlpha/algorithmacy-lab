# Leave one seed out: does #1519's outlier result depend on seed 71?

Each of the five seeds (71, 89, 107, 131, 137) is left out in turn, and the fixed-unit max-deviation calibration of #1519 is redone on the other four, for outcome A (high-F4 F6 = 0 share) and outcome B (whole-range ρ(F4, F6)), primary and stratified by F4. Reanalysis of committed scores.
No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

**Status: RUN.** Without seed 71: A p = 0.3347, B p = 0.3006, NO_OUTLIER. Without any other seed: OUTLIER on both outcomes (A p 0.0006–0.0029, B p 0.0028–0.0168), seed 71 largest deviation.
8 of 8 hypotheses true. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `0eb27d4b`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-leave-one-seed-out.md`](../../../substack/experiments/2026-12-13-ergo-n4-leave-one-seed-out.md).

## Files

- `study.py` — `--quick` (reanalysis; no scoring; timing is not printed) runs the gate, spot recomputes, controls, the five leave-one-out calibrations and the tally.
- `results/seed*_stream.csv`, `seed23_forms.csv`, `seed37_forms.csv`, `seed53_forms.csv`: copied unchanged from #1522.
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
