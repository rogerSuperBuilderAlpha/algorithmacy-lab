# Pre-Registered Hypotheses: Study 41 (Federated Ising Coalitions and Cooptive Capture, n=7)

**Date:** 2026-12-29
**Status:** Pre-registered before execution
**System size:** n = 7 binary units via `pyphi.substrate_generator.build_substrate("ising", W, temperature=T, field=h)`
**Formalism:** iit4_2026
**Targets:** wmayner/pyphi PR #185 (20f48af6) and main (bffcf18e)

## Design

Seven units arranged as two 3-unit coalitions ({0,1,2} and {3,4,5}) plus a 7th federation/platform unit (unit 6). We vary coupling regime across 3 architectures and 2 temperatures T in {0.75, 1.15} across 7 canonical states (42 SIA evaluations + 3 permutation invariance checks):

1. `frustrated_ring_federation`: 7-unit alternating +/-1.0 bidirectional ring (symmetric federated parity-like Ising governance).
2. `brokered_coalitions`: two 3-unit frustrated rings ({0,1,2} and {3,4,5}) coupled symmetrically through broker unit 6 (bidirectional +/-0.9 links to all 6 units).
3. `captured_platform_star`: unit 6 drives units 0..5 with +1.8 and external field +0.7 while units 0..5 feed back weakly (+0.15) to unit 6.

## Pre-Registered Hypotheses

- **H1 (Symmetric federation exceeds captured star):** Under `iit4_2026`, `frustrated_ring_federation` achieves strictly higher mean `phi_s` than `captured_platform_star` at both T = 0.75 and T = 1.15.
- **H2 (Brokered coalitions remain integrated):** `brokered_coalitions` maintains strictly positive mean `phi_s > 0.01` at T = 0.75.
- **H3 (Invariance and cross-version parity):** 0/3 permutation invariance failures on PR #185, and PR #185 matches `main` to within 1e-12 on all 42 evaluations.
