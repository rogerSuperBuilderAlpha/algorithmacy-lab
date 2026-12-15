# What does Φ carry about attractor count and cycle length beyond F4 and F9?

Round 10 of the ergodicity track. Within the 2,987 pooled triadic four-node forms, groups forms into cells that
share one exact F4 (net sensitivity) value and one exact F9 (negative mutual pairs) value (27 cells with at
least 30 forms, 2,629 forms) and tests Φ against attractor count and mean cycle length inside the cells; the
secondary target splits cycles into period-2 and length ≥ 3. No new PyPhi scoring.

**Status: RUN.** Attractor count `SURVIVES` (pooled within-cell ρ +0.1070 [+0.0616, +0.1543], 19 of 27 cells positive,
Cochran p 0.1924). Mean cycle length `ABSORBED` (+0.0500 [−0.0015, +0.1027]). Secondary: cycles of length ≥ 3
`SHRINKS` (+0.0577 [+0.0112, +0.1027]), period-2 `ABSORBED` (−0.0119); paired difference includes 0. 9 of 11
statements true (H3 false, H11 false as predicted). See [`FINDINGS.md`](FINDINGS.md); hypotheses and predictions in
[`hypotheses.md`](hypotheses.md) (commit `9d19bf27`, before code).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-phi-cells.md`](../../../substack/experiments/2026-12-13-ergo-n4-phi-cells.md).

## Files

- `study.py` — `--quick` (~30 s) runs the gate, 2 spot recomputes, the recompute-from-spec, #1464 and #1466
  controls, and the cell analysis.
- `results/seed71_stream.csv`, `results/seed89_stream.csv` — copied unchanged from #1466.
- `results/analyze_output.txt` — run log (per-cell values at the end).

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
