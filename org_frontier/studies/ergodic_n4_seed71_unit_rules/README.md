# Seed 71 under each unit rule

Seed 71's A share (high-F4 F6 = 0 share) and B correlation (ρ(F4, F6)), with bootstrap intervals, under fixed units and under rebuilt units, for all five seeds and for each leave-one-out set that keeps seed 71 (10 rows). Reanalysis of committed scores.
No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

**Status: RUN.** Nine rows: unit 671, A 0.3969 [0.3429, 0.4508], B −0.1436 [−0.2151, −0.0739]. Rebuilt without seed 89: unit 511, A 0.3815 [0.3234, 0.4427], B −0.1671 [−0.2575, −0.0838].
7 of 8 hypotheses true; H4 false. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `fa33802f`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-seed71-unit-rules.md`](../../../substack/experiments/2026-12-13-ergo-n4-seed71-unit-rules.md).

## Files

- `study.py` — `--quick` (reanalysis; no scoring; timing is not printed) runs the gate, spot recomputes, controls, the 10 rows, the reported difference bootstrap and the tally.
- `results/seed*_stream.csv`, `seed23_forms.csv`, `seed37_forms.csv`, `seed53_forms.csv`: copied unchanged from #1532.
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
