# Pre-registered Hypotheses: AI Tutor, Student, Teacher & Automated Assessment Coordination (n = 4)

**Study**: `org_frontier/studies/ai_tutor_student_teacher_curriculum_n4`  
**Date**: 2026-12-18  
**Branch**: `study/dec18-ai-tutor-classroom-n4`  
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)

## Research Question

When AI tutoring and automated assessment close into an automated loop (`a_auto`), does the classroom learning system lock into an AI–assessment dyad `{A, E}` or an automated triad `{S, A, E}` that expels the Teacher `T`? Does putting the teacher back in the loop through formative pedagogy (`p_teach`) produce genuine 4-node `{S, T, A, E}` integration, or does it collapse back to the human `{S, T}` dyad? How do the mastery/feedback rule (`AND`, `XOR`, `MAJ`) and noise (`eps`) modulate these outcomes?

## System Specification

4-node binary Markov system `(0=S, 1=T, 2=A, 3=E)`:

- **S**: Student (mastery state)
- **T**: Teacher (formative judgment / curriculum steering)
- **A**: AI Tutor (adaptive tutoring decisions)
- **E**: Automated Assessment (grading / mastery scoring)

Parameters: AI-assessment automation closure `a_auto in [0, 1]`, teacher-in-the-loop formative pedagogy `p_teach in [0, 1]`, noise `eps`.

Rule families `g3` (3-input) and `g2` (2-input):

- `AND`: `g3 = x & y & z`, `g2 = x & y`
- `XOR`: `g3 = x ^ y ^ z`, `g2 = x ^ y`
- `MAJ`: `g3 = 1 if x + y + z >= 2 else 0`, `g2 = 0.5 * (x + y)` (tie = 0.5)

Each update is a convex mixture of three regimes with weights `(1 - a)` (human-guided baseline), `a (1 - p)` (closed automation), and `a p` (automated but teacher-steered). Then `P(node' = 1 | state) = eps + (1 - 2 eps) * u`.

- **Student S**: `u_S = (1 - a) * g2(T, A) + a (1 - p) * g2(A, E) + a p * g3(T, A, E)`.  
  Baseline: the student learns from the teacher and the AI tutor. Closed automation: the student follows the AI tutor and automated scores, not the teacher. Teacher-steered automation: the teacher re-enters alongside AI and assessment.
- **AI Tutor A**: `u_A = (1 - a) * g2(S, T) + a (1 - p) * g2(S, E) + a p * g3(S, T, E)`.  
  Baseline: adapts to the student under teacher curriculum steering. Closed automation: adapts to the student and automated scores only. Teacher-steered: teacher curriculum steering restored.
- **Automated Assessment E**: `u_E = (1 - a) * g2(S, T) + a (1 - p) * g2(S, A) + a p * g3(S, A, T)`.  
  Baseline: scoring reflects student work and teacher judgment. Closed automation: scores from student work and AI-tutor records only. Teacher-steered: teacher formative judgment restored.
- **Teacher T**: `u_T = (1 - a) * g2(S, A) + a (1 - p) * g2(S, E) + a p * g3(S, A, E)`.  
  The teacher always observes the student; under closed automation the teacher still observes but nobody reads the teacher (read-only, sidelined). Under teacher-steered automation the teacher observes student, AI, and assessment.

Structural consequences at `(a = 1, p = 0)`: `S' = g2(A, E)`, `A' = g2(S, E)`, `E' = g2(S, A)`, `T' = g2(S, E)`, so `T` has out-degree 0 (read-only sink) and `S, A, E` form a closed automated loop. At `(a = 1, p = 1)` every node reads the other three.

### Experimental Grid

- **Main grid** (`eps = 0.05`): 3 rules × `a_auto in {0.0, 0.25, 0.5, 0.75, 1.0}` × `p_teach in {0.0, 0.25, 0.5, 0.75, 1.0}` = **75 cells**.
- **Noise sweep**: 3 rules × `eps in {0.01, 0.15, 0.30, 0.50}` × canonical regimes `(a, p) in {(0, 0), (1, 0), (0, 1), (1, 1), (0.5, 0.5)}` = **60 cells** (`eps = 0.05` taken from the main grid).
- **Total**: **135 exact IIT-4.0 network cells**, 2,160 full-network states; each state evaluates exact `sia` on all 11 subsystems of size >= 2 (23,760 `sia` evaluations before `is_strong()` pruning), plus controls and PyPhi 4.0 upstream audit probes.

### Outcome Measures (per cell, over 16 states)

- `mean max(0, Phi_4)`: mean of the clipped whole-system `sia.phi`.
- Unique maximal complex: the single subsystem of size >= 2 with strictly maximal `sia.phi > 0` (ties recorded as `TIE`, no positive subsystem as `NONE`).
- Inclusion of node `X`: fraction of all 16 states in which `X` belongs to the unique maximal complex.
- Unique 4-node rate, unique `{A, E}` rate, unique `{S, A, E}` rate, unique `{S, T}` rate, share of positive states won by `{A, E}` or `{S, A, E}`.

## Controls

- **C1 (T-decoupled control)**: At `(a = 1, p = 0, eps = 0.05)` in all 3 rules, `T` has out-degree 0 in the inferred CM and `Phi_4 = 0` on all 16 states (a read-only sink cannot be part of an integrated whole). In addition, a synthetic control in which `T` is fully decoupled (constant `u_T = 0.5`, and `T` marginalized out of every other node) at the baseline `(a, p) = (0, 0)` must give `Phi_4 = 0` on all states.
- **C2 (Node-relabeling invariance on untied positive states)**: At `(a, p) = (0.5, 0.5)`, `eps = 0.05`, cyclic relabeling `(S, T, A, E) -> (T, A, E, S)` preserves `Phi_4` within `1e-12` on all positive-`Phi_4` states. (Non-positive states are recorded separately for the audit.)
- **C3 (High-noise collapse at `eps = 0.50`)**: At `eps = 0.50`, every TPM entry is 0.5; all subsystem `sia.phi` equal 0 on all states of all 15 noise-sweep cells at `eps = 0.50`, so no maximal complex exists.

## Pre-registered Hypotheses

- **H1 (Automation lock-in expels the teacher)**: At `(a = 1, p = 0, eps = 0.05)`, in all 3 rules, Teacher `T` inclusion is `0%`, the unique 4-node rate is `0%`, and `{A, E}` or `{S, A, E}` is the unique maximal complex on a strict majority (`> 50%`) of positive states.
- **H2 (Critical automation threshold `a_auto*`)**: At `p = 0`, `eps = 0.05`, defining `a_auto*` as the smallest grid value of `a_auto` at which `T` inclusion equals `0%`, every rule has `a_auto* <= 0.75`, and `T` inclusion is non-increasing in `a_auto` along `p = 0`.
- **H3 (Teacher-in-the-loop pedagogy integrates all four)**: At `a = 1`, raising `p` from `0` to `1` strictly increases the unique 4-node `{S, T, A, E}` rate in at least 2 of 3 rules, and at `(a = 1, p = 1)` the unique 4-node rate exceeds the unique `{S, T}` rate in at least 2 of 3 rules. If instead `p_teach` mainly restores the human `{S, T}` dyad, H3 is refuted.
- **H4 (Rule-family hierarchy)**: Averaged over the 72 main-grid cells other than `(a = 1, p = 0)`, both mean `max(0, Phi_4)` and mean unique 4-node rate follow the strict ordering `XOR > MAJ > AND`.
- **H5 (Noise robustness)**: For each rule, at the baseline regime `(a, p) = (0, 0)` and the teacher-steered automation regime `(1, 1)`, mean `max(0, Phi_4)` is non-increasing across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` and equals `0` at `eps = 0.50`; and at `eps = 0.30` the teacher-steered regime `(1, 1)` retains a strictly higher unique 4-node rate than closed automation `(1, 0)` in at least 2 of 3 rules.
- **H6 (PyPhi 4.0 upstream audit)**: Targeted audit probes on this grid (`cm=None` default vs. explicit CM, default `PRECISION = 6` vs. `13` near ghost automation `a = 1 - 1e-6`, negative `sia.phi` prevalence and relabeling invariance, `maximal_complex()` tie handling / `NullPhiStructure`, system cause/effect-state tie-breaking, and any other bug, warning, or ergonomics issue encountered) document at least 3 concrete, reproducible PyPhi 4.0 upstream issues with exact `file:line` references in `results/pyphi_audit.json`.
