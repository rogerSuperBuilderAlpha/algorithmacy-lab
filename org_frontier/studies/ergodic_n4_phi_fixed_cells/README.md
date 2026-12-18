# Does Φ's surviving link to attractor count sit with fixed points?

Round 11 of the ergodicity track. Inside the 27 (F4, F9) cells with at least 30 forms from #1467 (2,629 of the
2,987 pooled triadic four-node forms), tests Φ against the number of fixed points (which equals attractor count
minus cycles exactly), with a paired comparison against the within-cell cycles result and within-cell partial
correlations of Φ with attractor count. No new PyPhi scoring.

**Status: RUN.** Fixed points `SURVIVES`: pooled within-cell ρ +0.0853 [+0.0421, +0.1294], 21 of 27 cells positive,
Cochran p 0.4378; the raw link on the same forms is +0.0406 (paired rise +0.0448 [+0.0126, +0.0762]). Fixed points
minus cycles: +0.0465 [−0.0264, +0.1169]. Partial ρ(Φ, count | cycles) +0.1000; | fixed points +0.0656. 7 of 7
hypotheses as predicted (H6 false as predicted). See [`FINDINGS.md`](FINDINGS.md); hypotheses and predictions in
[`hypotheses.md`](hypotheses.md) (commit `90fa953f`, before code).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-phi-fixed-cells.md`](../../../substack/experiments/2026-12-13-ergo-n4-phi-fixed-cells.md).

## Files

- `study.py` — `--quick` (~20 s) runs the gate, 2 spot recomputes, the recompute-from-spec and #1467 controls, and
  the cell analysis.
- `results/seed71_stream.csv`, `results/seed89_stream.csv` — copied unchanged from #1467.
- `results/analyze_output.txt` — run log (per-cell values at the end).

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
