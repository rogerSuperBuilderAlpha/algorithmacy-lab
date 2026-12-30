# Large-scale platform governance, federated oversight, and cooptation (n = 14..20)

Round 33 of the PyPhi 2.0 campaign, run on wmayner/pyphi PR #187 at 404a74b81 (2.0.0rc5.dev1374) using FactoredTPM and mip_search="UPPER_BOUND" (a scale infeasible on main).

## Hypotheses

Written before the runs.

1. One-way cooptation (no return channels back to the platform core, no auditor enforcement) gives whole-system phi_s = 0 across n = 14, 16, 18, 20 under both IIT_4_0_2023 and IIT_4_0_2026.
2. Restoring reciprocal return channels (ring -> platform and auditor -> ring) restores positive whole-system phi_s and partition_score across all four sizes.
3. Captured auditors (ring returns to platform, but the auditor tier observes without enforcement links) collapse whole-system phi_s to 0 across all four sizes.
4. Federated resilient governance (redundant ring return links plus active auditor enforcement onto both platform and ring) sustains higher partition_score than single-return governance at every size, with IIT_4_0_2026 phi_s <= IIT_4_0_2023 phi_s everywhere.

## How to run

    python study.py   # writes results/summary.json, about 8 s

## Results

All hypotheses held across all four sizes (n = 14, 16, 18, 20) and both formalisms:

1. Held. one_way_cooptation gave phi_s = 0.0 (short-circuited by connectivity with partition_score = None, mip_search = None) in under 0.01 s at every size.
2. Held. reciprocal_return restored positive integration at every size (partition_score 6.58e-5 at n=14 down to 5.37e-6 at n=20; phi_s 1.58e-3 down to 5.32e-4).
3. Held. captured_auditor collapsed whole-system phi_s to 0.0 at every size, showing that passive auditors cannot sustain whole-system integration.
4. Held. federated_resilient beat reciprocal_return on both partition_score (+33.7% to +53.5%) and phi_s (+8.7% to +207%) at every size:
   - n=14: partition_score 1.01e-4 vs 6.58e-5; phi_s 4.85e-3 vs 1.58e-3
   - n=16: partition_score 4.36e-5 vs 2.86e-5; phi_s 2.09e-3 vs 1.80e-3
   - n=18: partition_score 1.55e-5 vs 1.16e-5; phi_s 1.01e-3 vs 9.29e-4
   - n=20: partition_score 7.76e-6 vs 5.37e-6; phi_s 6.51e-4 vs 5.32e-4
   - IIT_4_0_2026 and IIT_4_0_2023 agreed on every tested case (all phi_s well below the ii(s) cap), and specified_state_certified is None for n <= 20 because state search is still exact up to 20 units.

Return-strength sweep (w_return = 0.0, 0.2, 0.5, 0.8, 1.2 at n = 16 and n = 20) showed an inverted-U response: integration is 0 at w = 0.0, peaks at intermediate coupling (partition_score peaks at w = 0.8; raw phi_s peaks at w = 0.5), and declines at w = 1.2 as logistic probabilities saturate.
