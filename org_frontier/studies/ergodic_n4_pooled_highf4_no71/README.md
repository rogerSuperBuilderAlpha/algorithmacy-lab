# The ordinary high-F4 no-fixed-point share, without seed 71

Pooled estimate, with a bootstrap interval, of the high-F4 (F4 ≥ 6.25) share of F6 = 0 forms over seeds 89, 107, 131 and 137, and seed 71's departure from it. Reanalysis of the committed scores of #1519.
No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

**Status: RUN.** q_o = 0.3070 [0.2902, 0.3235]; seed 71 0.3969 [0.3471, 0.4520]; G = +0.0899 [+0.0382, +0.1455]; ordinary seeds homogeneous (p 0.4751).
8 of 8 hypotheses true. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `33ea0cf0`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-pooled-highf4-no71.md`](../../../substack/experiments/2026-12-13-ergo-n4-pooled-highf4-no71.md).

## Files

- `study.py` — `--quick` (reanalysis; no scoring; timing is not printed) runs the gate, spot recomputes, controls, the pooled estimate, heterogeneity and the tally.
- `results/seed*_stream.csv`, `seed23_forms.csv`, `seed37_forms.csv`, `seed53_forms.csv`: copied unchanged from #1519.
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
