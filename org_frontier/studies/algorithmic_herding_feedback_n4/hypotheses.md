# Hypotheses: Algorithmic Herding vs. Personalization in a 4-Node Recommender System (`algorithmic_herding_feedback_n4`)

**Preregistered before writing or running study code.**
**Date:** 2026-12-17
**Branch:** `study/dec17-algo-herding-n4`
**Target system:** 4-node binary recommender-mediated social system `{U1, U2, R, C}` (nodes `0, 1, 2, 3`: User 1, User 2, Recommender, Shared Trend/Feed) evaluated under exact IIT-4.0 PyPhi (`b78d0e342`).

---

## 1. Parametric 4-Node TPM Family

Each state is a binary tuple `(u1, u2, r, c) ∈ {0, 1}^4` (16 states, PyPhi little-endian ordering). Next-step nodes are conditionally independent given the current state. Let `maj3(a, b, c) = 1` if `a + b + c >= 2` else `0`.

With **personalization** `p ∈ [0, 1]`, **popularity/herding feedback** `h ∈ [0, 1]`, and **algorithmic exploration noise** `ε ∈ {0.0, 0.05, 0.15, 0.30}`:

- **Noiseless target probabilities:**
  - `q_U1(u1, u2, r, c) = (1 - h) * (0.5 * p * u1 + (1 - 0.5 * p) * r) + h * c`
  - `q_U2(u1, u2, r, c) = (1 - h) * (0.5 * p * u2 + (1 - 0.5 * p) * r) + h * c`
  - `q_R(u1, u2, r, c)  = p * maj3(u1, u2, r) + (1 - p) * c`
  - `q_C(u1, u2, r, c)  = h * maj3(u1, u2, r) + (1 - h) * c`
- **Exploration noise `ε` applied to the algorithmic nodes `R` and `C`:**
  - `P(U1' = 1) = q_U1`
  - `P(U2' = 1) = q_U2`
  - `P(R'  = 1) = (1 - ε) * q_R + ε * 0.5`
  - `P(C'  = 1) = (1 - ε) * q_C + ε * 0.5`

**Grid:** `p ∈ {0.0, 0.25, 0.5, 0.75, 1.0}` × `h ∈ {0.0, 0.25, 0.5, 0.75, 1.0}` × `ε ∈ {0.0, 0.05, 0.15, 0.30}` (100 parametric cells), plus two explicit deterministic structural controls outside the parametric family:
- **`B1_exogenous_broadcast`**: `(p = 0, h = 0, ε = 0)` — deterministic feedforward cascade `C -> R -> {U1, U2}` with inert self-holding `C`.
- **`B2_herding_lockstep`**: `(p = 0, h = 1, ε = 0)` — pure echo/herding lockstep (`U1' = U2' = R' = c, C' = maj3(u1, u2, r)`).
- **`B3_siloed_dyads`**: deterministic disconnected personalized dyads `U1' = r, R' = u1, U2' = c, C' = u2`.
- **`B4_balanced_tetradic`**: deterministic joint curation `U1' = r, R' = u1 XOR c, C' = u2 XOR r, U2' = c`.

For every cell and every state `s ∈ {0, 1}^4`, we compute exact IIT-4.0 `sia` on all 11 subsets of size `>= 2` (6 dyads, 4 triads, 1 tetrad), tie-aware `top_ties` (within `1e-9` of `top_phi`), whole-system `whole_phi`, MIP structure, and exact Markov-chain stationary / Cesàro-limit occupancy `π(s)`.

---

## 2. Falsifiable Hypotheses (H1–H6)

- **H1 (Pure personalization splits the 4-node system):**
  Along the no-herding boundary `h = 0.0` (all 20 cells across `p ∈ {0, 0.25, 0.5, 0.75, 1.0}`, `ε ∈ {0, 0.05, 0.15, 0.30}`), `max_s whole_phi(s) == 0.0`. At pure personalization `(p = 1.0, h = 0.0, ε = 0.0)`, the full 4-node system is never a maximal complex (`0/16` states), and strictly dyadic maximal complexes (`{U1, R}` and/or `{U2, R}` only, with no 3-node or 4-node subset in `top_ties`) account for at least 50% of positive-`Φ` states.

- **H2 (Extreme herding lockstep collapses `Φ_whole` and shrinks the maximal complex):**
  At pure herding `(p = 0.0, h = 1.0, ε = 0.0)`, stationary-weighted `E_π[Φ_whole] == 0.0` (exact collapse on the lockstep fixed points `(0,0,0,0)`, `(1,1,1,1)` and 2-cycle `(0,0,0,1) <-> (1,1,1,0)`), and `0/16` states have `{U1, U2, R, C}` as the unique maximal complex. In all states with `top_phi > 0`, `top_ties` consists exclusively of subsets of size `<= 3` (with `{R, C}` or user-trend dyads dominating).

- **H3 (Intermediate mixed-curation window produces peak `Φ_whole` and unique 4-node integration):**
  At `ε = 0.0`, the interior mixed-curation block `(p, h) ∈ {0.25, 0.5, 0.75}^2` achieves a peak uniform-mean `Φ_whole` that exceeds all four corners `(p, h) ∈ {0, 1}^2` by at least `0.05` bits, and at that peak interior cell, the full 4-node system `{U1, U2, R, C}` is the **unique** maximal complex (`top_ties == ["U1U2RC"]`) in at least 25% (`>= 4/16`) of states.

- **H4 (Moderate exploration noise rescues full-system integration from extreme herding):**
  At extreme herding `(p = 0.0, h = 1.0)`, injecting moderate exploration noise `ε ∈ {0.05, 0.15}` strictly increases stationary-weighted `E_π[Φ_whole]` relative to `ε = 0.0` by at least `0.01` bits, by perturbing trajectories out of the absorbing lockstep states into disagreement states.

- **H5 (Exploration noise monotonically degrades `Φ_whole` inside the mixed-curation interior):**
  Across all 9 interior cells `(p, h) ∈ {0.25, 0.5, 0.75}^2`, uniform-mean `Φ_whole` is monotonically non-increasing in `ε` (`ε = 0.0 >= 0.05 >= 0.15 >= 0.30` with tolerance `1e-9`), and at the `ε = 0` peak interior cell, `ε = 0.30` reduces uniform-mean `Φ_whole` by at least 50%.

- **H6 (Ergodic lockstep concentration separates herding from mixed curation):**
  At high herding and low noise (`h = 1.0, ε ∈ {0.0, 0.05}`, all `p`), stationary lockstep occupancy satisfies `P_π(u1 == u2) > 0.75` and the stationary-to-uniform ratio `E_π[Φ_whole] / mean_uniform[Φ_whole]` (for cells with `mean_uniform[Φ_whole] > 1e-9`) is `< 0.50`; whereas at balanced mixed curation `(p = 0.5, h = 0.5, ε = 0.05)`, the ratio `E_π[Φ_whole] / mean_uniform[Φ_whole]` remains `>= 0.75`.

---

## 3. Controls & PyPhi Audit Checks (C1–C3)

- **C1 (Deterministic structural boundary controls):**
  - `B1_exogenous_broadcast` (`p = 0, h = 0, ε = 0`): `max_whole_phi == 0.0` and `max_subset_phi == 0.0` across all 16 states.
  - `B3_siloed_dyads`: `max_whole_phi == 0.0` across all 16 states, and `top_ties == ["U1R", "U2C"]` in all 16 states.
  - `B4_balanced_tetradic`: `whole_phi > 0` and `top_ties == ["U1U2RC"]` in all 16 states.
- **C2 (Exact TPM symmetries & PyPhi symmetry audit):**
  Every parametric TPM is verified to satisfy `U1 <-> U2` exchange symmetry and `0 <-> 1` spin-flip symmetry to `< 1e-15`. We audit PyPhi's `whole_phi` and `top_phi` for any symmetry violations (`> 1e-9`), negative `Φ` values, silent `maximal_complex()` tie-dropping, `system_state` tie spread, and runtime bottlenecks, recording exact PyPhi file/line locations and minimal reproducers in `results/pyphi_audit.json`.
- **C3 (Markov normalization & stationarity):**
  Every `16 × 16` state-by-state transition matrix has row sums `1.0 ± 1e-14`, and every stationary / Cesàro-limit distribution `π` satisfies `‖π P - π‖_1 < 1e-12`.
