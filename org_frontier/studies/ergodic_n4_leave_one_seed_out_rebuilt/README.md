# Leave one seed out with rebuilt units

Rebuilt-unit version of #1527's leave-one-seed-out check: each of the five seeds (71, 89, 107, 131, 137) is left out in turn, the units are rebuilt for the other four seeds, and the rebuilt-unit max-deviation null is run for outcome A (high-F4 F6 = 0 share) and outcome B (whole-range ρ(F4, F6)). Reanalysis of committed scores.
No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

**Status: RUN.** Without seed 71: A p = 0.4244, B p = 0.3541, NO_OUTLIER. Without any other seed: OUTLIER on both outcomes (A p 0.0012–0.0067, B p 0.0026–0.0220), seed 71 largest deviation.
6 of 8 hypotheses true; H7 and H8 false (p without seed 71 moves by more than 0.05, calls unchanged). See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `7346eb29`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-leave-one-seed-out-rebuilt.md`](../../../substack/experiments/2026-12-13-ergo-n4-leave-one-seed-out-rebuilt.md).

## Files

- `study.py` — `--quick` (reanalysis; no scoring; timing is not printed) runs the gate, spot recomputes, controls, the five rebuilt leave-one-out calibrations and the tally.
- `results/seed*_stream.csv`, `seed23_forms.csv`, `seed37_forms.csv`, `seed53_forms.csv`: copied unchanged from #1527.
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
