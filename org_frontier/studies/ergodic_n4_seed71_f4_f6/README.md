# What makes seed 71 different?

Follow-up to #1494, which found ρ(F4, F6) = −0.1436 in seed 71 against −0.0457 (seed 89) and −0.0112 (seed 107). This study compares seed 71's joint F4 × F6
distribution with seeds 89 + 107 pooled ("others"), by a pre-registered leave-one-level-out and leave-one-fixed-point-count-out influence decomposition.

**Status: RUN.** G = others − seed 71 = +0.1141 [+0.0311, +0.1915] (permutation p 0.0055). Level decomposition: largest share at F4 = 7.00, +1.1561 [−6.7098, +14.1144], CONCENTRATED by rule but unstable.
Fixed-point-count decomposition: largest share at F6 = 0, +1.8666 [+0.8358, +4.6472], CONCENTRATED. 4 of 6 hypotheses true. See [`FINDINGS.md`](FINDINGS.md);
hypotheses in [`hypotheses.md`](hypotheses.md) (commit `044e54d3`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-seed71-f4-f6.md`](../../../substack/experiments/2026-12-13-ergo-n4-seed71-f4-f6.md).

## Files

- `study.py` — `--quick` (no new scoring; timing is not printed) runs the gate, 3 PyPhi spot recomputes, recomputation checks, the #1494 controls, the two decompositions with bootstrap intervals, the level profile, the permutation check and the tally.
- `results/seed71_stream.csv`, `seed89_stream.csv` (from #1469) and `seed107_stream.csv` (from #1471), copied unchanged.
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
