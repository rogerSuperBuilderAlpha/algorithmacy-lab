# Do pair types or signed edge counts explain seed 71's no-fixed-point pattern?

Follow-up to #1499. Compares F9, the mutual-pair-type counts (PP, MM, SAME, mixed), and signed edge counts (EPOS, ENEG, EZERO) for forms with F4 ≥ 6.25 between seed 71 and seeds 89 + 107,
with pre-registered forward and reverse re-weighting counterfactuals and a held-fixed check. No node sensitivities are used.

**Status: RUN.** Gap_hi = +0.0842 [+0.0252, +0.1431]. No feature explains it: largest forward explained share F9 +0.1833 [+0.0284, +0.6437] (NO); reverse +0.1428 [+0.0411, +0.4640] (NO).
Held-fixed on F9: +0.0696 [+0.0099, +0.1275]. 6 of 8 hypotheses true. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `fe40c202`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-seed71-pair-types.md`](../../../substack/experiments/2026-12-13-ergo-n4-seed71-pair-types.md).

## Files

- `study.py` — `--quick` (no new scoring; timing is not printed) runs the gate, 3 PyPhi spot recomputes, recomputation checks, the #1494–#1499 controls, feature means, forward and reverse counterfactuals, the held-fixed check and the tally.
- `results/seed71_stream.csv`, `seed89_stream.csv` (from #1469) and `seed107_stream.csv` (from #1471), copied unchanged.
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
