# Do attractor-length features carry the remaining Φ–long-cycle link?

Round 24 of the ergodicity track. No new PyPhi scoring: uses the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms). Tests dynamics features that are not rule counts, the number of distinct attractor lengths and the distribution of cycle lengths,
against the remaining within-F4 partial between Φ and cycles of length ≥ 3 (+0.0458 after all rule-structure controls), per seed and fixed-effects meta, with four noise columns as calibration.

**Status: RUN.** Distinct attractor lengths, distinct cycle lengths and the longest attractor each carry part of the link (drops +0.0192, +0.0308, +0.0355); together the four length features leave +0.0102 [−0.0294, +0.0498] (ABSORBED) and beat noise.
These features are built from the same attractors as the outcome, so the drop is largely shared definition. 3 of 8 hypotheses true.
See [`FINDINGS.md`](FINDINGS.md); hypotheses and predicted drops in [`hypotheses.md`](hypotheses.md), committed before code.

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-attractor-lengths.md`](../../../substack/experiments/2026-12-13-ergo-n4-attractor-lengths.md).

## Files

- `study.py` — `--quick` runs the gate, controls and all analyses.
- `results/seed{71,89,107,131}_stream.csv` — copied unchanged from #1515; `results/analyze_output.txt` — run log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ, attractor count and basin entropy are read from the committed CSVs; only the gate (two PyPhi calls) runs. Attractor lengths, cycle lengths, F4 and the structural features are recomputed from each spec by the deterministic transition map.
