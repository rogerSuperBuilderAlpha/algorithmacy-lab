# Study 93: Idempotent Interface Partial Dropout Resilience (n=6 Ising)

## Pre-Registered Hypotheses
1. H1: At 100% interface dropout (drop=1.0), phi_s collapses to 0.0.
2. H2: Partial interface uptime (drop in {0.0, 0.2, 0.4, 0.6, 0.8}) degrades phi_s gracefully without abrupt collapse until drop = 1.0.
3. H3: PR #185 matches main (bffcf18e) within 1e-12 across all 48 evaluations.
