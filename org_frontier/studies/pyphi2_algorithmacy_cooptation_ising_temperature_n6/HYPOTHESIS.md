# Pre-Registered Hypotheses: Study 40 (Ising Temperature Sweep Across Cooptation Topologies, n=6)

**Date:** 2026-12-29
**Status:** Pre-registered before execution
**System size:** n = 6 binary units via `pyphi.substrate_generator.build_substrate("ising", W, temperature=T, field=h)`
**Formalism:** iit4_2026
**Targets:** wmayner/pyphi main (bffcf18e) and PR #185 (20f48af6)

## Design

We sweep Ising temperature T in {0.35, 0.60, 0.90, 1.30, 1.80, 2.50} across 3 six-unit coupling topologies and 8 canonical states (144 SIA evaluations + 6 permutation invariance checks):

1. `reason_antiferro_ring`: bidirectional ring with alternating +1.0 and -1.0 weights, field = 0.0.
2. `cooptive_hub_field`: hub unit 0 drives units 1..5 with strong weight +1.6 and positive external field +0.8, while peripheral units feed back weakly (+0.2) to the hub.
3. `coalition_biclique`: two 3-unit coalitions with internal coupling +0.8 and cross-coalition oversight links (+/-0.7), field = 0.0.

## Pre-Registered Hypotheses

- **H1 (Inverted-U temperature dependence):** Under `iit4_2026`, mean `phi_s` for `reason_antiferro_ring` and `coalition_biclique` is non-monotonic in T, peaking at an intermediate temperature (0.60 <= T <= 1.30) strictly above both T = 0.35 and T = 2.50.
- **H2 (Cooptive hub suppression):** `cooptive_hub_field` yields strictly lower peak mean `phi_s` than `coalition_biclique` across the temperature sweep.
- **H3 (Cross-version parity, invariance, and speedup):** `main` (bffcf18e) and PR #185 (20f48af6) agree to within 1e-12 across all 144 evaluations, with 0 permutation invariance failures, and PR #185 runs at least 1.5x faster with lower peak traced memory.
