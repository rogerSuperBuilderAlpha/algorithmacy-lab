# Findings: Study 40 (Ising Temperature Sweep Across Cooptation Topologies, n=6)

**Executed:** 2026-12-29 EST
**Targets:** `wmayner/pyphi` `main` (`bffcf18e`) vs PR #185 (`20f48af6`)
**Workload:** 144 `System.sia()` calls (`n = 6`, `iit4_2026`, via `substrate_generator.build_substrate("ising", ...)`) + 6 unit-permutation invariance checks

## Hypothesis Outcomes

- **H1 (Inverted-U temperature dependence): PARTIALLY CONFIRMED.** `reason_antiferro_ring` exhibits a clear inverted-U in Ising temperature `T`: mean `phi_s` rises from `0.0143` (`T = 0.35`) to `0.1517` (`T = 0.60`), peaks at `0.1779` (`T = 0.90`), and falls through `0.1138` (`T = 1.30`), `0.0677` (`T = 1.80`), and `0.0375` (`T = 2.50`). `coalition_biclique` remains `0.0000` across all temperatures because opposing cross-coalition signs create reducible cuts.
- **H2 (Cooptive hub suppression): REFUTED against `coalition_biclique`, CONFIRMED against `reason_antiferro_ring`.** `cooptive_hub_field` decays monotonically from `0.0062` (`T = 0.35`) to `0.0006` (`T = 2.50`), which is `28.7x` below `reason_antiferro_ring`'s peak (`0.1779`), though above `coalition_biclique` (`0.0000`).
- **H3 (Cross-version parity, invariance, and speedup): CONFIRMED.** 144/144 `phi_s` evaluations match between `main` and PR #185 to `8.33e-17`, with 0/6 permutation invariance failures (`max_diff = 0.00e+0`) on both versions.

## Performance (PR #185 vs `main`)

- **Runtime:** `6.84 s` (PR #185) vs `10.96 s` (`main`) -> **1.60x faster**.
- **Peak traced memory:** `5.27 MB` (PR #185) vs `15.29 MB` (`main`) -> **2.90x less memory**.
