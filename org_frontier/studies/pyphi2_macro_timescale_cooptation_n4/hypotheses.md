# Pre-Committed Hypotheses — Macro Coarse-Graining and Timescale Emergence in Cooptation Regimes (n = 4)

**Study path:** `org_frontier/studies/pyphi2_macro_timescale_cooptation_n4/`
**Date:** 2026-12-28
**PyPhi target:** `wmayner/pyphi` `main` at `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`), cross-checked against PR #185 (`20f48af6`).

## Model

Four 4-node cooptation networks (`coercive_and`, `blackmail_asym`, `inspirational_maj`, `reasoned_xor`) at noise `eps in {0.05, 0.15, 0.30}`. For each network and engaged state `(1, 1, 1, 1)` and `(1, 0, 1, 0)`:
1. Compute micro `phi_s` at `t = 1`.
2. Compute iterated timescale TPMs at `t = 2` via `pyphi.timescale.dense_time` and check conditional independence via `pyphi.timescale.run_tpm`.
3. Run `pyphi.macro.complexes` under both `mappings="FAMILIES"` (default) and `mappings="EXHAUSTIVE"` (with `max_update_grain=1`), comparing the winning complex `phi_s` against micro `phi_s`.
4. Audit state-relabeling invariance (`0 <-> 1` on unit 0) for `macro.complexes` under both `FAMILIES` and `EXHAUSTIVE`.

## Hypotheses

- **H1 (Conditional dependence at `t = 2`):** Iterating coupled 4-node cooptation networks by `t = 2` steps produces conditionally dependent TPMs (`ConditionallyDependentError` in `run_tpm`) while `dense_time(sbs, 2)` remains a valid stochastic matrix (rows sum to 1, entries in `[0, 1]`).
- **H2 (Macro vs micro complex comparison):** Under `EXHAUSTIVE` mappings, macro complex search finds `max_complex_phi >= micro_phi - 1e-6` on every network/state.
- **H3 (FAMILIES vs EXHAUSTIVE relabeling sensitivity):** `mappings="FAMILIES"` can change winning complex `phi` under single-unit `0 <-> 1` relabeling because count/threshold families break label symmetry, whereas `mappings="EXHAUSTIVE"` is relabeling-invariant on PR #185 (`0` failures).
