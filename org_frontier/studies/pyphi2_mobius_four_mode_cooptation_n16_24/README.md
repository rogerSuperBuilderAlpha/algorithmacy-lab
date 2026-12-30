# Stark's Mobius cooptation and 4-mode blend at organizational scale (n = 16, 20, 24)

Round 34 Study A of the PyPhi 2.0 campaign, run on wmayner/pyphi PR #187 at 404a74b81 (2.0.0rc5.dev1374) using FactoredTPM and mip_search="UPPER_BOUND".

## Hypotheses

Written before the runs.

1. Across n = 16, 20, 24 under both IIT_4_0_2023 and IIT_4_0_2026, threat (phi_s = 0) < blackmail_weak < inspiration / mobius_blend / reason on partition_score.
2. Severing auditor enforcement (blackmail_captured) collapses whole-system phi_s to 0 at every scale even when a cohort-to-platform return channel remains open.
3. At n = 24, specified_state_certified is True for all strongly connected modes, while remaining None at n = 16 and n = 20 (where state search is exact).

## How to run

    python study.py   # writes results/summary.json, about 5 s

## Results

All three hypotheses held across all sizes and both formalisms:

1. Held. threat gave phi_s = 0.0 everywhere. blackmail_weak gave partition_score 7.08e-6 (n=16), 1.30e-6 (n=20), and 3.20e-7 (n=24), 3.7x to 4.7x below inspiration, mobius_blend, and reason. Notably, inspiration edged out reason and mobius_blend at all three sizes (n=16: 3.22e-5 vs 2.85e-5; n=20: 6.09e-6 vs 4.30e-6; n=24: 1.19e-6 vs 7.95e-7) because stronger lateral cohort resonance raises the minimum cut across the ring.
2. Held. blackmail_captured gave phi_s = 0.0 at n = 16, 20, 24.
3. Held. At n = 24, specified_state_certified was True for all 4 strongly connected modes (0.12 to 0.14 s each), and None at n = 16 and n = 20.
