# Why same-sign pairs run against long cycles, and negative 3- and 4-loops

Round 20 of the ergodicity track. No new PyPhi scoring: uses the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms). Part (a) tests whether fixed points explain why same-sign mutual pairs run against
long cycles; part (b) tests negative 3-loops (F11) and 4-loops (F12) against the remaining link between Φ and long cycles, all within F4, per seed and fixed-effects meta.

**Status: RUN.** Same-sign pairs are tied to fixed points (ρ +0.2098 [+0.1809, +0.2386]); fixed points explain 36% of their negative link to long cycles (PARTLY_EXPLAINED, −0.1885 → −0.1185) and carry 39% of Φ's link to fixed points.
Negative 3- and 4-loops do not carry the remaining link: they raise it (+0.0464 → +0.0590 with both); with every feature scored so far the link is +0.0536 [+0.0219, +0.0852] (REMAINS). 7 of 9 hypotheses true.
See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md), committed before code.

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-same-sign-loops.md`](../../../substack/experiments/2026-12-13-ergo-n4-same-sign-loops.md).

## Files

- `study.py` — `--quick` (a couple of minutes) runs the gate, controls and all analyses.
- `results/seed{71,89,107,131}_stream.csv` — copied unchanged from #1491; `results/analyze_output.txt` — run log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ, attractor count and basin entropy are read from the committed CSVs; only the gate (two PyPhi calls) runs. Cycle lengths, F4 and the structural features are recomputed from each spec by the deterministic transition map.
