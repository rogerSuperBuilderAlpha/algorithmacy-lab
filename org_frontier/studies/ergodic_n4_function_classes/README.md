# Does the kind of rule each node computes carry the remaining Φ–long-cycle link?

Round 22 of the ergodicity track. No new PyPhi scoring: uses the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms). Classifies each node's truth table as constant, copy, AND-like, OR-like, XOR-like, majority-like or other
(exact definitions in `hypotheses.md`) and tests the per-form class profile against the remaining within-F4 partial between Φ and cycles of length ≥ 3 (+0.0426 after all loop, structure and node-level features), per seed and fixed-effects meta,
with six noise columns as calibration.

**Status: RUN.** The class profile removes +0.0022 [−0.0066, +0.0109] of the link (NO_EFFECT), no more than six noise columns (+0.0009); no single class count carries anything. The link REMAINS at +0.0405 [+0.0061, +0.0749]. 10 of 10 hypotheses true.
See [`FINDINGS.md`](FINDINGS.md); hypotheses and predicted drops in [`hypotheses.md`](hypotheses.md), committed before code.

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-function-classes.md`](../../../substack/experiments/2026-12-13-ergo-n4-function-classes.md).

## Files

- `study.py` — `--quick` runs the gate, controls and all analyses.
- `results/seed{71,89,107,131}_stream.csv` — copied unchanged from #1504; `results/analyze_output.txt` — run log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ, attractor count and basin entropy are read from the committed CSVs; only the gate (two PyPhi calls) runs. Cycle lengths, F4 and the structural features are recomputed from each spec by the deterministic transition map.
