# Is seed 71 still an outlier once seed 131 is complete?

Seed 131 scored to its 1,500-triadic-form target (545 new forms, 1,080 earlier rows resumed, not rescored). Then the max-deviation calibration of #1505 and #1509 repeated with four seeds: high-F4 (F4 ≥ 6.25) share of F6 = 0 forms (outcome A) and whole-range ρ(F4, F6) (outcome B).
Fixed units (primary), fixed units stratified by F4 (sensitivity), and rebuilt units. No node feature, function class, loop-sign or basin statistic is used.

**Status: RUN.** A: p = 0.0029 / 0.0025 / 0.0027; B: p = 0.0134 / 0.0153 / 0.0173; all OUTLIER, seed 71. Seed 131: A LIKE_OTHERS, B INDETERMINATE.
10 of 10 hypotheses true. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `7db0d8ec`, before scoring and before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-seed131-complete.md`](../../../substack/experiments/2026-12-13-ergo-n4-seed131-complete.md).

## Files

- `study.py` — `--quick` (reanalysis of the committed scores; no scoring; timing is not printed) runs the gate, 4 PyPhi spot recomputes, controls, the three nulls for both outcomes and the tally. `--compute --jobs 2` resumes seed-131 scoring (already done).
- `results/seed71_stream.csv`, `seed89_stream.csv`, `seed107_stream.csv`: copied unchanged. `results/seed131_stream.csv`: the 1,080 #1477 rows plus 545 new rows. `results/seed131_partial_1477.csv`: the #1477 file, unchanged. `seed23_forms.csv`, `seed37_forms.csv`, `seed53_forms.csv`: earlier seeds, for duplicate checks.
- `results/analyze_output.txt` — `--quick` log. `results/compute_output.txt` — scoring log (includes timing and load pauses).

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
