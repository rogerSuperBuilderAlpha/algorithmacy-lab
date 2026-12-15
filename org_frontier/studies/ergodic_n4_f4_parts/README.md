# Which part of F4 (net sensitivity) masks Φ's link to fixed points?

Round 13 of the ergodicity track. Splits F4 into its parts (max, min, second- and third-largest node sensitivity, number of
sensitive nodes, range, number of essential edges, and the full sorted vector), uses each as the sole stratifier on #1469's
2,629-form common set (≥ 30-form rule), and compares with no strata and with F4-alone. Secondary: F4-alone vs the joint
(F4, F9) cells for attractor count, cycles and mean cycle length. No new PyPhi scoring.

**Status: RUN.** F4-alone +0.0877 vs none +0.0406. Closest parts: third-largest node sensitivity +0.0779 [+0.0335, +0.1218]
(gain 78%, `REPRODUCES`) and number of sensitive nodes +0.0700 [+0.0286, +0.1124] (62%, `REPRODUCES`); max, min, second-largest,
range and essential edges `NOT_MASKING`. Joint cells vs F4-alone: K −0.0039, C1 +0.0038, C3 −0.0055 (all include 0). 8 of 11
statements true (H2 missed). See [`FINDINGS.md`](FINDINGS.md); hypotheses and predictions in [`hypotheses.md`](hypotheses.md)
(commit `701b863a`, before code).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-f4-parts.md`](../../../substack/experiments/2026-12-13-ergo-n4-f4-parts.md).

## Files

- `study.py` — `--quick` (~110 s) runs the gate, 2 spot recomputes, the recompute-from-spec, #1467 and #1469 controls, and
  every analysis.
- `results/seed71_stream.csv`, `results/seed89_stream.csv` — copied unchanged from #1469.
- `results/analyze_output.txt` — run log.

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
