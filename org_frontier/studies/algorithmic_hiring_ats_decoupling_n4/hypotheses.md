# Pre-registered Hypotheses: Algorithmic Hiring / ATS Resume Screening & Applicant-Employer Decoupling (n = 4)

**Study**: `org_frontier/studies/algorithmic_hiring_ats_decoupling_n4`  
**Date**: 2026-12-18  
**Branch**: `study/dec18-ats-hiring-n4`  
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)

## Research Question

When an AI resume/keyword-gaming coach `K` and an ATS resume screener `F` co-adapt adversarially, does the hiring pipeline `(A: Applicant, F: ATS, H: Hiring Manager)` lose the Applicant `A` and the Hiring Manager `H` from its irreducible causal core, and does direct structured work-sample evaluation `A <-> H` restore them? How do the ATS-vs-coach gaming intensity `g`, work-sample weight `s`, screening rule (`AND`, `XOR`, `MAJ`), and channel noise `eps` shape exact 4-node integrated information (`Phi_4`) and the identity of the maximal complex?

## System Specification

4-node binary system `(0=A, 1=F, 2=H, 3=K)`, state-by-node TPM of shape `(16, 4)`. Each node's next-state probability is `eps + (1 - 2*eps) * q`, with `q` the deterministic update probability below. Main grid at `eps = 0.05`; noise sweep `eps in {0.01, 0.05, 0.15, 0.30, 0.50}`.

Screening rules `R` on two binary inputs:
- `AND`: `R(x, y) = x & y`
- `XOR`: `R(x, y) = x ^ y`
- `MAJ`: `R(x, y) = 0.5 * (x + y)` (graded tie)

Updates:
- **ATS `F`**: screens the applicant against the manager's criteria `R(a, h)` when not gamed; under gaming intensity `g` it adapts adversarially to the coach (`1 - k`), attenuating the true `A -> F` and `H -> F` signal:
  `q_F = (1 - g) * R(a, h) + g * (1 - k)`
- **Coach `K`**: inactive (constant `0.5`, no inputs/outputs) at `g = 0`; otherwise tracks the ATS decision to game it:
  `q_K = (1 - g) * 0.5 + g * f`
- **Hiring Manager `H`**: reads the ATS decision `f`, attenuated toward uninformative `0.5` by gaming `g`; with work-sample weight `s` it evaluates the applicant directly (`a`):
  `q_H = (1 - s) * ((1 - g) * f + g * 0.5) + s * ((1 - g) * R(a, f) + g * a)`
- **Applicant `A`**: responds to hiring-outcome feedback `h`; under gaming follows the coach `k`, unless direct work-sample evaluation restores outcome feedback:
  `q_A = (1 - g * (1 - s)) * h + g * (1 - s) * k`

Structural connectivity `cm[i, j] = 1` (i -> j) iff j's update depends on i:
- `H -> A` iff `1 - g*(1-s) > 0`; `K -> A` iff `g*(1-s) > 0`
- `A -> F`, `H -> F` iff `g < 1`; `K -> F` iff `g > 0`
- `F -> H` iff `(1-s)*(1-g) > 0` or `(s > 0 and g < 1)`; `A -> H` iff `s > 0`
- `F -> K` iff `g > 0`

At `g = 1, s = 0`: `F' = 1-k`, `K' = f`, `A' = k`, `H' = 0.5` — `A` is a passive readout of `K`, `H` is input-free. At `g = 1, s = 1`: `A' = h`, `H' = a` (direct `A <-> H` loop) alongside `F <-> K`.

### Experimental Grid
- **Main grid** (`eps = 0.05`): 3 rules × `g in {0, 0.25, 0.5, 0.75, 1.0}` × `s in {0, 0.25, 0.5, 0.75, 1.0}` = **75 cells**.
- **Noise sweep**: 3 rules × `eps in {0.01, 0.15, 0.30, 0.50}` × canonical `(g, s) in {(0,0), (1,0), (0,1), (0.5,0.5), (1,1)}` = **60 cells**.
- **Total**: **135 exact IIT-4.0 network cells**; each of 16 states evaluated with exact `nbp.sia` on all 11 subsystems of size >= 2 (23,760 subsystem evaluations before `is_strong()` pruning), plus controls and PyPhi 4.0 audit probes.

### Outcome measures (per cell, over 16 states)
- `mean_phi4_pos` = mean over states of `max(0, Phi_4)`.
- Maximal complex = subset(s) of size >= 2 with maximal `sia.phi > 1e-12`; states with >1 tied winner are `TIE`; states with none are `NONE`.
- `u4` = fraction of 16 states where `{A,F,H,K}` is the unique winner; `fk` = fraction where `{F,K}` is unique winner; `ah` = fraction where `{A,H}` is unique winner; `whole_win` = fraction where the 4-node set is among winners.
- Inclusion `incl(X)` = fraction of 16 states where X is in the unique winner.

## Controls
- **C1 (K-decoupled no-gaming control, `g = 0`, all `s`, 3 rules, `eps = 0.05`)**: `K` has in-degree 0 and out-degree 0. `K` appears in 0 unique maximal complexes, and `Phi_4 == 0.0` on all states.
- **C2 (Node-relabeling invariance on untied positive states)**: cyclic relabeling `(A,F,H,K) -> (F,H,K,A)` at `(g, s) = (0.5, 0.5)` and reversal relabeling at `(0.25, 0.75)`, all 3 rules: `Phi_4` preserved within `1e-12` on every untied positive-`Phi_4` state.
- **C3 (High-noise collapse at `eps = 0.50`)**: every subsystem `sia.phi <= 1e-12` on all 16 states for all 3 rules × 5 canonical `(g, s)` (15 cells).

## Pre-registered Hypotheses
- **H1 (Gaming arms race creates an `{F, K}` adversarial dyad that decouples `A` and `H`)**: at `(g = 1, s = 0)`, in all 3 rules, `{F, K}` is the unique maximal complex on >= 50% of the 16 states, `incl(A) = 0`, `incl(H) = 0`, and `u4 = 0`.
- **H2 (Critical gaming threshold `g*`)**: at `s = 0`, for each rule there is a smallest `g* in {0.25, 0.5, 0.75, 1.0}` at which the `{F, K}` unique-winner rate exceeds the whole-pipeline (`whole_win`) rate, and `whole_win` at `(g = 0, s = 0)` exceeds `whole_win` at `(g = 1, s = 0)`.
- **H3 (Work-sample evaluation restores applicant-employer integration)**: at `g = 1`, moving `s` from 0 to 1 strictly increases `ah + u4` and strictly increases `incl(A) + incl(H)` in all 3 rules; and at `g = 1, s = 1`, `{A, H}` is the unique winner more often than `{F, K}` in at least 2 of 3 rules.
- **H4 (Screening-rule hierarchy)**: averaged over the 24 main-grid cells with `(g, s) != (0, 0)`, mean `mean_phi4_pos` follows `XOR > MAJ > AND`, and mean `u4` follows the same order.
- **H5 (Noise monotonicity)**: for each rule and each canonical `(g, s)`, mean `mean_phi4_pos` is non-increasing across `eps = 0.01 -> 0.05 -> 0.15 -> 0.30 -> 0.50` (tolerance `1e-9`).
- **H6 (PyPhi 4.0 upstream audit)**: audit probes (`cm=None` default cost, ghost-edge `infer_cm`/`infer_edge` at `g = 1e-6`, `PRECISION = 6` vs `13`, negative `sia.phi` and relabeling invariance, `maximal_complex()` tie handling / `NullPhiStructure`, TPM conversion round-trips, serialization) document at least 3 concrete, reproducible PyPhi 4.0 issues with exact `file:line` references in `results/pyphi_audit.json`.
