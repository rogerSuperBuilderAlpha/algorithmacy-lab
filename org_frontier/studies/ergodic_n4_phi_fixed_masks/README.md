# Which of F4 and F9 masks Φ's link to fixed points?

Round 12 of the ergodicity track. On the 2,629 forms of #1468's 27 (F4, F9) cells, stratifies on F4 alone and on F9
alone (≥ 30-form rule) and compares the pooled within-stratum ρ(Φ, fixed points) with no strata and with the joint
cells; secondary: adding F2, F3 or F7 to the cell definition. No new PyPhi scoring.

**Status: RUN.** `F4_ONLY`. F4 alone +0.0877 [+0.0462, +0.1292] (9 of 13 strata positive, Cochran p 0.3322); F9 alone
+0.0037 [−0.0379, +0.0452] (3 strata); none +0.0406; joint (#1468) +0.0853. Paired: F4 − none +0.0471 [+0.0209,
+0.0745]; F4 − F9 +0.0840 [+0.0498, +0.1185]; joint − F4 −0.0024 [−0.0288, +0.0257]. F2/F3/F7 add nothing. 8 of 12
statements true (H5, H8 missed the prediction). See [`FINDINGS.md`](FINDINGS.md); hypotheses and predictions in
[`hypotheses.md`](hypotheses.md) (commit `965a6f74`, before code).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-phi-fixed-masks.md`](../../../substack/experiments/2026-12-13-ergo-n4-phi-fixed-masks.md).

## Files

- `study.py` — `--quick` (~80 s) runs the gate, 2 spot recomputes, the recompute-from-spec and #1468 controls, and
  every analysis.
- `results/seed71_stream.csv`, `results/seed89_stream.csv` — copied unchanged from #1468.
- `results/analyze_output.txt` — run log (per-stratum values included).

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
