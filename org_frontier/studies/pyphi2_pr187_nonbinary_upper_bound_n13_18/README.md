# Non-binary FactoredTPM + mip_search="UPPER_BOUND" audit (n = 13..18)

Round 35 Track 1 of the PyPhi 2.0 campaign, run on wmayner/pyphi PR #187 at 404a74b81 (2.0.0rc5.dev1374).

## Hypotheses

Written before the runs.

1. Mixed-arity (binary + ternary) and all-ternary FactoredTPM rings at n = 13, 14 under mip_search="UPPER_BOUND" never violate the upper bound on partition_score or normalized_phi relative to mip_search="EXACT".
2. Mixed-arity and all-ternary FactoredTPM + UPPER_BOUND scale cleanly to n = 15, 16, 18 (up to 3^18 = 387,420,489 states) with specified_state_certified = True once state space exceeds 2^20.
3. Unit-permutation and cyclic ternary state-relabeling invariance hold under both EXACT and UPPER_BOUND at n = 13.

## How to run

    python study.py   # writes results/summary.json, about 7 s

## Results

All three hypotheses held (6.28 s total, 0 upstream bugs):

1. Held. Across 20 differential checks at n = 13, 14 (12 mixed_2_3 + 8 all_ternary, all 20 nonzero), all 20 recorded EXACT vs UPPER_BOUND accurately, all 20 selected the same specified state, 0 violated the partition_score or normalized_phi bound, and 20/20 matched phi_s exactly.
2. Held. Scaling at n = 15, 16, 18 completed in 0.10 to 0.14 s per network, including all-ternary n = 18 (387,420,489 states) in 0.10 s with specified_state_certified = True. State certification activates automatically when |S| > 2^20 (1,048,576) regardless of alphabet arity.
3. Held. At n = 13 mixed-arity, cyclic ternary state-relabeling gave 0.0 diff and unit permutation gave 4.34e-19 diff under both EXACT and UPPER_BOUND.
