# Study 131 (Adversarial Robustness R): False-Positive Rate of Cross-Tier Macro Coarse-Graining Across 25 Random One-Way DAGs (n=6 -> n=3)

## Pre-Registered Hypotheses
1. H1: Across 25 random strictly feedforward DAGs (i < j only, micro whole phi_s = 0.0), tier-respecting coarse-graining {(0,1),(2,3),(4,5)} gives 0/25 false-positive macro phi_s > 0.
2. H2: Cross-tier coarse-graining {(0,5),(1,2),(3,4)} manufactures strictly positive macro phi_s > 0 on > 80% of random one-way DAGs, quantifying a severe methodological false-positive hazard.
3. H3: PR #185 matches main (bffcf18e) within 1e-12 across all evaluations.
