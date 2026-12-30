# Fine-grained universality of the dissent-collapse phase transition (binary & ternary)

Round 37 Track 1 of the PyPhi 2.0 campaign, run on wmayner/pyphi PR #187 at 404a74b81 (2.0.0rc5.dev1374) using FactoredTPM.

## Hypotheses

Written before the runs.

1. Sweeping p_blend finely across {0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.90, 1.00} at n = 12 (EXACT), n = 16, and n = 20 (UPPER_BOUND) pinpoints a scale-invariant critical threshold p_c where random-state positive integration turns on.
2. Interpolating ternary (k = 3) rings at n = 12 (EXACT) and n = 14 (UPPER_BOUND) between monotone ternary consensus and noisy_mod3 ((u_{i-1} + u_i + u_{i+1}) mod 3) exhibits an analogous transition beyond binary units.

## How to run

    python study.py   # writes results/summary.json, about 4 min

## Results

Both hypotheses held, and revealed an exact algebraic coprimality law (241.9 s total):

1. Held with exact scale-invariance of p_c: across all three binary sizes (n = 12, 16, 20), random-state positive coverage is 0/32 at p_blend = 0.50 and turns on at p_blend = 0.55 (4/32 at n=12, 3/32 at n=16, 1/32 at n=20; d = 2 jumps from 0/6 to 1-5/6).
   - At p_blend = 0.90..1.00, n = 16 and n = 20 reach 32/32 (100%) random-state coverage and 6/6 at d = 1, whereas n = 12 saturates at 8/32 (25%) and 0/6 at d = 1. Why: on a ring of length n = 12 (a multiple of 3), the 3-neighbor parity operator I + S + S^{-1} over GF(2) has a 2-dimensional kernel, leaving only 1/4 of states non-degenerate, whereas for 3 not dividing n (n = 16, 20) the operator is invertible over GF(2).
2. Held for ternary k = 3: at n = 14 (3^14 = 4,782,969 states), random-state positive coverage jumps from 0/16 at p = 0.00..0.25 to 4/16 at p = 0.50 and 5-6/16 at p = 0.65..1.00 (mean phi_s rising to 0.0829 at p = 1.00). At n = 12 (3 | 12), the singular mod-3 operator caps coverage at 3/16 (19%, mean phi_s 0.0403).
