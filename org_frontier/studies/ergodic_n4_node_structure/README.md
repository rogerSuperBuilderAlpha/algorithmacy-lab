# Does node-level structure carry the remaining Φ–long-cycle link?

Round 21 of the ergodicity track. No new PyPhi scoring: uses the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms). Tests the node sensitivity profile, in-degree and out-degree patterns, node bias profile and
mutual-pair membership against the remaining within-F4 partial between Φ and cycles of length ≥ 3 (+0.0536 after all loop and structure features), per seed and fixed-effects meta, with 15 noise controls as calibration.

**Status: RUN.** No node-level group takes a measurable part of the link: every drop's interval includes 0 (largest: node bias profile +0.0134 [−0.0032, +0.0301]; all node features together +0.0079 [−0.0136, +0.0295], not beyond noise).
The link REMAINS at +0.0426 [+0.0091, +0.0761]. 8 of 10 hypotheses true. See [`FINDINGS.md`](FINDINGS.md); hypotheses and predicted drops in [`hypotheses.md`](hypotheses.md), committed before code.

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-node-structure.md`](../../../substack/experiments/2026-12-13-ergo-n4-node-structure.md).

## Files

- `study.py` — `--quick` (a few minutes) runs the gate, controls and all analyses.
- `results/seed{71,89,107,131}_stream.csv` — copied unchanged from #1496; `results/analyze_output.txt` — run log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ, attractor count and basin entropy are read from the committed CSVs; only the gate (two PyPhi calls) runs. Cycle lengths, F4 and the structural features are recomputed from each spec by the deterministic transition map.
