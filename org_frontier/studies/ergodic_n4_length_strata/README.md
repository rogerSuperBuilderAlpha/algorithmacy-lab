# How much of the length-feature drop is shared definition?

Round 25 of the ergodicity track. No new PyPhi scoring: uses the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms). #1521 found that attractor-length features absorb the remaining within-F4 Φ–long-cycle link (+0.0458 after all rule controls) but are computed from the same attractors as the outcome.
This study registers the circularity in advance and tests it with matched placebos (the outcome plus noise, at the same correlation with the outcome as each feature), strata of the longest attractor, and information about Φ beyond the outcome.

**Status: RUN.** The MAXLEN and MLEN drops are mostly shared definition (the MAXLEN placebo alone removes +0.0247 of +0.0355). The number of distinct attractor lengths (NDL) removes more than its placebo (excess +0.0175 [+0.0002, +0.0348]); NDL and NDLC carry information about Φ beyond the outcome (+0.0476, +0.0392); MAXLEN and MLEN do not.
Within longest-attractor bins the link remains (+0.0421 [+0.0023, +0.0820]). 8 of 11 hypotheses true.
See [`FINDINGS.md`](FINDINGS.md); hypotheses and predicted drops in [`hypotheses.md`](hypotheses.md), committed before code.

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-length-strata.md`](../../../substack/experiments/2026-12-13-ergo-n4-length-strata.md).

## Files

- `study.py` — `--quick` runs the gate, controls and all analyses.
- `results/seed{71,89,107,131}_stream.csv` — copied unchanged from #1521; `results/analyze_output.txt` — run log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ, attractor count and basin entropy are read from the committed CSVs; only the gate (two PyPhi calls) runs. Attractor lengths, cycle lengths, F4 and the structural features are recomputed from each spec by the deterministic transition map.
