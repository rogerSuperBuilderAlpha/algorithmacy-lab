# Does a balanced sample settle what carries the four-node link between Φ and ways to settle?

Equal numbers of triadic and dyadic four-node forms (100 + 100, fresh seed 71; plus a pooled 201 + 201
set) for the split-only test that #1450 left `MARGIN_UNRESOLVED`, on basin entropy and attractor count.

**Status: RUN.** Verdict `N4_LINK_CONFIRMED`; entropy `SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)`; count
`SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)` on the fresh set; both `SPLIT_ONLY_N4 (DECISIVE)` on the pooled set.
H1, H2, H3, H4, H9 supported; H5, H6, H7, H8 refuted. See [`FINDINGS.md`](FINDINGS.md); hypotheses in
[`hypotheses.md`](hypotheses.md) (commit `0d4d42b5`, before code).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-balanced.md`](../../../substack/experiments/2026-12-13-ergo-n4-balanced.md).

## Files

- `study.py` — `--compute --jobs 2` scores the seed-71 stream to the 100th dyadic form; `--quick` (~9 s)
  runs the gate, 5 spot recomputes, #1450 controls and all scoring.
- `results/seed71_stream.csv` — 977 scored seed-71 forms in stream order.
- `results/seed{23,37,53}_forms.csv` — copied unchanged from #1450.
- `results/compute_output.txt`, `results/analyze_output.txt` — run logs.

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
