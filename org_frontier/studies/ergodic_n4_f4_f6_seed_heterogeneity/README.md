# Does ρ(F4, F6) really differ across seeds?

Follow-up to #1485, which traced seed 107's small F4 masking to ρ(F4, F6) = −0.011 there, against −0.144 (seed 71) and −0.046 (seed 89). This study tests
heterogeneity across the three seeds (Cochran Q), permutes the seed label within F4 level, and checks whether the mix of F4 levels explains the differences.
Seed 131's partial sample is a descriptive check.

**Status: RUN.** Cochran Q 7.8903 on df 2, p 0.0193 (HETEROGENEOUS); permutation p 0.0155 (DIFFER); mix V_mix +0.0010 [−0.0079, +0.0096] (MIX_CONTRIBUTES, i.e. the mix explains almost nothing).
Seed 71 differs from seed 89 (−0.0979 [−0.1843, −0.0135]) and seed 107 (−0.1325 [−0.2186, −0.0456]); seeds 89 and 107 do not (−0.0346 [−0.1063, +0.0339]).
4 of 7 hypotheses true. See [`FINDINGS.md`](FINDINGS.md) (including a disclosed correction of the mix statistic); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `120a2bad`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-f4-f6-seed-heterogeneity.md`](../../../substack/experiments/2026-12-13-ergo-n4-f4-f6-seed-heterogeneity.md).

## Files

- `study.py` — `--quick` (no new scoring; timing is not printed) runs the gate, 4 PyPhi spot recomputes, recomputation checks, the #1485 controls, the heterogeneity, permutation and mix tests, seed 131 and the tally.
- `results/seed71_stream.csv`, `seed89_stream.csv` (from #1469), `seed107_stream.csv` (from #1471), `seed131_stream.csv` (from #1477), copied unchanged.
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
