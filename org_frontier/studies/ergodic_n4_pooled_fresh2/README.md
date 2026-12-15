# Does Φ's link to cycles survive within F4 when the data are pooled? And a second fresh seed.

Round 15 of the ergodicity track. Part A pools seeds 71+89+107 (4,787 forms) and tests within-(seed, F4) ρ(Φ, cycles). Part B scores a
second fresh stream (seed 131) for (b) fixed points and (e) F4-alone masking.

**Status: RUN.** (A) pooled within-(seed, F4) ρ(Φ, cycles) +0.0394 [+0.0054, +0.0759], ratio 0.30, PARTIAL; old vs fresh
+0.0345 [−0.0344, +0.1029], NO_DIFFERENCE_DETECTED. (B, 993 triadic forms; **35-minute guard hit before 1,500**) (b1) −0.0026
[−0.0691, +0.0569] REPLICATES; (e1) +0.0257 [−0.0333, +0.0844] UNRESOLVED; pooled fresh (b2) +0.0316 REPLICATES, (e2) +0.0227 UNRESOLVED. 4 of 7 hypotheses
true. See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md), committed before code.

Plain-language post: [`substack/experiments/2026-12-13-ergo-n4-pooled-fresh2.md`](../../../substack/experiments/2026-12-13-ergo-n4-pooled-fresh2.md).

## Files

- `study.py` — `--compute --jobs 2` scores the seed-131 stream; `--quick` (~2–3 min) runs the gate, 3 spot recomputes, generator identity,
  overlap checks, #1471 controls, Part A and Part B.
- `results/seed131_stream.csv`, `results/compute_output.txt` — fresh stream and run log; `results/seed{23,37,53}_forms.csv`,
  `seed{71,89,107}_stream.csv` — copied unchanged from #1471; `results/analyze_output.txt` — `--quick` log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
