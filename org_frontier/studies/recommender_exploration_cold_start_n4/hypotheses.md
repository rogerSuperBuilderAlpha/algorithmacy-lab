# Pre-Registered Hypotheses: Recommender Cold-Start, Exploration-Exploitation & Creator Visibility (n = 4)

**Study**: `org_frontier/studies/recommender_exploration_cold_start_n4`  
**Branch**: `study/dec18-recommender-cold-start-n4`  
**Date**: 2026-12-18 (written and committed before any experiment in this study was run)  
**Instrument**: Exact IIT 4.0 whole-system `sia` via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`, `/workspace/obgs-venv/bin/python`, default `PRECISION = 13`). The unused `graphillion` helper is replaced by a stub; this is disclosed in the study artifacts.

---

## 1. Research Question

Recommender systems face a cold-start problem: a niche creator `C` with no engagement history is invisible to a bandit `R` that exploits a popularity prior `P`. Does raising the bandit's exploration rate integrate the niche creator into the recommender ecosystem, or does the ecosystem fragment? And does a direct creator-user subscription / RSS channel re-integrate the creator through the recommender, or does it disintermediate the recommender into a direct `{U, C}` dyad?

## 2. System Definition (n = 4)

Binary nodes `(U, C, R, P)` indexed `(0, 1, 2, 3)`:

- `U` (node 0): **User** (engagement with recommended / subscribed content)
- `C` (node 1): **Niche Creator** (cold-start creator with no popularity history)
- `R` (node 2): **Recommender Bandit** (ranking / exposure decision)
- `P` (node 3): **Popularity Prior** (accumulated popularity signal)

### Parameters

- **Bandit exploration rate**: `e_exp in {0.0, 0.25, 0.5, 0.75, 1.0}`. At `e_exp = 0` the bandit exploits only the popularity prior (`P, U -> R -> U`); as `e_exp` rises it shifts exposure toward niche creator `C`.
- **Direct creator-user subscription / RSS channel**: `d in {0.0, 0.25, 0.5, 0.75, 1.0}`, a direct `U <-> C` link bypassing `R`.
- **Ranking / engagement rule** `g(a, b)`:
  - `AND`: `1` if `a = b = 1`, else `0`
  - `XOR`: `a XOR b`
  - `MAJ`: `0.5 * (a + b)` (2-input linear average)
- **Noise**: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` via `noisy(q, eps) = eps + (1 - 2 * eps) * q`. Main grid: `eps = 0.05`.

### Transition Equations (State-by-Node TPM, little-endian order)

For current state `(s_U, s_C, s_R, s_P) in {0, 1}^4`:

1. **Recommender Bandit `R`**: `q_R = (1 - e_exp) * g(s_P, s_U) + e_exp * g(s_C, s_U)`
2. **User `U`**: `q_U = (1 - d) * s_R + d * g(s_R, s_C)`
3. **Niche Creator `C`**:
   - if `e_exp = 0` and `d = 0`: `q_C = 0.5` (cold start: `C` is never exposed and has no subscribers, so `C` has no incoming or outgoing edges)
   - otherwise: `vis = 1 - (1 - e_exp) * (1 - d)`, `inner = (e_exp * g(s_U, s_R) + d * s_U) / (e_exp + d)`, `q_C = vis * inner + (1 - vis) * 0.5`
4. **Popularity Prior `P`**: `q_P = (1 - e_exp) * g(s_U, s_P) + e_exp * 0.5` (at `e_exp = 1`, `P` receives no input and `R` no longer reads `P`, so `P` is decoupled)

Then `P(X' = 1 | s) = noisy(q_X, eps)` for each node `X`.

### Exact Computation Protocol

- For every cell, evaluate all `16` states x all `11` candidate subsystems with `|S| >= 2` using exact IIT 4.0 `new_big_phi.sia`. Subsystems that are not strongly connected in the inferred `cm` are reducible and recorded as `sia.phi = 0`.
- Connectivity is inferred from the TPM with tolerance `atol = 1e-12` (raw `ExplicitTPM.infer_cm()` and `cm = None` are benchmarked separately in the audit).
- The maximal complex per state is the subset attaining `max_S max(0, sia.phi(S))`. States are *positive* if this maximum is `> 1e-12`. Ties (within `1e-9`) are detected explicitly: a subset "wins including ties" if it is among the tied winners; a node is *included* in a state if it belongs to any tied winner. Rates are shares of all `16` states unless stated "of positive states".
- `mean_pos_phi_4 = mean over 16 states of max(0, Phi_4)`.

### Experimental Grids

- **Main grid**: `5 (e_exp) x 5 (d) x 3 (rules) = 75` cells at `eps = 0.05`.
- **Noise sweep**: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` x `3` rules x anchor cells `(e_exp, d) in {(0, 0), (0.5, 0), (1, 0), (0, 0.5), (0, 1), (0.5, 0.5)}` = `90` cells.
- **Control C1 (C-decoupled cold-start)**: `e_exp = 0, d = 0` x `3` rules x `5` noise levels (subset of noise sweep).
- **Control C2 (relabeling invariance)**: cyclic permutation `(U, C, R, P) -> (C, R, P, U)` on cells `(e_exp, d) in {(0.25, 0.25), (0.5, 0.5), (0.75, 0.25)}` x `3` rules at `eps = 0.05` (9 networks, 144 state pairs), comparing `Phi_4`.
- **Control C3 (high-noise collapse)**: all `eps = 0.50` cells of the noise sweep (18 cells).

Total unique systems: `75 + 90 - 15 = 150` (the `eps = 0.05` anchor cells overlap the main grid); up to `150 x 176 = 26,400` `sia` evaluations, plus control and audit probes.

---

## 3. Pre-Registered Controls

- **C1 (C-decoupled cold-start control)**: In every `e_exp = 0, d = 0` cell (3 rules x 5 noise levels), `C` has no incoming or outgoing edges in the inferred `cm`, `C` inclusion in maximal complexes is `0.0%`, the unique 4-node win rate is `0.0%`, and `max(0, Phi_4) = 0` in all 16 states.
- **C2 (Relabeling invariance on untied positive states)**: Across the 9 relabeled networks, every state pair where `Phi_4 > 0` and the original `system_state` has no cause/effect tie satisfies `|Phi_4(orig) - Phi_4(perm)| <= 1e-12`. Tied positive states and negative-`Phi` pairs are recorded separately for the audit.
- **C3 (High-noise collapse at eps = 0.50)**: In every `eps = 0.50` cell, every node output is identically `0.5`, the inferred `cm` has `0` edges, and every subset has `max(0, sia.phi) = 0` in every state.

---

## 4. Pre-Registered Hypotheses (H1-H6)

- **H1 (Pure exploitation expels the niche creator)**: At `(e_exp = 0, d = 0)`, `C` inclusion in maximal complexes is `0.0%` in all 3 rules, and `{U, R, P}` + `{R, P}` (including ties) together capture at least `50%` of positive states in every rule.
  - *Falsified* if `C` inclusion `> 0%` in any rule, or if `{U, R, P}` + `{R, P}` capture `< 50%` of positive states in any rule.

- **H2 (Moderate exploration gives an interior peak in 4-node integration)**: At `d = 0`, along `e_exp in {0.0, 0.25, 0.5, 0.75, 1.0}`, `mean_pos_phi_4` attains its maximum at an interior value `e_exp in {0.25, 0.5, 0.75}`, and that maximum strictly exceeds both `mean_pos_phi_4(e_exp = 0)` and `mean_pos_phi_4(e_exp = 1)`, in all 3 rules.
  - *Falsified* if in any rule the maximum is at an endpoint or is not strictly above both endpoints.

- **H3 (Direct subscription rescues C via {U, C} disintermediation, not 4-node integration)**: At `e_exp = 0`, raising `d` from `0` to `1` raises `C` inclusion to at least `50%` at `(0, 1)` in every rule; and at `(e_exp = 0, d = 1)`, `{U, C}` (including ties) wins a strictly larger share of states than `{U, C, R, P}` (including ties) in every rule; and `{U, C}` wins at least `50%` of positive states at `(0, 1)` in every rule.
  - *Falsified* if any of these three conditions fails in any rule.

- **H4 (XOR parity dominance on 4-node integration)**: Across the main grid cells with `e_exp > 0` or `d > 0`, `XOR` has strictly higher grand-mean `mean_pos_phi_4` and strictly higher mean unique 4-node win rate than both `AND` and `MAJ`.
  - *Falsified* if `AND` or `MAJ` matches or exceeds `XOR` on either metric.

- **H5 (Noise robustness)**: (a) The H1 cold-start expulsion holds at `eps in {0.01, 0.05, 0.15, 0.30}`: `C` inclusion `= 0%` at `(0, 0)` in all 3 rules. (b) At each `eps in {0.01, 0.05, 0.15, 0.30}`, the mean over rules of `mean_pos_phi_4` at `(0.5, 0)` is strictly greater than at both `(0, 0)` and `(1, 0)`. (c) At each `eps in {0.01, 0.05, 0.15, 0.30}`, `{U, C}` (including ties) beats `{U, C, R, P}` (including ties) in state share at `(0, 1)` for a majority of rules.
  - *Falsified* if any of (a), (b), (c) fails at any listed noise level.

- **H6 (PyPhi 4.0 upstream audit — standing rule)**: Instrumenting these experiments against pinned PyPhi 4.0 (`b78d0e342`) will document at least 3 distinct, reproducible upstream issues with exact `file:line` citations, drawn from: `cm = None` default bypassing `is_strong()`, negative `sia.phi` and relabeling breaks, `maximal_complex()` tie-dropping / `NullPhiStructure`, `system_state` tie-breaking, `infer_cm()` / `infer_edge()` exact-comparison ghost edges, `PRECISION` sensitivity, and serialization / API ergonomics.
  - *Falsified* if fewer than 3 reproducible upstream issues are documented with exact `file:line` references.
