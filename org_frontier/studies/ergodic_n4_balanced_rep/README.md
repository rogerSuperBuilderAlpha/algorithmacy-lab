# Does #1453's balanced result hold on fully independent data?

Independent balanced replication of #1453: 200 dyadic + 200 triadic four-node forms from seed 89,
reusing nothing from seeds 23, 37, 53 or 71.

**Status: RUN.** Verdict `N4_LINK_PARTIAL`; entropy `SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)`; count
`SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)`. #1453's pooled DECISIVE call does not replicate. H2, H3, H4 supported;
H1, H5, H6, H7, H8, H9 refuted. See [`FINDINGS.md`](FINDINGS.md); hypotheses in
[`hypotheses.md`](hypotheses.md) (commit `ae546e45`, before code).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-balanced-rep.md`](../../../substack/experiments/2026-12-13-ergo-n4-balanced-rep.md).

## Files

- `study.py` — `--compute --jobs 2` scores the seed-89 stream to the 200th dyadic form; `--quick` runs the
  gate, 4 spot recomputes, the #1453 control, scoring, and the labeled descriptive combined view.
- `results/seed89_stream.csv` — 2,310 scored seed-89 forms in stream order.
- `results/seed{23,37,53}_forms.csv`, `results/seed71_stream.csv` — copied unchanged from #1453; used only
  for exclusion, controls and the descriptive view.
- `results/compute_output.txt`, `results/analyze_output.txt` — run logs.

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
