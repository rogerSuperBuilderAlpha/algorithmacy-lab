# Why do cycles of length ≥ 3 carry Φ's within-F4 link?

Round 18 of the ergodicity track. No new PyPhi scoring: uses the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms). Partial correlations of Φ with
long-cycle counts, within F4, controlling for K, basin entropy, F9 and length-2 cycles; per seed and fixed-effects meta-analysis.

**Status: RUN.** Baseline meta +0.0732 [+0.0431, +0.1033]. Controlling for K: +0.0677; basin entropy: +0.0700; K + H: +0.0742; K + H + P2: +0.0715 (all RETAINED).
Adding F9 (K + H + F9): +0.0464 [+0.0159, +0.0769], drop +0.0267 [+0.0148, +0.0386]. Presence of any long cycle carries 89% of the link (MIXED). 4 of 8 hypotheses true.
See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md), committed before code.

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-length3-partials.md`](../../../substack/experiments/2026-12-13-ergo-n4-length3-partials.md).

## Files

- `study.py` — `--quick` (about a minute) runs the gate, controls and all analyses.
- `results/seed{71,89,107,131}_stream.csv` — copied unchanged from #1483; `results/analyze_output.txt` — run log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ, attractor count and basin entropy are read from the committed CSVs; only the gate (two PyPhi calls) runs. Cycle lengths, F4 and F9 are recomputed from each spec by the deterministic transition map.
