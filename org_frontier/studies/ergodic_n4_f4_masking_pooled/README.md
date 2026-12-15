# Do the F4 masking estimates of #1469 and #1471 differ by more than chance?

Follow-up to #1474 (which found the F4 levels differ no more than chance). #1469 found that holding F4 fixed raises Φ's link to fixed points
by +0.0471; #1471 found +0.0021. This study tests their difference, and pools the 4,195 common-set forms with a sample term.

**Status: RUN.** D = Δ_OLD − Δ_FRESH = +0.0450 [−0.0015, +0.0907] NOT_DISTINGUISHABLE (permutation p 0.0375: borderline). Pooled Δ with a sample term
+0.0393 [+0.0162, +0.0627] MASKING; seed-term variant +0.0304 [+0.0062, +0.0543] MASKING. 7 of 8 hypotheses true. See [`FINDINGS.md`](FINDINGS.md);
hypotheses in [`hypotheses.md`](hypotheses.md) (commit `7806ee7d`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-f4-masking-pooled.md`](../../../substack/experiments/2026-12-13-ergo-n4-f4-masking-pooled.md).

## Files

- `study.py` — `--quick` (~60 s, no new scoring) runs the gate, 3 PyPhi spot recomputes, recomputation checks, the #1469 and #1471 controls (points and
  intervals), the difference, pooled and seed-term estimates, the permutation check and the tally.
- `results/seed71_stream.csv`, `seed89_stream.csv` (copied unchanged from #1469) and `seed107_stream.csv` (from #1471).
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
