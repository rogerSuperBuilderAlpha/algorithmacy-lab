# Seed 71's gap to the other seeds, with a direct interval

Direct bootstrap intervals for G_A (seed 71's high-F4 F6 = 0 share minus the pooled share of the other seeds in the same set) and G_B (pooled ρ(F4, F6) of the other seeds minus seed 71's ρ), under fixed and rebuilt units, for all five seeds and each leave-one-out set that keeps seed 71. Reanalysis of committed scores.
No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

**Status: RUN.** All 10 rows GAP on both outcomes. Rebuilt units, seed 89 left out: G_A +0.0791 [+0.0187, +0.1439], G_B +0.1409 [+0.0523, +0.2254].
7 of 8 hypotheses true; H8 false. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `85e04f3a`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-seed71-direct-gap.md`](../../../substack/experiments/2026-12-13-ergo-n4-seed71-direct-gap.md).

## Files

- `study.py` — `--quick` (reanalysis; no scoring; timing is not printed) runs the gate, spot recomputes, controls, the 10 rows and the tally.
- `results/seed*_stream.csv`, `seed23_forms.csv`, `seed37_forms.csv`, `seed53_forms.csv`: copied unchanged from #1535.
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
