# How many forms does the F4 masking test need, and why is seed 89 lower?

Round 16 of the ergodicity track. No new PyPhi scoring: uses the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms).
(1) Power for (e), the F4-alone masking of Φ's link to fixed points. (2) Five candidate explanations for seed 89's lower within-F4 ρ(Φ, cycles).
(3) Fixed-effects meta-estimate across the four seeds.

**Status: RUN.** (1) Pooled (e) +0.0405 [+0.0208, +0.0600]; 80% power needs about 2,565 analysis forms at the pooled point and 1,896 at +0.0471,
against 5,471 available: POWER_OK. (2) E1 NOT, E2 NOT_RESTRICTED, E3 UNCLEAR, E4 SIMILAR, E5 p = 0.067 NOISE_CONSISTENT. (3) Meta +0.0587
[+0.0285, +0.0889], Q p = 0.197. 6 of 8 hypotheses true. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-power-seed89.md`](../../../substack/experiments/2026-12-13-ergo-n4-power-seed89.md).

## Files

- `study.py` — `--quick` (about 45 s) runs the gate, controls and all analyses.
- `results/seed{71,89,107,131}_stream.csv` — copied unchanged from #1477; `results/analyze_output.txt` — run log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ is read from the committed CSVs; only the gate (two PyPhi calls) runs. Attractors, cycles, fixed points, F4 and F9 are recomputed from each spec by the deterministic transition map.
