# Pre-registered Hypotheses: Academic Peer Review — Author, Reviewer, Editor & AI Desk-Screening (n = 4)

**Study**: `org_frontier/studies/academic_peer_review_ai_screening_n4`  
**Date**: 2026-12-18  
**Branch**: `study/dec18-peer-review-ai-n4`  
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)

## Research Question

Does heavy automated AI desk-screening (`s_ai`) collapse a scholarly review pipeline into an Editor–AI-Screen loop `{E, S}` that expels the Author `A` and the Peer Reviewer `R`, and does interactive open rebuttal and dialogic review (`r_open`) restore the full 4-node pipeline `{A, R, E, S}` or only the human-only triad `{A, R, E}`? How do the editorial decision rule (`AND` strict unanimous, `MAJ` majority, `XOR` novelty-seeking) and review noise (`eps`) modulate these outcomes?

## System Specification

4-node binary Markov system `(0=A, 1=R, 2=E, 3=S)`:

- **A**: Author (submits the manuscript and writes the rebuttal)
- **R**: Peer Reviewer (evaluates substance and responds to rebuttals)
- **E**: Journal Editor (makes the editorial decision)
- **S**: AI Desk-Screen / Style Detector (automated triage of submissions)

Parameters: automated AI desk-screening weight `s_ai in [0, 1]`, interactive open rebuttal & dialogic review `r_open in [0, 1]`, review noise `eps`.

Rule families `g3` (3-input) and `g2` (2-input):

- `AND`: `g3 = x & y & z`, `g2 = x & y` (strict unanimous acceptance)
- `XOR`: `g3 = x ^ y ^ z`, `g2 = x ^ y` (novelty-seeking / contrarian)
- `MAJ`: `g3 = 1 if x + y + z >= 2 else 0`, `g2 = 0.5 * (x + y)` (majority; tie = 0.5)

Update propensities `u` (then `P(node' = 1 | state) = eps + (1 - 2 eps) * u`):

- **Editor `E`**: `u_E = (1 - r_open) * [(1 - s_ai) * R + s_ai * S] + r_open * g3(A, R, S)`.  
  With closed review, the editor follows the reviewer, progressively replaced by the AI desk-screen as `s_ai` rises. With open rebuttal, the editor deliberates over the author's response, the review, and the AI screen.
- **AI Desk-Screen `S`**: `u_S = (1 - r_open) * [(1 - s_ai) * A + s_ai * E] + r_open * g2(A, E)`.  
  At low `s_ai`, `S` is a passive style detector reading the author. At high `s_ai`, `S` is tuned to the editor's desk policy (`S` copies `E`), closing an `E <-> S` loop. Open rebuttal makes `S` condition on both the author and the editor.
- **Reviewer `R`**: `u_R = (1 - r_open) * [(1 - s_ai) * A + s_ai * E] + r_open * g3(A, E, S)`.  
  Under closed review, `R` reads the manuscript; as `s_ai` rises, manuscripts are triaged before review and `R` only sees the editor's routed decision. Open rebuttal makes `R` engage the author, the editor, and the AI screen.
- **Author `A`**: `u_A = (1 - r_open) * E + r_open * g2(R, E)`.  
  `A` reacts to the editorial decision; open rebuttal adds direct dialogic exchange with the reviewer.

Structural consequences: at `(s_ai = 1, r_open = 0)`, `E' = S`, `S' = E`, `A' = E`, `R' = E`, so `A` and `R` are read-only sinks and the only feedback loop is `E <-> S`. At `(s_ai = 0, r_open = 0)`, `A' = E`, `R' = A`, `E' = R`, `S' = A`, so `S` is a read-only sink and the loop is the human triad `A -> R -> E -> A`.

### Experimental Grid

- **Main grid** (`eps = 0.05`): 3 rules × `s_ai in {0.0, 0.25, 0.5, 0.75, 1.0}` × `r_open in {0.0, 0.25, 0.5, 0.75, 1.0}` = **75 cells**.
- **Noise sweep**: 3 rules × `eps in {0.01, 0.15, 0.30, 0.50}` × canonical regimes `(s_ai, r_open) in {(0, 0), (1, 0), (0, 1), (1, 1), (0.5, 0.5)}` = **60 cells** (`eps = 0.05` taken from the main grid).
- **Total**: **135 exact IIT-4.0 network cells**, 2,160 full-network states; each state evaluates exact `sia` on all 11 subsystems of size >= 2 (23,760 `sia` evaluations before `is_strong()` pruning), plus controls and PyPhi 4.0 upstream audit probes.

### Outcome Measures (per cell, over 16 states)

- `mean max(0, Phi_4)`: mean of the clipped whole-system `sia.phi`.
- Unique maximal complex: the single subsystem of size >= 2 with strictly maximal `sia.phi > 0` (ties recorded as `TIE`).
- Inclusion of node `X`: fraction of all 16 states in which `X` belongs to the unique maximal complex.
- Unique 4-node rate, unique `{E, S}` rate, unique human-triad `{A, R, E}` rate, unique `{A, R}` and `{A, E}` rates.

## Controls

- **C1 (A-decoupled desk-reject control)**: At `(s_ai = 1, r_open = 0, eps = 0.05)` in all 3 rules, `A` has out-degree 0 in the analytical CM, `Phi_4 = 0` on all 48 states, and `A` appears in 0% of unique maximal complexes. In addition, the synthetic control in which `A` is fully decoupled (no edges to or from `A`) must give `Phi_4 = 0` on all states.
- **C2 (Node-relabeling invariance on untied positive states)**: At `(s_ai, r_open) = (0.5, 0.5)`, `eps = 0.05`, cyclic relabeling `(A, R, E, S) -> (R, E, S, A)` preserves `Phi_4` within `1e-12` on all positive-`Phi_4` states.
- **C3 (High-noise collapse at `eps = 0.50`)**: At `eps = 0.50`, every TPM entry is 0.5; all subsystem `sia.phi` equal 0 on all states of all 15 noise-sweep cells at `eps = 0.50`, so no maximal complex exists.

## Pre-registered Hypotheses

- **H1 (AI desk-screen lock-in)**: At `(s_ai = 1, r_open = 0, eps = 0.05)`, in all 3 rules, Author `A` inclusion is `0%`, Reviewer `R` inclusion is `0%`, unique 4-node `{A, R, E, S}` rate is `0%`, and the editor–screen dyad `{E, S}` is the unique maximal complex on a strict majority (`> 50%`) of positive states.
- **H2 (Critical desk-screening threshold `s_ai*`)**: At `r_open = 0`, `eps = 0.05`, defining `s_ai*` as the smallest grid value of `s_ai` at which Author `A` inclusion equals `0%`, every rule has `s_ai* <= 0.75`, and `A` inclusion is non-increasing in `s_ai` along `r_open = 0`.
- **H3 (Open rebuttal restores 4-node review)**: At `s_ai = 1`, raising `r_open` from `0` to `1` strictly increases the unique 4-node rate in at least 2 of 3 rules, and at `(s_ai = 1, r_open = 1)` the unique 4-node `{A, R, E, S}` rate exceeds the unique human-only `{A, R, E}` rate in at least 2 of 3 rules. If instead open rebuttal mainly restores the human triad `{A, R, E}` or splits into dyads, H3 is refuted.
- **H4 (Rule-family hierarchy)**: Averaged over the 72 main-grid cells other than `(s_ai = 1, r_open = 0)`, both mean `max(0, Phi_4)` and mean unique 4-node rate follow the strict ordering `XOR > MAJ > AND` (novelty-seeking `XOR` editorial rules integrate more than strict unanimous `AND`).
- **H5 (Noise robustness)**: For each rule, at the human-review regime `(s_ai, r_open) = (0, 0)` and the open-rebuttal regime `(1, 1)`, mean `max(0, Phi_4)` is non-increasing across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` and equals `0` at `eps = 0.50`; and at `eps = 0.30` the open-rebuttal regime retains a strictly higher unique 4-node rate than the desk-screen regime `(1, 0)` in at least 2 of 3 rules.
- **H6 (PyPhi 4.0 upstream audit)**: Targeted audit probes on this grid (`cm=None` default vs. explicit CM, coarser `PRECISION = 6` vs. `13` at ghost screening `s_ai = 1 - 1e-6`, negative `sia.phi` prevalence and relabeling invariance, `maximal_complex()` null handling, system cause/effect-state ties, and any other bug, warning, or ergonomics issue encountered) document at least 3 concrete, reproducible PyPhi 4.0 upstream issues with exact `file:line` references in `results/pyphi_audit.json`.
