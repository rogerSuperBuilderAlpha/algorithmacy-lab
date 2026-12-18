# Why do exact-length dummies leave more of the Φ–long-cycle link than the continuous MAXLEN control?

Round 28 of the ergodicity track, follow-up to #1548. No new PyPhi scoring: uses the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms). #1548 found that exact-length dummies (11 columns) leave +0.0413 of the within-F4 Φ–L3 link and the continuous MAXLEN control leaves +0.0104, although the dummies contain the continuous rank.
This study cuts MAXLEN into 2, 3, 4, 6 and 12 bins (1 to 11 columns) and compares real bins with placebo bins and with noise bins of the same sizes, then checks the rarest lengths.

**Status: RUN.** The number of columns does not explain it: noise dummies with 1, 5 and 11 columns leave +0.0467, +0.0409 and +0.0504 (baseline P1 +0.0458). One real column (MAXLEN ≥ 3, which equals L3 ≥ 1) already leaves +0.0357, and real bins stay between +0.0357 and +0.0433 up to 11 columns. The 47 forms with MAXLEN ≥ 9 are not the cause (LP +0.0415 against K3 +0.0413; gap +0.0261 without them against +0.0289). Placebo bins sit below real bins in every scheme. The remaining difference is the shape of the adjustment, a step against a straight line; no binned set differs from the continuous control with an interval that excludes 0. 6 of 7 hypotheses true.
See [`FINDINGS.md`](FINDINGS.md); hypotheses in [`hypotheses.md`](hypotheses.md), committed before code.

Plain-language post: [`substack/experiments/2026-12-14-ergo-n4-dummy-ladder.md`](../../../substack/experiments/2026-12-14-ergo-n4-dummy-ladder.md).

## Files

- `study.py` — `--quick` runs the gate, controls and all analyses (2 worker processes for the bootstrap).
- `results/seed{71,89,107,131}_stream.csv` — copied unchanged from #1548; `results/analyze_output.txt` — run log.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ, attractor count and basin entropy are read from the committed CSVs; only the gate (two PyPhi calls) runs. Attractor lengths, cycle lengths, F4 and the structural features are recomputed from each spec by the deterministic transition map.
