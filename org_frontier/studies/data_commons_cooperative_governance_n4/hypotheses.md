# Pre-registered Hypotheses: Data Cooperatives vs. Extractive Platform Hubs (n = 4)

**Study**: `org_frontier/studies/data_commons_cooperative_governance_n4`  
**Date**: 2026-12-18  
**Branch**: `study/dec18-data-commons-n4`  
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)

## Research Question

Does a fiduciary Collective Data Trust / Steward `T` prevent an extractive Platform Hub `P` from splintering data contributors `A, B` into separate dyads or excluding them from the system's irreducible causal core (maximal complex)? How do collective revocation/veto (`v`), shared dividend/feedback coupling (`f`), governance aggregation rule (`AND`, `XOR`, `MAJ`), and direct contributor peer solidarity (`s`) shape exact 4-node integrated information (`Phi_4`) and contributor inclusion?

## System Specification

4-node binary Markov system `(0=A, 1=B, 2=P, 3=T)` with base channel noise `eps = 0.05`:

- **Platform `P` (node 2)**: Mixes extractive contributor aggregation `g_ext(a, b)` with fiduciary Trust-gated aggregation `g_trust(a, b, t)` using collective revocation/veto weight `v in {0.0, 0.25, 0.5, 0.75, 1.0}`:
  - `AND`: `g_ext = a & b`, `g_trust = a & b & t`
  - `XOR`: `g_ext = a ^ b`, `g_trust = a ^ b ^ t`
  - `MAJ`: `g_ext = 0.5 * (a + b)` (1 if both 1, 0 if both 0, 0.5 on tie), `g_trust = 1 if (a + b + t) >= 2 else 0`
  - `q_P(a, b, t) = (1 - v) * g_ext(a, b) + v * g_trust(a, b, t)`
  - `P(P' = 1 | a, b, t) = eps + (1 - 2 * eps) * q_P(a, b, t)`
- **Collective Data Trust / Steward `T` (node 3)**: Aggregates contributors `A, B` and audits Platform `P` under the same governance rule `R`:
  - `AND`: `q_T = a & b & p`
  - `XOR`: `q_T = a ^ b ^ p`
  - `MAJ`: `q_T = 1 if (a + b + p) >= 2 else 0`
  - `P(T' = 1 | a, b, p) = eps + (1 - 2 * eps) * q_T(a, b, p)`
- **Contributors `A, B` (nodes 0, 1)**: Mix Platform feedback `p` with Trust dividend/feedback `t` using `f in {0.0, 0.25, 0.5, 0.75, 1.0}`, plus optional horizontal peer solidarity `s in {0.0, 0.5, 1.0}`:
  - `q_A(b, p, t) = (1 - s) * ((1 - f) * p + f * t) + s * b`
  - `q_B(a, p, t) = (1 - s) * ((1 - f) * p + f * t) + s * a`
  - `P(A' = 1 | b, p, t) = eps + (1 - 2 * eps) * q_A`, symmetrically for `B`.

### Experimental Grid
- **Main grid (`s = 0.0`)**: 3 rules (`AND`, `XOR`, `MAJ`) × 5 veto levels `v` × 5 dividend levels `f` = **75 cells** (1,200 state evaluations; exact `sia` on all 11 subsystems of size >= 2 per state).
- **Peer-solidarity control sweep (`s in {0.5, 1.0}`)**: 3 rules × 2 solidarity levels × 5 canonical regimes `(v, f) in {(0, 0), (0, 1), (1, 0), (0.5, 0.5), (1, 1)}` = **30 cells** (480 state evaluations).
- **Total**: **105 exact IIT-4.0 network cells** (1,680 full-network states; 18,480 subsystem evaluations before `is_strong()` pruning), plus explicit controls and PyPhi 4.0 upstream audit probes.

## Controls

- **C1 (Decoupled Trust control at `v = 0, f = 0, s = 0`)**: `T` has out-degree 0. Exact `Phi_4 == 0.0` on all 48 states (16 × 3 rules) and `T` appears in 0% of unique maximal complexes.
- **C2 (Contributor permutation invariance `A <-> B`)**: Across all 75 main-grid cells (1,200 states), swapping `(a, b, p, t) <-> (b, a, p, t)` preserves `max(0, Phi_4)` within `1e-12` on every positive-`Phi_4` state and yields exact equality `incl(A) == incl(B)`.
- **C3 (Node-relabeling invariance on positive-`Phi_4` states)**: At `(v, f, s) = (0.5, 0.5, 0.0)` across all 3 rules (48 states), cyclic relabeling `(A, B, P, T) -> (B, P, T, A)` preserves `Phi_4` within `1e-12` on all positive-`Phi_4` states.

## Pre-registered Hypotheses

- **H1 (Fiduciary Trust restores 4-node integration over extractive hubs)**: Moving from the extractive hub `(v = 0, f = 0)` to full cooperative governance `(v = 1, f = 1)` at `s = 0` yields mean `max(0, Phi_4) > 0.10` bits in all 3 rules and strictly increases both joint contributor `{A, B}` inclusion and unique 4-node complex survival relative to `(0, 0)`.
- **H2 (Collective veto `v` vs. dividend feedback `f` asymmetry)**: Pure veto `(v = 1, f = 0)` yields strictly higher mean `max(0, Phi_4)` and higher unique 4-node complex survival than pure dividend feedback `(v = 0, f = 1)` in at least 2 of the 3 rules.
- **H3 (Intermediate partial-governance trough)**: Mixed half-strength governance `(v = 0.5, f = 0.5)` drops mean `max(0, Phi_4)` by more than 40% relative to full cooperative governance `(v = 1.0, f = 1.0)` across all 3 governance rules.
- **H4 (Governance rule hierarchy)**: Averaged over the 24 non-decoupled main-grid cells (`(v, f) != (0, 0)`), both mean `max(0, Phi_4)` and unique 4-node complex survival follow the strict ordering `XOR > MAJ > AND`.
- **H5 (Horizontal peer solidarity `A <-> B` vs. Trust `T`)**: Adding peer solidarity `s = 0.5` at the extractive hub `(0, 0)` increases joint `{A, B}` contributor inclusion in all 3 rules, while adding `s = 0.5` at full cooperative governance `(1, 1)` reduces unique 4-node `{A, B, P, T}` survival relative to `s = 0.0` in at least 2 of the 3 rules.
- **H6 (PyPhi 4.0 upstream audit)**: Targeted audit probes across this governance grid (`cm=None` default vs. explicit `cm`, `PRECISION = 6` vs. `13` at ghost veto `v = 1e-6`, negative `sia.phi` relabeling invariance, and `maximal_complex()` tie-dropping / `NullPhiStructure` edge cases) will document at least 3 concrete, reproducible PyPhi 4.0 upstream issues with exact source file/line references in `results/pyphi_audit.json`.
