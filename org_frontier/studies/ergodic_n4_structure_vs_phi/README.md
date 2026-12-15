# Does a simple structural feature explain the within-triadic link better than Φ?

Round 6 of the ergodicity track. Within the 2,987 pooled triadic four-node forms, compares Φ's rank with five
rule-level features (constant nodes, canalizing nodes, bias, net sensitivity, essential edges) as predictors
of basin entropy and attractor count, and reports the partial ρ of Φ once the best feature is held fixed.
Fixed-point count is a mechanical benchmark only. No new PyPhi scoring.

**Status: RUN.** Both measures `TIE_UNRESOLVED` / `PHI_ADDS_BEYOND_FEATURE`. H3–H9 supported; H1, H2 refuted.
See [`FINDINGS.md`](FINDINGS.md); hypotheses, features and predictions in [`hypotheses.md`](hypotheses.md)
(commit `52fb7615`, before code).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-structure-vs-phi.md`](../../../substack/experiments/2026-12-13-ergo-n4-structure-vs-phi.md).

## Files

- `study.py` — `--quick` (~9 s) runs the gate, 2 spot recomputes, the recompute-from-spec control, the
  #1459 control, and all scoring.
- `results/seed71_stream.csv`, `results/seed89_stream.csv` — copied unchanged from #1459.
- `results/analyze_output.txt` — run log.

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
