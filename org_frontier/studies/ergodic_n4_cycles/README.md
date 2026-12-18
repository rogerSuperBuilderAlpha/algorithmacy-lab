# Does Φ's link to attractor count come from cycles?

Round 8 of the ergodicity track. Splits each of the 2,987 pooled triadic four-node forms' attractors into
fixed points and cycles (length ≥ 2); tests Φ against cycle count, cycle entropy share and mean cycle length;
tests whether controlling for cycle count removes Φ's link to attractor count and basin entropy; and compares
Φ with F9 and new longer feedback-loop features (negative 3- and 4-loops, all negative loops, positive loops)
as predictors of cycles. Follow-up: do longer loops predict fixed points better than F9? No new PyPhi scoring.

**Status: RUN.** `LINK_PARTLY_FROM_CYCLES` (count), full absorption for entropy; C1: FB `TIE_UNRESOLVED`, E
`FEATURES_BEAT_PHI` (net sensitivity); C2, C3 `FEATURES_BEAT_PHI`. H1, H2, H3, H5, H6, H8, H10, H11 supported;
H4, H7, H9 refuted. See [`FINDINGS.md`](FINDINGS.md); hypotheses and predictions in
[`hypotheses.md`](hypotheses.md) (commit `b540523b`, before code).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-cycles.md`](../../../substack/experiments/2026-12-13-ergo-n4-cycles.md).

## Files

- `study.py` — `--quick` (~17 s) runs the gate, 2 spot recomputes, the recompute-from-spec and #1463 controls,
  and all scoring.
- `results/seed71_stream.csv`, `results/seed89_stream.csv` — copied unchanged from #1463.
- `results/analyze_output.txt` — run log.

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
