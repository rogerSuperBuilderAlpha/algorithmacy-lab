# ergodic_n4_sorted_sensitivity — sorted-sensitivity stratifiers, old and fresh samples

Round 15 of the ergodicity track. Stratifies Φ's link to fixed points on nine coarsenings of the sorted node-sensitivity vector
(pairs of top-two/bottom-two sums, largest-and-smallest, the middle two, outer/inner sums, (third-largest, sensitive-node count),
and the count of sensitive nodes at s > 1.0 and s > 2.0), on the old 2,629-form common set (seeds 71 + 89) and on the 1,566-form
common set of the fresh seed-107 stream, to ask whether any stratifier masks consistently across samples. No new PyPhi scoring.

**Status: RUN.** No stratifier masks in both samples. Old sample: B1 (top-two sum, bottom-two sum) +0.0581 [+0.0198, +0.0935],
B3 (bottom-two sum) +0.0486 [+0.0197, +0.0771], B6 +0.0545 [+0.0154, +0.0920], B5 +0.0351 [+0.0002, +0.0693] over no strata (F4
+0.0471); fresh sample: all eleven stratifiers have lower bounds below 0 (range −0.0151 to +0.0274; F4 +0.0021 [−0.0340, +0.0405]).
Old-minus-fresh differences all include 0. 5 of 13 statements true; 12 of 13 predictions right (H6 missed). See
[`FINDINGS.md`](FINDINGS.md); hypotheses and predictions in [`hypotheses.md`](hypotheses.md) (commit `fbf7692c`, before code).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-sorted-sensitivity.md`](../../../substack/experiments/2026-12-13-ergo-n4-sorted-sensitivity.md).

## Files

- `study.py` — `--quick` runs the gate, 2 spot recomputes, the recompute-from-spec, the #1469/#1470/#1471 controls and every analysis.
- `results/seed71_stream.csv`, `results/seed89_stream.csv` — copied unchanged from #1469/#1470; `results/seed107_stream.csv` — copied unchanged from #1471.
- `results/analyze_output.txt` — run log.

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
