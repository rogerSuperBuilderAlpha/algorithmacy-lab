# Positive-integration manifold at organizational scale: Hamming profiles & update rules (n = 16, 20)

Round 35 Track 2 of the PyPhi 2.0 campaign, run on wmayner/pyphi PR #187 at 404a74b81 (2.0.0rc5.dev1374) using FactoredTPM and mip_search="UPPER_BOUND".

## Hypotheses

Written before the runs.

1. On ferromagnetic logistic/Ising governance networks at n = 16 and n = 20, whole-system integration decays rapidly with Hamming distance d from the aligned consensus state (1,)*n.
2. Across 32 random states at n = 16 and n = 20, synergistic noisy-XOR (eps = 0.15) maintains dense positive whole-system integration, whereas conformist/monotonic rules (logistic_ising and threshold_majority) are sparse.

## How to run

    python study.py   # writes results/summary.json, about 90 s

## Results

Both hypotheses held sharply (91.8 s total):

1. Held even more sharply than expected. Across all four governance modes (blackmail_weak, inspiration, reason, federated_resilient) at both n = 16 and n = 20, consensus (d = 0) had 8/8 positive phi_s, while EVERY sampled state at d = 1, 2, 3, 4, and n/2 (0/64 per distance) collapsed to phi_s = 0.0. Even a single dissenting unit collapses whole-system phi_s under ferromagnetic logistic coupling.
2. Held dramatically across both IIT_4_0_2023 and IIT_4_0_2026:
   - logistic_ising: 0/32 positive at n = 16, 0/32 positive at n = 20.
   - threshold_majority: 0/32 positive at n = 16, 0/32 positive at n = 20.
   - noisy_xor (eps = 0.15): 32/32 (100%) positive at n = 16 (mean phi_s = 0.11045) and 32/32 (100%) positive at n = 20 (mean phi_s = 0.05723) — roughly 100x higher phi_s than logistic/Ising consensus states.
   - Follow-up governance check confirmed one-way cooptation still collapses noisy_xor to 0/8 at both n = 16 and n = 20, while federated_resilient noisy_xor restores positive integration on random states (3/8 at n = 16, 8/8 at n = 20).
