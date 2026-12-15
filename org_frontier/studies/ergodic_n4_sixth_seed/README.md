# Is seed 71 still an outlier with a sixth fresh seed?

Seed 139 scored to 1,500 triadic forms (1,669 rows). Then the max-deviation calibration of #1505, #1509, #1519 and #1527 repeated with six seeds and again without seed 71: high-F4 (F4 ≥ 6.25) share of F6 = 0 forms (outcome A) and whole-range ρ(F4, F6) (outcome B).
Fixed units (primary), fixed units stratified by F4 (sensitivity), and rebuilt units. No node feature, function class, loop-sign or basin statistic is used.

**Status: RUN.** Six seeds, A: p = 0.0008 / 0.0010 / 0.0013; B: p = 0.0061 / 0.0050 / 0.0064; all OUTLIER, seed 71. Without seed 71: A p = 0.5519 / 0.5561 / 0.6284; B p = 0.3324 / 0.3297 / 0.3953; all NO_OUTLIER. Seed 139: LIKE_OTHERS on both outcomes.
13 of 13 hypotheses true. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `b98fd012`, before scoring and before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-sixth-seed.md`](../../../substack/experiments/2026-12-13-ergo-n4-sixth-seed.md).

## Files

- `study.py` — `--quick` (reanalysis of the committed scores; no scoring; timing is not printed; about 9 to 10 minutes) runs the gate, 6 PyPhi spot recomputes, controls, the three nulls for both outcomes on both sets and the tally. `--compute --jobs 2` scores seed 139 (already done; resumes from `results/seed139_stream.csv`).
- `results/seed71_stream.csv`, `seed89_stream.csv`, `seed107_stream.csv`, `seed131_stream.csv`, `seed137_stream.csv`, `seed23_forms.csv`, `seed37_forms.csv`, `seed53_forms.csv`: copied unchanged from #1536. `results/seed139_stream.csv`: new.
- `results/analyze_output.txt` — `--quick` log. `results/compute_output.txt` — scoring log (includes timing).

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
