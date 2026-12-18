# Pre-Registered Hypotheses: `stochastic_link_dropout_n4`

**Study:** `stochastic_link_dropout_n4`  
**Date:** 2026-12-18  
**Engine:** Pinned PyPhi `b78d0e342` (`1.2.1.dev1470+gb78d0e342`), exact `pyphi.new_big_phi.sia()` (`PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`).

## Experimental Design

### Network Topology (`n = 4`, nodes `(H, A, R, O)`)
We study a strongly connected, recurrent 4-node oversight network:
- `H` (index 0): Human decision-maker
- `A` (index 1): AI system
- `R` (index 2): Regulator / auditor
- `O` (index 3): Outcome node

In the baseline active network (`p_drop = 0.0`), every node receives directed inputs from the other three nodes (loopless complete digraph `K_4`, in-degree 3 per node, zero self-loops). This guarantees:
1. Exact structural symmetry between `H` and `A` (swapping `H <-> A` is a graph automorphism).
2. Odd in-degree (3) on every node so `AND`, `XOR`, and `MAJ` (strict majority `sum >= 2`) are cleanly defined without tie ambiguity.
3. Strong connectivity is preserved even when both `H -> O` and `A -> O` are completely severed (`p_drop = 1.0`), because `R -> O` and `O -> {H, A, R}` remain intact.

### Stochastic Link Dropout Semantics
Severing a directed link `u -> O` marginalizes out input `u` with a maximum-entropy uniform `(0.5, 0.5)` distribution (exact IIT 4.0 noise-injection cut semantics):
```
P_severed(O = 1 | s) = 0.5 * P_active(O = 1 | s_{u=0}) + 0.5 * P_active(O = 1 | s_{u=1})
```
For dropout probability `p_drop in {0.0, 0.2, 0.4, 0.6, 0.8, 1.0}`, we construct the exact probabilistic mixture TPM across three dropout modes:
- `human_only` (`H -> O` drops): `(1 - p_drop) * TPM_active + p_drop * TPM_H_sev`
- `ai_only` (`A -> O` drops): `(1 - p_drop) * TPM_active + p_drop * TPM_A_sev`
- `symmetric_both` (`H -> O` and `A -> O` drop independently):  
  `(1 - p_drop)^2 * TPM_active + p_drop*(1 - p_drop) * TPM_H_sev + (1 - p_drop)*p_drop * TPM_A_sev + p_drop^2 * TPM_both_sev`

Because only `O`'s incoming links vary, conditional independence across nodes holds exactly in the state-by-node TPM. At `p_drop = 1.0`, the severed edge(s) are set to `0` in the connectivity matrix `cm`.

### Sweeps & Controls
- **Main sweep (`eps = 0.05`):** 3 rules (`AND`, `XOR`, `MAJ`) × 3 modes (`human_only`, `ai_only`, `symmetric_both`) × 6 `p_drop` values (`0.0, 0.2, 0.4, 0.6, 0.8, 1.0`) = 54 configurations, evaluated across all 16 states and all 11 non-singleton subsets (pairs, triples, quad) for exact whole-system `Φ_4` and winning-complex identification.
- **Corner noise sweep:** `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` × 3 rules × 2 modes (`human_only`, `symmetric_both`) × 3 dropout corners (`p_drop in {0.0, 0.4, 1.0}`).
- **C1 (Null control):** At `eps = 0.50`, clamped `Φ_4 == 0.0` (within `1e-12`) across all rules, modes, dropout levels, and states.
- **C2 (Relabeling invariance):** Permuting node indices `(H, A, R, O) -> (A, H, R, O)` and `(A, H, O, R)` on a systematic subset of configurations at `eps = 0.05` and `eps = 0.0`, logging both raw `sia.phi` and clamped `max(0.0, sia.phi)` discrepancies.
- **C3 (Engine integrity):** Verify `0/77` PyPhi `.py` files modified relative to pinned `b78d0e342`.

## Pre-Registered Hypotheses (H1–H6)

- **H1 (Monotonic decay of `Φ_4` with `p_drop`):** At `eps = 0.05`, mean clamped whole-system `Φ_4` is monotonically non-increasing across `p_drop in {0.0, 0.2, 0.4, 0.6, 0.8, 1.0}` (tolerance `1e-9` bits) in all 9/9 `(rule, mode)` series, and strictly lower at `p_drop = 1.0` than at `p_drop = 0.0` in all 9/9 series.
- **H2 (Symmetry between `human_only` and `ai_only` dropout):** At `eps = 0.05`, mean clamped `Φ_4` under `human_only` equals mean clamped `Φ_4` under `ai_only` within `1e-6` bits in all 18/18 `(rule, p_drop)` cells.
- **H3 (Threshold / phase-transition drop under `symmetric_both`):** Under `symmetric_both` at `eps = 0.05`:
  - (a) `Φ_4(symmetric_both, p_drop = 1.0) < 0.5 * Φ_4(human_only, p_drop = 1.0)` for all 3 rules (or both equal `0.0` within `1e-9` for `XOR`), and
  - (b) the steepest single-step drop `ΔΦ_4` across consecutive `p_drop` grid points accounts for at least `35%` of total decay `Φ_4(0.0) - Φ_4(1.0)` in at least 2 of the 3 rules.
- **H4 (Human `H` inclusion collapse under `human_only` dropout):** Under `human_only` at `eps = 0.05`, the fraction of states (out of 16) in which `H` belongs to the winning complex (maximum clamped `Φ` over all 11 subsets of size `>= 2`, ties broken by largest subset then lexicographic) drops by at least `25` percentage points from `p_drop = 0.0` to `p_drop = 1.0` in at least 2 of the 3 rules, AND `H` inclusion at `p_drop = 1.0` is strictly lower than `A` inclusion at `p_drop = 1.0` in at least 2 of the 3 rules.
- **H5 (Rule ordering resilience to dropout):** At `eps = 0.05` under `human_only` dropout, fractional whole-system retention `Φ_4(p_drop = 1.0) / Φ_4(p_drop = 0.0)` strictly follows `MAJ > AND > XOR`, and `XOR` collapses to `Φ_4(p_drop = 1.0) < 1e-6` bits across all 3 dropout modes.
- **H6 (PyPhi 4.0 upstream defects):** At least 5 distinct upstream PyPhi 4.0 defects are reproduced and logged in `results/pyphi_audit.json` with exact `file:line` references and live execution evidence during the study run.
