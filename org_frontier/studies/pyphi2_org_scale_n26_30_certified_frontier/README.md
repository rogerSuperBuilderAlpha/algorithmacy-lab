# Certified large-scale governance frontier (n = 26, 28, 30; up to 1.07 billion states)

Round 34 Study D of the PyPhi 2.0 campaign, run on wmayner/pyphi PR #187 at 404a74b81 (2.0.0rc5.dev1374) using FactoredTPM and mip_search="UPPER_BOUND".

## Hypotheses

Written before the runs.

1. one_way_cooptation and captured_auditor collapse whole-system phi_s to 0.0 at n = 26, 28, 30 under both IIT_4_0_2023 and IIT_4_0_2026.
2. federated_resilient beats reciprocal_return on partition_score (both > 0) at n = 26, 28, 30.
3. specified_state_certified is True for every strongly connected regime at n = 26, 28, 30.

## How to run

    python study.py   # writes results/summary.json, about 2 s

## Results

All three hypotheses held (1.78 s total across 24 evaluations):

1. Held. one_way_cooptation and captured_auditor gave phi_s = 0.0 in under 0.001 s at all three sizes.
2. Held. federated_resilient beat reciprocal_return on partition_score at every size (+17.1% to +25.1%):
   - n=26 (67,108,864 states): 5.92e-7 vs 4.86e-7 (phi_s 9.06e-5 vs 8.17e-5), 0.13 s
   - n=28 (268,435,456 states): 2.79e-7 vs 2.23e-7 (phi_s 5.03e-5 vs 4.36e-5), 0.15 s
   - n=30 (1,073,741,824 states): 1.27e-7 vs 1.08e-7 (phi_s 2.64e-5 vs 2.42e-5), 0.15 s
3. Held. specified_state_certified was True on all 12 strongly connected evaluations across n = 26, 28, 30 and both formalisms.
