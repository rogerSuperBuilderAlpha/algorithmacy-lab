# Hypotheses: Multi-Hop Intermediation Chains & Broker Dilution (`intermediation_chain_depth_n5`)

**Date:** 2026-12-18  
**Branch:** `study/dec18-intermediation-chain-n5`  
**Instrument:** Exact IIT 4.0 via PyPhi 4.0 (pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed).

## Motivation

Real algorithmic and organizational coordination rarely occurs in a single 3-node triad; it frequently traverses multi-hop intermediation chains `A <-> M1 <-> M2 <-> M3 <-> B` where endpoints `A` and `B` communicate only through stacked layers of brokers, platforms, or middle managers. This study tests how exact IIT-4.0 integrated information (`Φ_4`) and maximal-complex boundaries behave across multi-hop chains, asymmetric feedback, and shortcut topologies inside `n = 5` nodes `{A, M1, M2, M3, B}`.

## System Families & Parameter Grid

Nodes are indexed `0: A, 1: M1, 2: M2, 3: M3, 4: B`. All networks are conditionally independent synchronous Markov chains with channel flip noise `ε ∈ {0.0, 0.05, 0.15}`:
`P(X_i' = 1 | x) = (1 - ε) * q_i(x) + ε * (1 - q_i(x))`.

### Four Rule Classes
1. `copy_maj`: 2-input average `f(u, v) = 0.5 * (u + v)`; 3-input majority `f3(u, v, w) = 1[u + v + w >= 2]`.
2. `AND`: `f(u, v) = u * v`; `f3(u, v, w) = u * v * w`.
3. `XOR`: `f(u, v) = u ^ v`; `f3(u, v, w) = u ^ v ^ w`.
4. `noisy_or`: `f(u, v) = 1 - (1 - 0.85*u)(1 - 0.85*v)`; `f3(u, v, w) = 1 - (1 - 0.85*u)(1 - 0.85*v)(1 - 0.85*w)`.

### Four Topologies + Standalone Chain-Depth Ladder
1. **Standalone chain-depth ladder (`chain_depth`, `L ∈ {2, 3, 4, 5}`):** Pure bidirectional linear chains of length `L` (`L = 5` is `linear_sym`: `A <-> M1 <-> M2 <-> M3 <-> B`, endpoints copy their single neighbor, interior nodes apply `f(prev, next)`).
2. **Asymmetric directional chain (`asym_dir`, `β_back ∈ {0.0, 0.1, 0.25, 0.5, 0.75, 1.0}`):** Strong forward chain `A -> M1 -> M2 -> M3 -> B` with backward feedback weight `β_back`:
   - `q_A(x) = β_back * x_{M1} + (1 - β_back) * 0.5`
   - `q_{M_k}(x) = (1 - β_back) * x_prev + β_back * f(x_prev, x_next)`
   - `q_B(x) = x_{M3}`
   (At `β_back = 1.0`, coincides with `linear_sym`; at `β_back = 0.0`, strictly feedforward.)
3. **End-to-end bypass (`bypass_end`, `γ_end ∈ {0.0, 0.1, 0.25, 0.5, 0.75, 1.0}`):** Adds direct `A <-> B` shortcut to `linear_sym`:
   - `q_A(x) = (1 - γ_end) * x_{M1} + γ_end * f(x_{M1}, x_B)`
   - `q_B(x) = (1 - γ_end) * x_{M3} + γ_end * f(x_{M3}, x_A)`
   (At `γ_end = 1.0`, forms the symmetric 5-cycle `C_5`.)
4. **Skip-layer broker bypass (`bypass_mid`, `γ_mid ∈ {0.0, 0.1, 0.25, 0.5, 0.75, 1.0}`):** Adds direct `M1 <-> M3` shortcut bypassing `M2`:
   - `q_{M1}(x) = (1 - γ_mid) * f(x_A, x_{M2}) + γ_mid * f3(x_A, x_{M2}, x_{M3})`
   - `q_{M3}(x) = (1 - γ_mid) * f(x_{M2}, x_B) + γ_mid * f3(x_{M2}, x_B, x_{M1})`

For every `n = 5` system, we evaluate exact IIT-4.0 `sia()` across all 32 states and all 26 non-trivial subsets (`|S| >= 2`), recording `whole_phi_max`, `whole_phi_mean`, full tie-aware global maximal complexes (`top_ties`), unique full-chain maximal-complex rate, endpoint-exclusion rate, and `min_dircut_tv`.

## Falsifiable Hypotheses

- **H1 (Chain-depth dilution & local sub-triad capture):**
  (a) Across the 12 `linear_sym` (`L = 5`) systems, the full 5-node chain `{A, M1, M2, M3, B}` is the *unique* global maximal complex on **< 25%** of all positive-`Φ` states pooled.
  (b) Across standalone chain depths `L ∈ {2, 3, 4, 5}` at `ε = 0.05`, `whole_phi_max(L)` is strictly smaller at `L = 5` than at `L = 2` for at least **3 / 4** rule classes.

- **H2 (Feedback asymmetry threshold `β_back*`):**
  (a) At `β_back = 0.0`, `whole_phi_max == 0.0` on **12 / 12** `(rule, ε)` cells.
  (b) At `β_back = 0.10`, the full 5-node chain is the unique maximal complex on **0 / 12** cells.
  (c) Across `β_back ∈ {0.0, 0.1, 0.25, 0.5, 0.75, 1.0}`, `whole_phi_max` increases with `β_back` (Spearman `ρ >= 0.80`) in at least **9 / 12** `(rule, ε)` series.

- **H3 (End-to-end bypass beats skip-layer bypass):**
  At matched bypass weights `γ ∈ {0.5, 1.0}` across all 12 `(rule, ε)` cells (24 paired comparisons), `bypass_end` (`A <-> B`) produces strictly higher `whole_phi_max` than `bypass_mid` (`M1 <-> M3`) on at least **75% (≥ 18 / 24)** of pairs, and achieves a lower or equal restoration threshold `γ*` (smallest `γ` with `whole_phi_max > 0.10` bits) on at least **75%** of cells where either crosses.

- **H4 (Skip-layer `M1 <-> M3` broker-triangle capture trap):**
  At `γ_mid = 1.0`, subsets that exclude at least one endpoint (`A` or `B`)—such as the interior broker triangle `{M1, M2, M3}`—win or tie for the global maximal complex on **≥ 50%** of pooled positive-`Φ` states across the 12 `bypass_mid` cells, whereas at `γ_end = 1.0` (`C_5`), endpoint-excluding subsets win or tie on **< 25%** of pooled positive-`Φ` states.

- **H5 (Rule-class hierarchy & noise sensitivity):**
  At `ε = 0.0`, `XOR` achieves the highest `whole_phi_max` among the 4 rules in both `linear_sym` and `bypass_end(γ_end = 1.0)`, AND experiences a strictly larger fractional drop in `whole_phi_max` from `ε = 0.0` to `ε = 0.15` than both `copy_maj` and `noisy_or` in `bypass_end(γ_end = 1.0)`.

- **H6 (PyPhi 4.0 upstream audit on `n = 5` chains):**
  (a) `A <-> B` reversal symmetry holds to `< 1e-9` on 100% of positive `sia.phi > 0` evaluations, while PyPhi's negative `sia.phi` and/or `maximal_complex()` tie-breaking breaks reversal symmetry on **≥ 10%** of tested symmetric `n = 5` systems.
  (b) `min_dircut_tv <= 1e-12` has **0%** false negatives for `Φ_4 > 0` and positive Spearman correlation (`ρ >= 0.60`) with `whole_phi_max` across all `n = 5` systems.
  (c) Ascending-TV partition pre-ordering reduces median partition evaluations on strongly-connected `Φ_4 <= 0` chain states relative to PyPhi's default partition order.

## Explicit Controls

- **C1 (Broken middle link / decoupled `M2`):** Removing `M2`'s links (`q_{M2} = 0.5`, `M1` reads only `A`, `M3` reads only `B`) yields `whole_phi_max == 0.0` on **12 / 12** `(rule, ε)` systems and **0%** maximal complexes containing `M2` or spanning both `{A, M1}` and `{M3, B}`.
- **C2 (Exact `A <-> B` reversal symmetry on `Φ_4 > 0`):** Reversing node indices `(0,1,2,3,4) -> (4,3,2,1,0)` and state bits on symmetric topologies (`linear_sym`, `bypass_end`, `bypass_mid`) preserves every positive `sia.phi > 0` within `1e-9`.
