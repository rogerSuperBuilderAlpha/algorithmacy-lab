# PyPhi 2.0 (PR #187) real UPPER_BOUND vs EXACT audit at n=13..24

Round 32 of the PyPhi 2.0 campaign, run on wmayner/pyphi PR #187 at 404a74b81 (2.0.0rc5.dev1374).

## Hypotheses

Written before the runs.

1. At n=13..15 (above MAX_EXACT_UNITS = 12), mip_search="UPPER_BOUND" never violates the upper bound on sia.partition_score or normalized_phi relative to mip_search="EXACT" when both select the same specified state.
2. When UPPER_BOUND misses the minimum partition, raw phi_s can fall below the exact phi_s, consistent with docs/howto/large-systems.md.
3. On sparse 3-input factored rings from n=16 to n=24, UPPER_BOUND completes in under 5 seconds per network with positive phi_s.

## How to run

    python study.py   # writes results/summary.json, about 20 s

## Results

1. Held. Across 96 differential checks at n=13..15 (62 under IIT_4_0_2026 across ising_ring, modular_2, and sparse_k3; 34 under IIT_4_0_2023; 68 with phi_exact > 0), all 96 recorded EXACT vs UPPER_BOUND properly, all 96 selected the same specified state, and 0 violated the upper bound on partition_score or normalized_phi.
2. Held. 94 of 96 checks matched phi_s exactly. In the 2 misses (n=15, ising_ring, seed 150001 under both IIT_4_0_2026 and IIT_4_0_2023), UPPER_BOUND returned phi_s 0.004923349283128141 vs exact 0.010918594499006421, while partition_score was 8.7917e-5 vs exact 8.5973e-5 (+2.26%).
3. Held. Sparse factored rings at n=16, 18, 20, 22, and 24 all finished in 0.09 s to 0.52 s with phi_s > 0 and specified_state_certified = True at n=22 and n=24.
