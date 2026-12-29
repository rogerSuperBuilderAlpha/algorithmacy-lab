# Study 139 (Adversarial Robustness Z): Exhaustive 256-State Coverage Across 4 Random Eight-Unit Ising Graphs (2,048 n=8 Evals)

## Pre-Registered Hypotheses
1. H1: Across 2 random one-way n=8 Ising graphs with internal user recurrence (512 evals per formalism), 0/512 whole-system states have phi_s > 0 under both 2023 and 2026.
2. H2: Across 2 random strongly connected reciprocal n=8 Ising graphs, positive states shrink below 2% of the 256-state space (median <= 4/256 = 1.6%), completing the n=6 -> n=7 -> n=8 exponential state-space sparsity curve.
3. H3: PR #185 matches main (bffcf18e) within 1e-12 across all 2,048 n=8 evaluations while running > 10x faster.
