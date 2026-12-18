# Why do the binned and continuous longest-attractor controls differ?

Round 27 of the ergodicity track. No new PyPhi scoring: uses the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms). #1539 found that the continuous MAXLEN control leaves +0.0104 of the within-F4 Φ–long-cycle link, while exact-length dummies leave +0.0413.
This study adds the continuous MAXLEN rank on top of the exact-length dummies and compares a rank control that is constant within each length with the continuous control.

**Status: RUN.** Adding the continuous MAXLEN rank on top of the dummies changes nothing (K5 = K3 = +0.0413), and the rank control constant within each length reproduces the continuous control (+0.0104). The continuous control therefore adds no information beyond the dummies; the more flexible dummy control leaves more of the link.
Without P1 the dummies leave +0.0537 and the continuous control −0.0053 (difference +0.0582 [+0.0253, +0.0911]). 6 of 7 hypotheses true.
See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md), committed before code.

Plain-language post: [`substack/experiments/2026-12-14-ergo-n4-maxlen-trend.md`](../../../substack/experiments/2026-12-14-ergo-n4-maxlen-trend.md).

## Files

- `study.py` — `--quick` runs the gate, controls and all analyses.
- `results/seed{71,89,107,131}_stream.csv` — copied unchanged from #1539; `results/analyze_output.txt` — run log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ, attractor count and basin entropy are read from the committed CSVs; only the gate (two PyPhi calls) runs. Attractor lengths, cycle lengths, F4 and the structural features are recomputed from each spec by the deterministic transition map.
