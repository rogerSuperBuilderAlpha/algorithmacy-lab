# Study 128 (Adversarial Robustness O): 2D Forward vs Return Coupling Bottleneck Grid (n=5 Ising)

## Pre-Registered Hypotheses
1. H1: phi_s = 0.0 along BOTH axes (w_fwd = 0 OR w_ret = 0), confirming bidirectional necessity.
2. H2: In the interior (w_fwd > 0 and w_ret > 0), phi_s is governed by the weaker direction (bottleneck law: raising w_fwd alone while w_ret is small saturates quickly, whereas balanced w_fwd ~ w_ret maximizes phi_s).
3. H3: PR #185 matches main (bffcf18e) within 1e-12 across all 144 evaluations.
