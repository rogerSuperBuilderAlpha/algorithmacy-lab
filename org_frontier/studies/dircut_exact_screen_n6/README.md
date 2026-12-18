# O06 Follow-Up: Exact Directional-Cut Necessity Screen & Zero-Retraining Scaling to n = 6

Tests whether `max_state_min_dircut_tv == 0.0 => exact IIT-4.0 Φ == 0` is an exact universal necessary condition across adversarial deterministic forms (`n = 3, 4, 5`), stochastic/noisy forms (`ε ∈ {0.01, 0.05}`), and fresh unconstrained `n = 6` forms (`N = 80`), and benchmarks zero-retraining transfer of `BASE` and `BASE + CUT` from `n = 4` and `n = 4 + 5` to `n = 6`.

## Quick Reproduction

```bash
# Fast deterministic verification from committed CSVs (~2s, runs C1/C2/C3 live + full analysis)
python org_frontier/studies/dircut_exact_screen_n6/study.py

# Full live exact IIT-4.0 rebuild (~3.5 min with --jobs 2)
python org_frontier/studies/dircut_exact_screen_n6/study.py --rebuild --jobs 2
```

## Files

- `hypotheses.md` — Pre-registered hypotheses (H1–H6) and instrument controls (C1–C3), committed prior to running any study code.
- `study.py` — Self-contained panel builder, exact IIT-4.0 evaluator, zero-retraining transfer benchmark, and PyPhi upstream audit.
- `FINDINGS.md` — Full results, mathematical proof sketch, hypothesis verdicts (`H1=S, H2=R, H3=S, H4=R, H5=S, H6=R`), and PyPhi upstream issue audit.
- `results/` — Committed CSVs (`P1_n4_bench.csv`, `P2_n5_bench.csv`, `A1_adv_det_n345.csv`, `A2_noisy_n34.csv`, `P6_n6_k2.csv`), `results.json`, `pyphi_audit.json`, and `run_output.txt`.
