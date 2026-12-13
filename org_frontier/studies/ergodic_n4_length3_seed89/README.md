# Is seed 89 lower for cycles of length ≥ 3, and does the length split replicate?

Round 17 of the ergodicity track. No new PyPhi scoring: uses the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms).

**Status: RUN.** Seed 89's gap against the other three seeds: length ≥ 3 +0.0268 [−0.0410, +0.0917], p = 0.21; length 2 +0.0294 [−0.0365, +0.0939],
p = 0.19; all cycles +0.0480, p = 0.076; not specific to length ≥ 3 (E −0.0026, p = 0.52). Seeds are homogeneous (Q p = 0.70 for length ≥ 3).
The split (length ≥ 3 minus length 2) is positive in all four seeds, meta +0.0841 [+0.0341, +0.1341]: REPLICATES (seed 131 is ≈ 0). 6 of 7 hypotheses true.
See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md), committed before code.

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-length3-seed89.md`](../../../substack/experiments/2026-12-13-ergo-n4-length3-seed89.md).

## Files

- `study.py` — `--quick` (about a minute) runs the gate, controls and all analyses.
- `results/seed{71,89,107,131}_stream.csv` — copied unchanged from #1479; `results/analyze_output.txt` — run log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ is read from the committed CSVs; only the gate (two PyPhi calls) runs. Attractors, cycle lengths and F4 are recomputed from each spec by the deterministic transition map.
