# Dyadic (k=2) vs Triadic (k=3) vs Tetradic (k=4) local update rules (n = 12, 16)

Round 37 Track 2 of the PyPhi 2.0 campaign, run on wmayner/pyphi PR #187 at 404a74b81 (2.0.0rc5.dev1374) using FactoredTPM.

## Hypotheses

Written before the runs.

1. Under monotone logistic_ising coupling, higher coordination order (k = 3, 4) enforces stricter consensus collapse (0/8 at d = 1 and 0/24 random states positive) than dyadic coupling (k = 2).
2. Under synergistic noisy_xor coupling, random-state positive coverage and d = 1 dissent tolerance depend critically on whether the k-neighbor parity operator is invertible on a ring of length n over GF(2).

## How to run

    python study.py   # writes results/summary.json, about 10 s

## Results

Both hypotheses held sharply (9.9 s total):

1. Held. For logistic_ising at n = 12 and n = 16, dyadic (k = 2) allows partial d = 1 survival (3/8 at n=12, 1/8 at n=16), whereas triadic (k = 3) and tetradic (k = 4) collapse d = 1 to 0/8 and random states to 0/24.
2. Held dramatically. For noisy_xor at n = 16:
   - k = 2 (dyadic, 2 | 16): 15/24 (62.5%) random states positive (mean phi_s 0.070), d = 1 is 0/8.
   - k = 3 (triadic, 3 does not divide 16): 24/24 (100%) random states positive (mean phi_s 0.110), d = 1 is 8/8 (100% dissent-tolerant).
   - k = 4 (tetradic, 4 | 16): collapses to 1/24 (4.2%) random states positive (mean phi_s 0.0072), d = 1 is 0/8.
   At n = 12 (divisible by 2, 3, and 4), all three k values have singular parity operators over GF(2) and 0/8 at d = 1 (random coverage: k=2 12/24, k=3 4/24, k=4 0/24).
