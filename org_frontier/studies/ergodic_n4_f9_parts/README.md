# What inside F9 carries Φ's link to long cycles?

Round 19 of the ergodicity track. No new PyPhi scoring: uses the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms). Splits F9 (negative mutual pairs) by sign type and node
pair, tests F9 against Φ's link to all cycles, and tests F2, F3, F7 against the remaining link, all within F4, per seed and fixed-effects meta.

**Status: RUN.** F9 removes +0.0278 [+0.0187, +0.0368] of the long-cycle link (CARRIES); same-sign pairs (PMP, MMP) and mixed pairs do not (they run against long cycles or add nothing); which node pair
carries a negative loop does not matter (COUNT_ONLY). F9 also carries Φ's link to all cycles: +0.0152 [+0.0085, +0.0219]. F2, F3, F7 add nothing; +0.0397 [+0.0085, +0.0709] REMAINS. 10 of 10 hypotheses true.
See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md), committed before code.

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-f9-parts.md`](../../../substack/experiments/2026-12-13-ergo-n4-f9-parts.md).

## Files

- `study.py` — `--quick` (a couple of minutes) runs the gate, controls and all analyses.
- `results/seed{71,89,107,131}_stream.csv` — copied unchanged from #1487; `results/analyze_output.txt` — run log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ, attractor count and basin entropy are read from the committed CSVs; only the gate (two PyPhi calls) runs. Cycle lengths, F4, F9 and the other structural features are recomputed from each spec by the deterministic transition map.
