# Does the full NPN class of each node's rule carry the remaining Φ–long-cycle link?

Round 23 of the ergodicity track. No new PyPhi scoring: uses the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms). Splits each node's rule into its NPN class (equal up to permuting inputs, negating inputs and negating the output,
taken over the node's essential inputs) and tests the per-form NPN profile against the remaining within-F4 partial between Φ and cycles of length ≥ 3 (+0.0405 after the coarse class profile of #1508), per seed and fixed-effects meta,
with twelve noise columns as calibration.

**Status: RUN.** The NPN profile changes the link by −0.0060 [−0.0206, +0.0086] (NO_EFFECT), and no single OTHER class carries anything. The link REMAINS at +0.0458 [+0.0087, +0.0828]. 6 of 6 hypotheses true.
See [`FINDINGS.md`](FINDINGS.md); hypotheses and predicted drops in [`hypotheses.md`](hypotheses.md), committed before code.

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-npn-classes.md`](../../../substack/experiments/2026-12-13-ergo-n4-npn-classes.md).

## Files

- `study.py` — `--quick` runs the gate, controls and all analyses.
- `results/seed{71,89,107,131}_stream.csv` — copied unchanged from #1508; `results/analyze_output.txt` — run log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ, attractor count and basin entropy are read from the committed CSVs; only the gate (two PyPhi calls) runs. Cycle lengths, F4 and the structural features are recomputed from each spec by the deterministic transition map.
