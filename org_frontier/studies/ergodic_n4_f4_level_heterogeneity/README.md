# Why does Φ's link to fixed points differ between F4 levels?

Round 15 of the ergodicity track. #1469 found the link between Φ and fixed points running from −0.076 to +0.181 across F4 levels;
#1471 found the F4 masking did not replicate. This study asks what separates the levels, with pre-registered candidate explanations
(spread of Φ, cycles vs fixed points, F9 share, third-largest node sensitivity, range restriction, the F4 level) tested by a
level-by-level meta-regression over 25 pooled levels of seeds 71/89/107, with an old-vs-fresh check.

**Status: RUN.** Heterogeneity across all 25 levels: Cochran Q 25.2819 on 24 df, p 0.3906 (noise-compatible); permutation p 0.8056.
All six moderators NOT_SUPPORTED (pooled slopes between −0.0048 and +0.0242 per SD, every interval spans 0). Fresh − old +0.0140
[−0.0489, +0.0779]. 5 of 11 hypotheses true; prediction matched on 11 of 11. See [`FINDINGS.md`](FINDINGS.md); hypotheses in
[`hypotheses.md`](hypotheses.md) (commit `2baef2b7`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-f4-level-heterogeneity.md`](../../../substack/experiments/2026-12-13-ergo-n4-f4-level-heterogeneity.md).

## Files

- `study.py` — `--quick` (~40 s, no new scoring) runs the gate, 3 PyPhi spot recomputes, recomputation checks, the #1469 and #1471
  controls, the heterogeneity tests, the six meta-regressions with 2,000-resample stratified bootstraps, the seed-level secondary and the tally.
- `results/seed71_stream.csv`, `seed89_stream.csv` (copied unchanged from #1469) and `seed107_stream.csv` (from #1471).
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
