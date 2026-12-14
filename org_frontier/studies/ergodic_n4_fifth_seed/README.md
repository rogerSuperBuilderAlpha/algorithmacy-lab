# Is seed 71 still an outlier with a fifth fresh seed?

Seed 137 scored to 1,500 triadic forms (1,644 rows). Then the max-deviation calibration of #1505, #1509 and #1514 repeated with five seeds: high-F4 (F4 ≥ 6.25) share of F6 = 0 forms (outcome A) and whole-range ρ(F4, F6) (outcome B).
Fixed units (primary), fixed units stratified by F4 (sensitivity), and rebuilt units. No node feature, function class, loop-sign or basin statistic is used.

**Status: RUN.** A: p = 0.0013 / 0.0011 / 0.0020; B: p = 0.0090 / 0.0068 / 0.0089; all OUTLIER, seed 71. Seed 137: LIKE_OTHERS on both outcomes.
10 of 10 hypotheses true. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `1a15c698`, before scoring and before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-fifth-seed.md`](../../../substack/experiments/2026-12-13-ergo-n4-fifth-seed.md).

## Files

- `study.py` — `--quick` (reanalysis of the committed scores; no scoring; timing is not printed) runs the gate, 5 PyPhi spot recomputes, controls, the three nulls for both outcomes and the tally. `--compute --jobs 2` scores seed 137 (already done; resumes from `results/seed137_stream.csv`).
- `results/seed71_stream.csv`, `seed89_stream.csv`, `seed107_stream.csv`, `seed131_stream.csv`, `seed23_forms.csv`, `seed37_forms.csv`, `seed53_forms.csv`: copied unchanged from #1514. `results/seed137_stream.csv`: new.
- `results/analyze_output.txt` — `--quick` log. `results/compute_output.txt` — scoring log (includes timing).

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
