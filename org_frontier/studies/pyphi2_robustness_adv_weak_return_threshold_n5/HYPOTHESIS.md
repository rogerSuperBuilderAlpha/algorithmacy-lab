# Study 120 (Adversarial Robustness G): Minimum Return Coupling Threshold for Positive phi_s (n=5)

## Claim Under Attack
Does any arbitrarily tiny nonzero return coupling w_ret > 0 immediately yield phi_s > 0 (continuous transition), or is there a nonzero critical threshold below which phi_s stays 0?

## Pre-Registered Hypotheses
1. H1: On an aligned state of a 5-unit Ising network, phi_s becomes strictly positive for any w_ret > 0 (continuous onset), whereas on a frustrated/mixed state phi_s may stay 0 until a nonzero threshold.
2. H2: On a 5-unit Boolean convex-blend network (return weight alpha in {0, 1e-4..0.5}), phi_s scales continuously from 0 as alpha increases from 0 under both IIT_4_0_2023 and IIT_4_0_2026.
3. H3: PR #185 matches main (bffcf18e) within 1e-12 across all 128 evaluations.
