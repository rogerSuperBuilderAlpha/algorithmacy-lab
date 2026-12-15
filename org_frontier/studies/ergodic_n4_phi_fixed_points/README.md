# Does Φ predict a form's number of fixed points, and do fixed points mediate Φ's link?

Round 7 of the ergodicity track. Within the 2,987 pooled triadic four-node forms: (1) compares Φ's rank with
rule-level features (F2–F4 plus richer features F7–F10 on feedback structure) as predictors of the number of
fixed points; (2) tests whether fixed points mediate Φ's link to attractor count and basin entropy via
partial ρ. No new PyPhi scoring.

**Status: RUN.** Primary features `TIE_UNRESOLVED`; extended set `FEATURES_BEAT_PHI` (negative two-way
feedback pairs); count and entropy `NO_MEDIATION` (the partial link to count is stronger than the raw link).
H2, H3, H4, H5, H8, H10 supported; H1, H6, H7, H9 refuted. See [`FINDINGS.md`](FINDINGS.md); hypotheses,
features and predictions in [`hypotheses.md`](hypotheses.md) (commit `4c0841ec`, before code).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-phi-fixed-points.md`](../../../substack/experiments/2026-12-13-ergo-n4-phi-fixed-points.md).

## Files

- `study.py` — `--quick` (~8 s) runs the gate, 2 spot recomputes, the recompute-from-spec control, the #1461
  control, and all scoring.
- `results/seed71_stream.csv`, `results/seed89_stream.csv` — copied unchanged from #1461.
- `results/analyze_output.txt` — run log.

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
