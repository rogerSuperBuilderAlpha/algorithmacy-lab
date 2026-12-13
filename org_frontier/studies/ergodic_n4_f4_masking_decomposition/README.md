# Do three correlations reproduce the F4 masking, seed by seed?

Follow-up to #1482. The F4 masking Δ (+0.0646, +0.0470, +0.0021 for seeds 71, 89, 107) is decomposed exactly into the three correlations ρ(Φ, F6), ρ(F4, Φ), ρ(F4, F6)
(a partial-correlation part, split into suppression T1 and rescaling T2) and a remainder R. Pre-registered candidate explanations for seed 107's small Δ are tested by OLD − FRESH contrasts.

**Status: RUN.** R is REPRODUCED (interval includes 0) in OLD, FRESH and all three seeds. Seed 107's small Δ goes with ρ(F4, F6) = −0.0112 (−0.1436 in seed 71, −0.0457 in seed 89). Contrasts OLD − FRESH: Δ_partial +0.0204 [−0.0095, +0.0508],
T1 +0.0235 [−0.0091, +0.0564], R +0.0246 [−0.0125, +0.0603], T2 −0.0031 [−0.0111, +0.0047] of D = +0.0450 [−0.0015, +0.0907]: NOT_EXPLAINED_BEYOND_NOISE. 9 of 9 hypotheses true; prediction matched on 8 of 9.
See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `69ccbe79`, before code); next steps in [`BACKLOG.md`](BACKLOG.md).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-f4-masking-decomposition.md`](../../../substack/experiments/2026-12-13-ergo-n4-f4-masking-decomposition.md).

## Files

- `study.py` — `--quick` (~30–150 s depending on load, no new scoring; timing is not printed) runs the gate, 3 PyPhi spot recomputes, recomputation checks, the #1469 / #1471 / #1482 controls, the decomposition at sample and seed level, the contrasts and the tally.
- `results/seed71_stream.csv`, `seed89_stream.csv` (copied unchanged from #1469) and `seed107_stream.csv` (from #1471).
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
