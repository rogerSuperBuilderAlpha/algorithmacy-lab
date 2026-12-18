# Hypotheses: Attention Bottlenecks & Algorithmic Feed Curation (`gatekeeper_attention_bottleneck_n5`)

**Preregistered before running any experiments.**

## System Model (`n = 5`)

We model a 5-node creator–feed–user ecosystem with binary nodes `(C1, C2, C3, F, U)` (indices `0, 1, 2, 3, 4`, PyPhi little-endian state ordering):

- **Creators `C1, C2, C3`** (`0` = baseline output, `1` = active/high-signal output) react to user engagement `U` (and in a secondary feedback condition, also to the feed's trending signal `F`).
- **Algorithmic Feed `F`** (`0` = baseline feed, `1` = amplified/promoted feed) aggregates `(C1, C2, C3)` under four curation regimes.
- **User `U`** (`0` = passive, `1` = engaged) reacts to the feed `F`.

Every transition probability is constructed as an exact conditionally independent state-by-node TPM with baseline execution noise `ε = 0.05` (so all `2^5 = 32` states are strictly reachable and directly comparable across regimes), supplemented by an exact deterministic (`ε = 0.0`) anchor block on reachable states:

1. **User update**: `P(U' = 1 | s) = (1 - 2ε) · F + ε`.
2. **Creator updates** (strictly symmetric across `C1, C2, C3`):
   - Primary mode `user_only`: `P(C_i' = 1 | s) = (1 - 2ε) · U + ε`.
   - Secondary mode `user_and_feed`: `P(C_i' = 1 | s) = (1 - 2ε) · (0.5 U + 0.5 F) + ε`.
3. **Feed update**: `P(F' = 1 | s) = (1 - 2ε) · q_F(C1, C2, C3) + ε`, under four curation regimes:
   - **`WinnerTakeAll_Top1`**: `q_F = α · C1 + ((1 - α)/2) · (C2 + C3)`, sweeping `α ∈ {1/3, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95, 1.0}` (`α = 1/3` is symmetric uniform curation; `α = 1.0` starves `C2, C3` completely).
   - **`Trending_Majority`**: `q_F = I[C1 + C2 + C3 >= 2]` (2-of-3 consensus).
   - **`Diversity_Parity`**: `q_F = (C1 + C2 + C3) mod 2 = C1 XOR C2 XOR C3` (complementary/novel contrast).
   - **`Softmax_Exploration`**: Fixed creator baseline scores `s = (1.0, 0.5, 0.0)`, attention weights `w_i(T) = exp(s_i / T) / sum_j exp(s_j / T)`, `q_F = sum_i w_i(T) · C_i`, sweeping `T ∈ {0.05, 0.15, 0.30, 0.50, 0.80, 1.50, 3.00, 10.0}`.

For every configuration, we compute exact IIT-4.0 `Φ_4` (`pyphi.new_big_phi.sia`) on the full 5-node system **and** all 26 non-trivial subsets (`|S| >= 2`: 10 dyads, 10 triads, 5 quads, 1 pentad) across all 32 states (or all reachable states at `ε = 0.0`), using `infer_cm()` for the connectivity matrix (with an explicit audit comparing `cm=None` vs `infer_cm()`).

## Falsifiable Quantitative Hypotheses

- **H1 (Winner-Take-All Collapse into `{C1, F, U}` Triad):** In `WinnerTakeAll_Top1` (`user_only`, `ε = 0.05`), increasing concentration `α` from `1/3` to `1.0` monotonically decreases mean `max(0, Φ_4(full))` (Spearman `ρ <= -0.90`), drives `Φ_4(full) = 0` on 100% of states at `α = 1.0`, and causes the favored triad `{C1, F, U}` to become the unique maximal complex on `>= 50%` of all 32 states by `α >= 0.75` (and 100% of positive-`Φ` states at `α = 1.0`), strictly excluding `C2` and `C3`.
- **H2 (`Diversity_Parity` Sustains 5-Node Integration Where `Trending_Majority` Collapses):** At `ε = 0.05` (`user_only`), `Diversity_Parity` (`XOR`) achieves strictly higher mean `max(0, Φ_4(full))` than `Trending_Majority` (`MAJ`) by at least `2.0×`, and sustains the full 5-node ecosystem `{C1, C2, C3, F, U}` as the unique maximal complex on `>= 25%` of all 32 states, whereas `Trending_Majority` sustains the unique 5-node complex on `<= 10%` of states (collapsing predominantly to `{F, U}` or sub-triads).
- **H3 (Direct Feed-to-Creator Feedback Amplifies Subcore Capture Over 5-Node Integration):** Switching from `user_only` to `user_and_feed` (`C_i` responds to `0.5 U + 0.5 F`) reduces mean `max(0, Φ_4(full))` across all three symmetric regimes (`Trending_Majority`, `Diversity_Parity`, `WinnerTakeAll_Top1(α=1/3)`) and increases the share of positive-`Φ` states captured by `|S| <= 3` subcores (`{C_i, F}` or `{C_i, F, U}`).
- **H4 (Interior Optimal Exploration Temperature `T*` in `Softmax_Exploration`):** Across `T ∈ {0.05, 0.15, 0.30, 0.50, 0.80, 1.50, 3.00, 10.0}` (`user_only`, `ε = 0.05`), mean `max(0, Φ_4(full))` exhibits a strict interior maximum at some `T* ∈ (0.15, 3.00)` that exceeds both extreme endpoints (`T = 0.05` and `T = 10.0`) by at least `10%`, rather than increasing monotonically toward the uniform exploration limit `T -> infinity`.
- **H5 (Deterministic Anchor Alignment):** At `ε = 0.0` (`user_only`, evaluated across reachable states), the peak 5-node integration ranking `Diversity_Parity > Trending_Majority > WinnerTakeAll_Top1(α=1.0) = 0` matches `ε = 0.05`, and `WinnerTakeAll_Top1(α=1.0)` collapses exclusively to `{C1, F, U}` with zero `C2`/`C3` membership under both `ε = 0.0` and `ε = 0.05`.
- **H6 (PyPhi 4.0 Upstream Audit on `n = 5` Bottleneck TPMs):** On our `n = 5` winner-take-all and softmax TPMs, PyPhi 4.0 (`b78d0e342`) exhibits at least two concrete, reproducible upstream issues among: (a) negative `sia.phi` values breaking exact `C1/C2/C3` permutation invariance on symmetric regimes, (b) silent tie-breaking in `maximal_complex()` breaking `C1/C2/C3` permutation invariance on tied subcores, and (c) `>= 5×` partition-evaluation slowdown when `Network(tpm, cm=None)` is used instead of `infer_cm()` on starved `WinnerTakeAll_Top1(α=1.0)` TPMs.

## Explicit Controls

- **C1 (Decoupled User Control):** Setting `P(U' = 1 | s) = 0.5` (user ignores feed `F`) across all 4 regimes (`WTA α=0.65`, `Trending_Majority`, `Diversity_Parity`, `Softmax T=0.50`) must yield `Φ_4(full) = 0.0` on 100% of states (128/128) and zero `U` membership in any positive-`Φ` maximal complex.
- **C2 (Symmetric `C1/C2/C3` Permutation Invariance Control):** On symmetric regimes (`Trending_Majority`, `Diversity_Parity`, `WTA α=1/3`), applying the cyclic permutation `(C1, C2, C3) -> (C2, C3, C1)` and swap `(C1, C2, C3) -> (C2, C1, C3)` must preserve all positive `Φ_4(full) > 0` values to within `1e-12` across all 32 states; any discrepancy on `Φ_4 <= 0` or `maximal_complex()` tie-breaking is logged directly into `results/pyphi_audit.json`.
- **C3 (Analytical `α = 1.0` Starvation Control):** At `WinnerTakeAll_Top1(α = 1.0)`, `C2` and `C3` have zero causal effect on `F`, so `Φ_4(full) = 0.0` must hold on 100% of states and zero maximal complexes may include `C2` or `C3`.

## Software Disclosure

All exact IIT-4.0 calculations use PyPhi 4.0 (`1.2.1.dev1470+gb78d0e342`) in `/workspace/obgs-venv/bin/python` with the local `graphillion` stub (which does not affect `sia()` or subset `Φ_4` computations under default `partition_scheme="BI"`).
