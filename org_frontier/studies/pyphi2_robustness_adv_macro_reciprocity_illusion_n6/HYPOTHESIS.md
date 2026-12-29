# Study 124 (Adversarial Robustness K): Macro Coarse-Graining Illusion on a Strictly One-Way Micro-System (n=6 -> n=3)

## Claim Under Attack
Does macro coarse-graining always preserve phi_s = 0.0 on a strictly one-way coopted micro-system?

## Pre-Registered Hypotheses
1. H1 (Tier-respecting coarse-graining): Grouping contiguous tiers (0,1), (2,3), (4,5) on a strictly one-way chain (0,1 -> 2,3 -> 4,5) preserves macro phi_s = 0.0 under both IIT_4_0_2023 and IIT_4_0_2026.
2. H2 (Adversarial cross-tier coarse-graining falsification): Grouping upstream and downstream micro-units together as (0,5), (1,2), (3,4) creates a strictly positive macro phi_s > 0 even though micro phi_s = 0.0, proving that naive cross-tier coarse-graining can manufacture illusory macro reciprocity.
3. H3: PR #185 matches main (bffcf18e) within 1e-12 across all 32 macro evaluations.
