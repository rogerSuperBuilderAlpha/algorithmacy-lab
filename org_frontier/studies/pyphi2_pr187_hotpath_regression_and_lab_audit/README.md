# PR #187 (404a74b81) Round 28 Hot-Path Regression Hunt & Lab End-to-End Audit

## Scope
1. Interleaved regression-hunting benchmarks (PR #185 `20f48af6b` vs PR #187 `404a74b81`, 10–12 alternating pairs per case, 100% checksum parity) across all 6 target hot-path areas:
   - Full `analyze()` on strongly integrated asymmetric `n=5..7` under `IIT_4_0_2023` and `IIT_4_0_2026`
   - `sia()` with `mip_search="EXACT"` and `mip_search="UPPER_BOUND"` at `n=6..8`
   - Actual Causation 2019 `actual.account()` at `n=4..5`
   - Macro complexes `macro.complexes()` at `n=4..5` (grains 1 and 2)
   - Relations (`ANALYTICAL` and `CONCRETE`) with eager `sum_phi()` / `num_relations()` evaluation
   - `substrate_generator` builders (`build_substrate("ising", ...)` at `n=8,10,12`, `random_substrate(8)`)
2. End-to-end execution of all 149 executable `pyphi2_*/study.py` lab studies on PR #187 `404a74b81`.

## Key Findings
- Zero new `>10%` regressions at `p < 0.01` across all 43 benchmarked cases (100% checksum parity). `analyze_asym_n7_2023` (`-12.60%`, `p=5.83e-4`) and `analyze_asym_n7_2026` (`-15.54%`, `p=2.20e-3`) were significantly faster on PR #187.
- Lab end-to-end on PR #187: 138 / 149 passed with zero API/migration failures; 2 failed solely due to missing optional `pyphi[emd]` (`pyemd`) in the scratch venv; 9 hit the 90s per-study timeout under 4-worker parallel load.
- Sequential `#185` vs `#187` spot checks showed PR #187 faster on most studies (e.g., `pyphi2_algorithmacy_capture_threshold_n7`: 43.5s on #187 vs >120s timeout on #185; `pyphi2_iit2026_noise_cooptation_ranking_n5`: -21.00%; `pyphi2_algorithmacy_triadic_mediation_n5`: -14.82%).

Correction (Round 31, 2026-12-30): the sia() UPPER_BOUND cases at n=6..8 ran the exact search, because PyPhi searches systems of 12 units or fewer exactly whatever mip_search says. They time the exact search twice. See pyphi2_pr187_interfaces_cache_upper_bound_audit.
