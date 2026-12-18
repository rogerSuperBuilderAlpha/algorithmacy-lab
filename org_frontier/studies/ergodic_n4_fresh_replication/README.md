# Do the ergodicity-track findings hold on fresh forms?

Round 14 of the ergodicity track. An out-of-sample replication: a fresh stream of 1,800 triadic four-node forms (seed 107,
1,953 scored) tests seven findings from Rounds 7–13, with the same definitions, cell rules and bootstrap as the originals.

**Status: RUN.** (a) Φ–cycles +0.1533 [+0.1061, +0.1978] REPLICATES; (b) Φ–fixed points +0.0509 [+0.0042, +0.0972] UNRESOLVED;
(c) raw − partial +0.0560 REPLICATES; (d) F4 beats Φ on cycles by +0.0463 [+0.0018, +0.0924] REPLICATES; (e) F4 masking
+0.0021 UNRESOLVED; (f) F9 −0.0073 REPLICATES; (g) within-F4 Φ–cycles +0.0599 [+0.0032, +0.1153], ratio 0.556, FAILS.
4 of 7 hypotheses true. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md) (commit `a05c8bbc`, before code).

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-fresh-replication.md`](../../../substack/experiments/2026-12-13-ergo-n4-fresh-replication.md).

## Files

- `study.py` — `--compute --jobs 2` scores the seed-107 stream (~23 min); `--quick` (~16 s) runs the gate, 3 spot
  recomputes, generator identity, overlap checks, old-data controls and all seven tests.
- `results/seed107_stream.csv` — fresh stream (idx, spec, phi, n_attractors, basin_entropy); `results/compute_output.txt` — run log.
- `results/seed23_forms.csv`, `seed37_forms.csv`, `seed53_forms.csv`, `seed71_stream.csv`, `seed89_stream.csv` — copied unchanged
  from `ergodic_n4_balanced_rep` (used for exclusion and controls).
- `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
