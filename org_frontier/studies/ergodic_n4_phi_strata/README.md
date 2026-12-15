# Does net sensitivity's link to cycles survive holding Φ fixed?

Round 9 of the ergodicity track. Within the 2,987 pooled triadic four-node forms, groups forms that share one
exact Φ value (levels with at least 100 forms: 8 levels, 2,543 forms) and tests whether F4 net sensitivity
still predicts the number of cycles, mean cycle length and attractor count inside those groups; and the reverse,
whether Φ tracks the same three inside groups sharing one exact F4 (10 levels, 2,646 forms). No new PyPhi
scoring.

**Status: RUN.** (A) F4 inside Φ levels: cycles `SURVIVES` (pooled ρ +0.1652), count `SURVIVES` (+0.0706), mean
cycle length `ABSORBED` (−0.0083). (B) Φ inside F4 levels: cycles `ABSORBED` (+0.0380 [−0.0022, +0.0810]), count
`SURVIVES` (+0.1003), mean cycle length `SURVIVES` (+0.0658). 9 of 10 hypotheses supported (H7 refuted). See
[`FINDINGS.md`](FINDINGS.md); hypotheses and predictions in [`hypotheses.md`](hypotheses.md) (commit `b9d0c3ce`,
before code).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-phi-strata.md`](../../../substack/experiments/2026-12-13-ergo-n4-phi-strata.md).

## Files

- `study.py` — `--quick` (~24 s) runs the gate, 2 spot recomputes, the recompute-from-spec and #1464 controls,
  and the stratified analysis.
- `results/seed71_stream.csv`, `results/seed89_stream.csv` — copied unchanged from #1464.
- `results/analyze_output.txt` — run log.

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
