# Study 130 (Adversarial Robustness Q): 50-Graph Random Ensemble Replication of One-Way vs Reciprocal Integration (n=5 Ising)

## Pre-Registered Hypotheses
1. H1: Across 25 random one-way graphs (platform {0,1} -> users {2,3,4} with random bidirectional user recurrence), 100% (25/25) have whole-system phi_s = 0.0 while > 80% have a positive autonomous user sub-complex (maximal_complex phi_s > 0).
2. H2: Across 25 random strongly connected reciprocal graphs (positive random weights in [0.3, 0.8]), > 90% have strictly positive whole-system phi_s at aligned state (0,)*5 under both IIT_4_0_2023 and IIT_4_0_2026.
3. H3: PR #185 matches main (bffcf18e) within 1e-12 across all 100 ensemble evaluations.
