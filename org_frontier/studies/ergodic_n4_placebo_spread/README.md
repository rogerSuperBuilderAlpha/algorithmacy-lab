# How much does a single matched placebo draw move, and do #1529's calls hold up?

Round 26 of the ergodicity track. No new PyPhi scoring: uses the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms). #1529 used one matched placebo per length feature. This study repeats the matched placebo over 200 draws per feature (MAXLEN, MLEN, NDLC, NDL), point estimates only,
to get the spread of the mechanical drop, re-scores #1529's calls against that spread, and checks whether the gap between the longest-attractor bins and the continuous MAXLEN control comes from pooling the top bin.

**Status: RUN.** Placebo-drop SD is 0.0153 (MAXLEN), 0.0153 (MLEN), 0.0110 (NDLC) and 0.0049 (NDL). MAXLEN and MLEN are within the spread; NDLC (percentile 0.980) and NDL (1.000, 0 of 200 draws reached it) are beyond it. NDLC's #1529 call changes; the other three are confirmed.
Exact-length dummies leave +0.0412, so pooling the top bin does not explain the gap. 8 of 11 hypotheses true.
See [`FINDINGS.md`](FINDINGS.md); hypotheses and predicted values in [`hypotheses.md`](hypotheses.md), committed before code.

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-placebo-spread.md`](../../../substack/experiments/2026-12-13-ergo-n4-placebo-spread.md).

## Files

- `study.py` — `--quick` runs the gate, controls and all analyses.
- `results/seed{71,89,107,131}_stream.csv` — copied unchanged from #1529; `results/analyze_output.txt` — run log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ, attractor count and basin entropy are read from the committed CSVs; only the gate (two PyPhi calls) runs. Attractor lengths, cycle lengths, F4 and the structural features are recomputed from each spec by the deterministic transition map.
