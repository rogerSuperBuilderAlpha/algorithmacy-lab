# How much does Φ add inside the triadic group, and what share does the split carry?

Round 5 of the ergodicity track. Pools every already-scored triadic four-node form from the seed-71 and
seed-89 streams (2,987) to pin down the within-triadic link, and puts an interval on the split's share
ρ(indicator, M) / ρ(Φ, M) on the balanced 300 + 300 set. No new PyPhi scoring.

**Status: RUN.** `WEAK_LADDER_N4_PINNED` on entropy and on count; share `BAR_UNRESOLVED` on both. All 10
hypotheses supported. See [`FINDINGS.md`](FINDINGS.md); hypotheses with predicted values in
[`hypotheses.md`](hypotheses.md) (commit `4dbd1032`, before code).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-triadic-pool.md`](../../../substack/experiments/2026-12-13-ergo-n4-triadic-pool.md).

## Files

- `study.py` — `--quick` (~14 s) runs the gate, 4 spot recomputes, #1458 controls and all scoring.
- `results/seed71_stream.csv`, `results/seed89_stream.csv` — copied unchanged from #1453 / #1458.
- `results/analyze_output.txt` — run log.

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
