# The no-fixed-point forms in seed 71

Follow-up to #1497, which found seed 71's ρ(F4, F6) difference sits with its forms that have no fixed point (F6 = 0). This study compares, within F4 levels,
the share of F6 = 0 forms and their F4 distribution in seed 71 against seeds 89 + 107, with pre-registered re-weighting counterfactuals (prevalence, profile of the
F6 = 0 forms, profile of the F6 > 0 forms) and an exact level decomposition through level contributions to the rank covariance.

**Status: RUN.** G = +0.1141 [+0.0311, +0.1915]. Overall share of F6 = 0: seed 71 0.3189 vs others 0.2927 (+0.0262 [−0.0123, +0.0645]); higher in seed 71 at high F4 (F4 = 7.00: 0.5000 vs 0.3496).
C1 prevalence explained share +1.0312 [+0.6377, +1.9652] EXPLAINS; C2 +0.6565 [+0.2217, +1.3908] PARTIAL; C3 +0.3343 [−0.0050, +0.9364] PARTIAL; C4 +2.0639 EXPLAINS.
Exact decomposition: F6 = 0 part share of G +0.9689. 7 of 8 hypotheses true. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `4aff2c38`, before code);
next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-seed71-no-fixed-points.md`](../../../substack/experiments/2026-12-13-ergo-n4-seed71-no-fixed-points.md).

## Files

- `study.py` — `--quick` (no new scoring; timing is not printed) runs the gate, 3 PyPhi spot recomputes, recomputation checks, the #1494 / #1497 controls, the shares, profiles, counterfactuals, exact decomposition and the tally.
- `results/seed71_stream.csv`, `seed89_stream.csv` (from #1469) and `seed107_stream.csv` (from #1471), copied unchanged.
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
