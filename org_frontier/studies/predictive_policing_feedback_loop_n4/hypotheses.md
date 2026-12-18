# Pre-registered Hypotheses: Predictive Policing Dispatch, Precinct, Community & Arrest-Data Feedback (n = 4)

**Study**: `org_frontier/studies/predictive_policing_feedback_loop_n4`  
**Date**: 2026-12-18  
**Branch**: `study/dec18-predictive-policing-n4`  
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)

## Research Question

Does arrest-feedback closure (`f_loop`), which tightens the self-reinforcing `P -> O -> D -> P` loop of predictive dispatch, lock the system's irreducible core into the officer-algorithm-database loop `{O, P, D}` or the algorithm-database dyad `{P, D}` and expel the Community `M`? Does independent community oversight and civilian reporting (`c_over`), which opens direct `M <-> O` and `M <-> D` ground-truth and accountability channels, break that closure and restore the full 4-node complex `{M, O, P, D}`, or does it instead move the core into community-centered dyads? How do the dispatch/reporting rule (`AND`, `XOR`, `MAJ`) and reporting noise (`eps`) modulate these outcomes?

## System Specification

4-node binary Markov system `(0=M, 1=O, 2=P, 3=D)`:

- **M**: Community (residents; source of independent civilian reports and oversight)
- **O**: Patrol Officer (precinct patrol deployed by dispatch)
- **P**: Predictive Dispatch Algorithm (predicts hotspots and assigns patrols)
- **D**: Arrest/Report Database (records arrests and reports; training input to `P`)

Parameters: arrest-feedback closure `f_loop in [0, 1]`, community oversight `c_over in [0, 1]`, reporting noise `eps`.

Rule families `g2` (2-input):

- `AND`: `g2 = x & y`
- `XOR`: `g2 = x ^ y`
- `MAJ`: `g2 = 0.5 * (x + y)` (tie = 0.5)

Update propensities `u` (then `P(node' = 1 | state) = eps + (1 - 2 eps) * u`):

- **Patrol Officer `O`**: `u_O = f_loop * ((1 - c_over) * P + c_over * g2(M, P)) + (1 - f_loop) * c_over * M`.  
  Under feedback closure the officer follows the dispatch `P`; oversight makes deployment also condition on the community `M`; with the loop open and oversight present, patrol is community-directed (`M`).
- **Arrest/Report Database `D`**: `u_D = f_loop * ((1 - c_over) * O + c_over * g2(M, O)) + (1 - f_loop) * c_over * M`.  
  Under closure the database records officer-generated arrests; oversight/civilian reporting adds community reports `M`.
- **Predictive Dispatch `P`**: `u_P = f_loop * ((1 - c_over) * D + c_over * g2(M, D)) + (1 - f_loop) * c_over * M`.  
  Under closure predictions are trained on the database `D`; oversight lets community ground truth `M` correct the training input.
- **Community `M`**: `u_M = c_over * g2(O, D)`.  
  With oversight, community response conditions on patrol presence `O` and the recorded arrests `D` (accountability); without oversight, `M` is an independent constant-0.5 node.

If a node's propensity would otherwise be undefined because it has no active input (both `f_loop = 0` and `c_over = 0` for `O`, `P`, `D`), it is set to `0.5` (independent).

Structural consequences: at `(f_loop = 1, c_over = 0)`, `O' = P`, `D' = O`, `P' = D`, and `M` has in-degree and out-degree 0, so the only feedback is the 3-cycle `P -> O -> D -> P` (the runaway arrest-feedback loop). At `c_over = 0` for any `f_loop`, `M` is decoupled.

### Experimental Grid

- **Main grid** (`eps = 0.05`): 3 rules × `f_loop in {0.0, 0.25, 0.5, 0.75, 1.0}` × `c_over in {0.0, 0.25, 0.5, 0.75, 1.0}` = **75 cells**.
- **Noise sweep**: 3 rules × `eps in {0.01, 0.15, 0.30, 0.50}` × canonical regimes `(f_loop, c_over) in {(1, 0), (1, 0.5), (1, 1), (0.5, 0.5), (0, 1)}` = **60 cells** (`eps = 0.05` taken from the main grid).
- **Total**: **135 exact IIT-4.0 network cells**, 2,160 full-network states; each state evaluates exact `sia` on all 11 subsystems of size >= 2 (23,760 `sia` evaluations), plus controls and PyPhi 4.0 upstream audit probes.

### Outcome Measures (per cell, over 16 states)

- `mean max(0, Phi_4)`: mean of the clipped whole-system `sia.phi`.
- Unique maximal complex: the single subsystem of size >= 2 with strictly maximal `sia.phi > 0` (ties recorded as `TIE`; no positive subsystem recorded as `NONE`).
- Inclusion of node `X`: fraction of all 16 states in which `X` belongs to the unique maximal complex.
- Unique 4-node rate (`{M, O, P, D}`), unique `{O, P, D}` rate, unique `{P, D}` rate, and loop-core rate (unique winner is `{O, P, D}` or `{P, D}`).

## Controls

- **C1 (M-decoupled runaway-loop control)**: At `(f_loop = 1, c_over = 0, eps = 0.05)` in all 3 rules, `M` has in-degree 0 and out-degree 0 in the inferred CM, `Phi_4 = 0` on all 16 states, and `M` appears in 0% of unique maximal complexes. In addition, at every main-grid cell with `c_over = 0`, `M` has in-degree and out-degree 0.
- **C2 (Node-relabeling invariance on untied positive states)**: At `(f_loop, c_over) = (0.5, 0.5)`, `eps = 0.05`, cyclic relabeling `(M, O, P, D) -> (O, P, D, M)` preserves `Phi_4` within `1e-12` on all positive-`Phi_4` states. (Breaks on non-positive states are logged for the PyPhi audit but do not fail C2.)
- **C3 (High-noise collapse at `eps = 0.50`)**: At `eps = 0.50`, every TPM entry is 0.5; all subsystem `sia.phi` equal 0 on all states of all 15 noise-sweep cells at `eps = 0.50`, so no maximal complex exists.

## Pre-registered Hypotheses

- **H1 (Runaway arrest-feedback lock-in)**: At `(f_loop = 1, c_over = 0, eps = 0.05)`, in all 3 rules, Community `M` inclusion is `0%`, the unique 4-node rate is `0%`, and the unique maximal complex is `{O, P, D}` or `{P, D}` on a strict majority (`> 50%`) of positive states.
- **H2 (Critical closure threshold `f_loop*`)**: At `c_over = 0.25`, `eps = 0.05`, defining `f_loop*` as the smallest grid value of `f_loop` at which `M` inclusion equals `0%`, every rule has `f_loop* <= 0.75`, and `M` inclusion is non-increasing in `f_loop` along `c_over = 0.25`. (Along `c_over = 0`, `M` is structurally decoupled, so `c_over = 0.25` is the smallest oversight level at which the threshold is informative.)
- **H3 (Community oversight breaks closure and restores 4-node integration)**: At `f_loop = 1`, raising `c_over` from `0` to `1` strictly increases the unique 4-node rate in at least 2 of 3 rules, and at `(f_loop = 1, c_over = 1)` the unique 4-node rate exceeds the loop-core rate (unique `{O, P, D}` or `{P, D}`) in at least 2 of 3 rules. If instead oversight mainly produces community-centered dyads or triads that exclude the loop, H3 is refuted.
- **H4 (Rule-family hierarchy)**: Averaged over the 72 main-grid cells other than `(f_loop = 1, c_over = 0)`, both mean `max(0, Phi_4)` and mean unique 4-node rate follow the strict ordering `XOR > MAJ > AND`.
- **H5 (Noise robustness)**: For each rule, at the closed-loop regime `(f_loop, c_over) = (1, 0)` and the oversight regime `(1, 1)`, mean `max(0, Phi_4)` is non-increasing across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` and equals `0` at `eps = 0.50`; and at `eps = 0.30` the oversight regime `(1, 1)` retains a strictly higher Community `M` inclusion than the closed-loop regime `(1, 0)` in at least 2 of 3 rules.
- **H6 (PyPhi 4.0 upstream audit)**: Targeted audit probes on this grid (`cm=None` default vs. explicit CM, ghost couplings at `f_loop = 1 - 1e-6` and `PRECISION = 6` vs. `13`, negative `sia.phi` prevalence and relabeling invariance, `maximal_complex()` tie handling / `NullPhiStructure`, system cause/effect-state tie-breaking, and any other bug, warning, or ergonomics issue encountered) document at least 3 concrete, reproducible PyPhi 4.0 upstream issues with exact `file:line` references in `results/pyphi_audit.json`.
