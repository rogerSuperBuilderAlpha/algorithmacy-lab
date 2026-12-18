# Pre-registered hypotheses — O03 n=4 construct boundary (algorithmacy vs. directive management)

Pre-committed before writing or running any computation in `study.py`.

## Background and scope

Wave 1 (`org_frontier/studies/o03_construct_boundary/`, PR #1569) proved at `n = 3` that exact IIT-4.0
algorithmacy (`Φ_MIP > 1e-9` over reachable states with full `{W, S, C}` core) is strictly non-equivalent to
directive algorithmic management (`D2`, `W'=S, C'=S`): 56 non-directive joint-determination systems achieved
full-core `Φ > 0`, 10/16 two-sided directive hubs collapsed to `Φ = 0`, and 36/120 one-sided binding (`D1`)
forms still achieved full-core `Φ > 0`.

This follow-up tests whether that construct boundary persists at **`n = 4`** across two distinct organizational
architectures:

1. **Architecture A — 3 parties + 1 platform `S`:** `(P1, P2, P3, S)` (indices `0, 1, 2, 3`).
2. **Architecture B — 2 parties + 2 bidirectionally coupled mediators:** `(W, S1, S2, C)` (indices `0, 1, 2, 3`),
   testing whether splitting the platform into two coupled algorithms alters the construct boundary or allows an
   algorithmic `{S1, S2}` sub-core to capture the major complex.

Exact IIT-4.0 calculations use PyPhi pinned at `b78d0e342` (`/workspace/obgs-venv/bin/python`, one-file stub
`graphillion` disclosed). Every deterministic system is evaluated over all reachable states (`reachable_states`)
using `new_big_phi.sia` for whole-system `Φ` and `new_big_phi.irreducible_complexes` to capture both raw
`maximal_complex` (first maximum in PyPhi generator order) and tie-aware `top_ties` (all irreducible subsystems
within `1e-9` of the per-state maximum `Φ`).

## Structural families tested (276 deterministic `n = 4` systems)

### Canonical rule sets

- **`ALL_F3_RULES` (12 three-argument platform rules `f(P1, P2, P3)`):**
  - Constant (1): `CONST_0` (`0`)
  - Unilateral (1): `PROJ_P1` (`P1`)
  - Pairwise-only / dummy `P3` (2): `PAIR_AND` (`P1 ∧ P2`), `PAIR_XOR` (`P1 ⊕ P2`)
  - **`JOINT3_RULES` (8 all-3-parties-live joint rules):**
    - Symmetric monotone (4): `AND3`, `OR3`, `MAJ3` (`P1+P2+P3 >= 2`), `NAND3`
    - Symmetric parity (2): `XOR3`, `XNOR3`
    - Asymmetric joint (2): `VETO_12_NOT3` (`P1 ∧ P2 ∧ ¬P3`), `WEIGHTED_211_Q2` (`2*P1 + P2 + P3 >= 2`)
- **`G2_RULES` (6 canonical two-argument joint rules `g(a, b)`):**
  `AND`, `OR`, `NAND`, `XOR`, `XNOR`, `A_AND_NOT_B`.
- **`G2_SUBSET` (4 rules):** `AND`, `OR`, `XOR`, `A_AND_NOT_B`.

### Architecture A: 3 parties + 1 platform `(P1, P2, P3, S)` (152 systems)

- **`A-D3` (All-sided directive hub, 12 systems):** `P1' = S`, `P2' = S`, `P3' = S`, `S' = f(P1, P2, P3)`
  across all 12 `ALL_F3_RULES`.
- **`A-D2` (Two-sided partial directive binding, 16 systems):** `P1' = S`, `P2' = S`, `P3' = g(P3, S)`,
  `S' = f(P1, P2, P3)` for `f ∈ JOINT3_RULES` (8) × `g ∈ {AND, XOR}` (2).
- **`A-D1` (One-sided partial directive binding, 16 systems):** `P1' = S`, `P2' = g(P2, S)`, `P3' = g(P3, S)`,
  `S' = f(P1, P2, P3)` for `f ∈ JOINT3_RULES` (8) × `g ∈ {AND, XOR}` (2).
- **`A-ND-Auto` (Non-directive autonomous strict mediation, 48 systems):** no direct party–party links;
  `Pi' = g(Pi, S)` for `i = 1, 2, 3`, `S' = f(P1, P2, P3)` across `f ∈ JOINT3_RULES` (8) × `g ∈ G2_RULES` (6).
- **`A-ND-Peer` (Non-directive peer ring + co-determining `S`, 48 systems):** direct peer ring
  `P1' = g(P3, S)`, `P2' = g(P1, S)`, `P3' = g(P2, S)`, `S' = f(P1, P2, P3)` across `f ∈ JOINT3_RULES` (8)
  × `g ∈ G2_RULES` (6).
- **`A-ND-Cycle` (Non-directive routed 4-node cycle, 12 systems):**
  - `A-ND-Cycle-Pure` (4 systems): `P1' = ±P2, P2' = ±P3, P3' = ±S, S' = ±P1` with 0, 1, 2, or 3 edge negations.
  - `A-ND-Cycle-Joint` (8 systems): `P1' = P2, P2' = P3, P3' = S, S' = f(P1, P2, P3)` across `f ∈ JOINT3_RULES`.

### Architecture B: 2 parties + 2 coupled mediators `(W, S1, S2, C)` (124 systems)

- **`B-Dir-Facing` (Directive facing dual-mediator stack, 36 systems):** `W' = S1`, `C' = S2`,
  `S1' = f1(W, S2)`, `S2' = f2(C, S1)` across `(f1, f2) ∈ G2_RULES × G2_RULES`.
- **`B-Dir-Broadcast` (Directive broadcast dual-mediator stack, 16 systems):** `W' = S2`, `C' = S2`,
  `S1' = f1(W, S2)`, `S2' = f2(C, S1)` across `(f1, f2) ∈ G2_SUBSET × G2_SUBSET`.
- **`B-ND-Auto` (Non-directive autonomous dual-mediator, 36 systems):** no direct `W ↔ C` edge;
  `W' = g(W, S1)`, `C' = g(C, S2)`, `S1' = f(W, S2)`, `S2' = f(C, S1)` across `(f, g) ∈ G2_RULES × G2_RULES`.
- **`B-ND-Peer` (Non-directive peer + coupled dual-mediator, 36 systems):** direct `W ↔ C` channel;
  `W' = g(C, S1)`, `C' = g(W, S2)`, `S1' = f(W, S2)`, `S2' = f(C, S1)` across `(f, g) ∈ G2_RULES × G2_RULES`.

## Validation controls

- **`C1` (`n = 3` classifier anchors):** `factoring_control` -> dyadic (`Φ = 0`); `irreducible_control` ->
  triadic (`Φ > 0`, core `{W, S, C}`).
- **`C2` (`n = 3` O03 Wave 1 anchors):** directive conjunctive hub (`W'=S, S'=W∧C, C'=S` -> `Φ = 2.0`,
  core `{W, S, C}`) and transparent CMC convey (`W'=C, S'=W, C'=W` -> `Φ = 0`).

## Pre-registered hypotheses

- **H1 (Directive collapse persists at `n = 4` in Architecture A):** In `A-D3` (12 systems), at least 6/12
  systems collapse to `max_whole_phi == 0`, and at most 6/12 retain `max_whole_phi > 0`.
- **H2 (Partial directive binding remains inside the irreducible form at `n = 4`):** At least 4/16 (`>= 25%`)
  of `A-D2` systems and at least 4/16 (`>= 25%`) of `A-D1` systems achieve `max_whole_phi > 0` with the full
  4-node set `{P1, P2, P3, S}` in `top_ties` at their best reachable state.
- **H3 (Non-directive autonomous strict mediation survives at `n = 4`):** In `A-ND-Auto` (48 systems, zero
  direct party–party links and zero directive obedience), at least 8/48 systems achieve `max_whole_phi > 0` with
  full `{P1, P2, P3, S}` in `top_ties` at their best reachable state.
- **H4 (Peer-ring sub-core competition sharpens at `n = 4`):** In `A-ND-Peer` (48 systems), at least 24/48
  systems achieve `max_whole_phi > 0`, but strictly fewer than 50% of those `whole_phi > 0` systems have
  `{P1, P2, P3, S}` as their unique (untied) best maximal complex.
- **H5 (Coupled dual-mediator `{S1, S2}` sub-core capture in Architecture B):** Across all 124 Architecture B
  systems, among those with `max_whole_phi > 0`, at least 15% have `{S1, S2}` strictly outscoring `{W, S1, S2, C}`
  (i.e., `{S1, S2}` in best `top_ties` while `{W, S1, S2, C}` is absent from best `top_ties`).
- **H6 (Construct boundary non-equivalence holds in Architecture B):** Across `B-ND-Auto` + `B-ND-Peer`
  (72 non-directive systems), at least 10 systems achieve `max_whole_phi > 0` with full `{W, S1, S2, C}` in
  best `top_ties`, while across `B-Dir-Facing` + `B-Dir-Broadcast` (52 directive systems), at least 10 systems
  collapse to `max_whole_phi == 0`.
- **H7 (Silent tie-dropping in `maximal_complex()` affects `n = 4` construct classification):** Across all 276
  `n = 4` systems, at least 10 systems have the full 4-node core in `top_ties` at some reachable state while
  raw `new_big_phi.maximal_complex()` returns a strict subset in that same state.

## Standing PyPhi upstream audit

Every live PyPhi call is instrumented to log exceptions, warnings, negative `whole_phi` values, silent tie
events in `maximal_complex()`, `sia` vs. `maximal_complex` discrepancies, and runtime outliers, with
reproducers and exact `pyphi` file/line references recorded in `FINDINGS.md` and `results/pyphi_audit.json`.
