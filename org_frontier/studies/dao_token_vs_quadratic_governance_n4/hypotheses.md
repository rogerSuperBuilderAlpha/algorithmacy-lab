# Pre-registered Hypotheses: Decentralized DAO Governance — Token-Weighted Whale Capture vs. Quadratic/Delegated Voting (n = 4)

**Study**: `org_frontier/studies/dao_token_vs_quadratic_governance_n4`  
**Date**: 2026-12-18  
**Branch**: `study/dec18-dao-governance-n4`  
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)

## Research Question

Does token-weighted whale dominance (`w`) collapse a DAO's governance core into a Whale–Voting-Contract dyad `{W, V}` that expels the Small Holder `S`, and does quadratic / delegated counterbalance with credible rage-quit exit (`q`) restore the full 4-node governance complex `{W, S, D, V}` or instead split governance into rival factions `{S, D}` vs. `{W, V}`? How do the execution rule (`AND`, `XOR`, `MAJ`) and voter-apathy noise (`eps`) modulate these outcomes?

## System Specification

4-node binary Markov system `(0=W, 1=S, 2=D, 3=V)`:

- **W**: Whale Holder (large token-weighted voter)
- **S**: Small Holder (many small token holders, aggregated)
- **D**: Protocol Delegate / Treasury (delegated-voting intermediary and treasury that small holders can exit from)
- **V**: On-Chain Voting Contract (tallies and executes proposals)

Parameters: whale dominance `w in [0, 1]`, quadratic/delegated counterbalance & rage-quit exit `q in [0, 1]`, voter-apathy noise `eps`.

Rule families `g3` (3-input) and `g2` (2-input):

- `AND`: `g3 = x & y & z`, `g2 = x & y`
- `XOR`: `g3 = x ^ y ^ z`, `g2 = x ^ y`
- `MAJ`: `g3 = 1 if x + y + z >= 2 else 0`, `g2 = 0.5 * (x + y)` (tie = 0.5)

Update propensities `u` (then `P(node' = 1 | state) = eps + (1 - 2 eps) * u`):

- **Voting Contract `V`**: `u_V = (1 - w)(1 - q) * g3(W, S, D) + w(1 - q) * W + q * g2(S, D)`.  
  Whale tilt `w` replaces the equal-weight tally with the whale's own vote; counterbalance `q` routes the tally through small-holder and delegate votes (quadratic weighting / delegation), independent of `w`.
- **Delegate / Treasury `D`**: `u_D = (1 - w)(1 - q) * g3(W, S, V) + w(1 - q) * W + q * g2(S, V)`.  
  Under whale dominance the delegate ratifies the whale; under counterbalance the delegate represents small holders and the executed outcome.
- **Small Holder `S`**: `u_S = (1 - q) * V + q * g2(D, V)`.  
  `S` follows executed outcomes; with `q > 0` it also conditions on the delegate/treasury (delegation and credible rage-quit exit from `D`).
- **Whale Holder `W`**: `u_W = V`.  
  The whale reacts to executed governance outcomes.

Structural consequences: at `(w = 1, q = 0)`, `V' = W`, `D' = W`, `W' = V`, `S' = V`, so `S` and `D` are read-only sinks and the only feedback loop is `W <-> V`. At `(w = 0, q = 0)`, `W` and `S` are exchangeable (they both copy `V` and enter `g3` symmetrically).

### Experimental Grid

- **Main grid** (`eps = 0.05`): 3 rules × `w in {0.0, 0.25, 0.5, 0.75, 1.0}` × `q in {0.0, 0.25, 0.5, 0.75, 1.0}` = **75 cells**.
- **Voter-apathy sweep**: 3 rules × `eps in {0.01, 0.15, 0.30, 0.50}` × canonical regimes `(w, q) in {(0, 0), (1, 0), (0, 1), (1, 1), (0.5, 0.5)}` = **60 cells** (`eps = 0.05` taken from the main grid).
- **Total**: **135 exact IIT-4.0 network cells**, 2,160 full-network states; each state evaluates exact `sia` on all 11 subsystems of size >= 2 (23,760 `sia` evaluations before `is_strong()` pruning), plus controls and PyPhi 4.0 upstream audit probes.

### Outcome Measures (per cell, over 16 states)

- `mean max(0, Phi_4)`: mean of the clipped whole-system `sia.phi`.
- Unique maximal complex: the single subsystem of size >= 2 with strictly maximal `sia.phi > 0` (ties recorded as `TIE`).
- Inclusion of node `X`: fraction of all 16 states in which `X` belongs to the unique maximal complex.
- Unique 4-node rate, unique `{W, V}` rate, unique `{S, D}` rate, unique `{W, V}`-or-`{S, D}` split rate.

## Controls

- **C1 (S-decoupled whale monopoly control)**: At `(w = 1, q = 0, eps = 0.05)` in all 3 rules, `S` has out-degree 0 in the analytical CM, `Phi_4 = 0` on all 48 states, and `S` appears in 0% of unique maximal complexes. In addition, the synthetic control in which `S` is fully decoupled (no edges to or from `S`) must give `Phi_4 = 0` on all states.
- **C2 (Holder symmetry `W <-> S` at balanced governance)**: At `(w = 0, q = 0, eps = 0.05)` in all 3 rules, swapping `W <-> S` preserves `max(0, Phi_4)` within `1e-12` on every positive-`Phi_4` state and yields `incl(W) == incl(S)`.
- **C3 (Node-relabeling invariance on untied positive states)**: At `(w, q) = (0.5, 0.5)`, `eps = 0.05`, cyclic relabeling `(W, S, D, V) -> (S, D, V, W)` preserves `Phi_4` within `1e-12` on all positive-`Phi_4` states.
- **C4 (High-apathy collapse at `eps = 0.50`)**: At `eps = 0.50`, every TPM entry is 0.5; all subsystem `sia.phi` equal 0 on all states of all 15 apathy-sweep cells, so no maximal complex exists.

## Pre-registered Hypotheses

- **H1 (Plutocratic whale capture)**: At `(w = 1, q = 0, eps = 0.05)`, in all 3 rules, Small Holder `S` inclusion is `0%`, unique 4-node `{W, S, D, V}` rate is `0%`, and the whale dyad `{W, V}` is the unique maximal complex on a strict majority (`> 50%`) of positive states.
- **H2 (Critical concentration threshold `w*`)**: At `q = 0`, `eps = 0.05`, defining `w*` as the smallest grid value of `w` at which `S` inclusion equals `0%`, every rule has `w* <= 0.75`, and `S` inclusion is non-increasing in `w` along `q = 0`.
- **H3 (Quadratic/delegated counterbalance restores 4-node governance)**: At `w = 1`, raising `q` from `0` to `1` strictly increases the unique 4-node rate in at least 2 of 3 rules, and at `(w = 1, q = 1)` the unique 4-node rate exceeds the split rate (`{S, D}` or `{W, V}` unique wins) in at least 2 of 3 rules. If instead `q` mainly produces `{S, D}` vs. `{W, V}` splits, H3 is refuted.
- **H4 (Rule-family hierarchy)**: Averaged over the 72 main-grid cells other than `(w = 1, q = 0)`, both mean `max(0, Phi_4)` and mean unique 4-node rate follow the strict ordering `XOR > MAJ > AND`.
- **H5 (Voter-apathy noise decay)**: For each rule, at the balanced regime `(w, q) = (0, 0)` and the counterbalanced regime `(0, 1)`, mean `max(0, Phi_4)` is non-increasing across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` and equals `0` at `eps = 0.50`; and at `eps = 0.30` the counterbalanced regime retains a strictly higher unique 4-node rate than `(w, q) = (1, 0)` in at least 2 of 3 rules.
- **H6 (PyPhi 4.0 upstream audit)**: Targeted audit probes on this grid (`cm=None` default vs. explicit CM, default `PRECISION = 6` vs. `13` at ghost dominance `w = 1 - 1e-6`, negative `sia.phi` prevalence and relabeling invariance, `maximal_complex()` tie handling / `NullPhiStructure`, and any other bug, warning, or ergonomics issue encountered) document at least 3 concrete, reproducible PyPhi 4.0 upstream issues with exact `file:line` references in `results/pyphi_audit.json`.
