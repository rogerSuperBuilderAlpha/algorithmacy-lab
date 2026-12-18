# Findings: AI Tutor, Student, Teacher & Automated Assessment Coordination (n = 4)

**Study**: `org_frontier/studies/ai_tutor_student_teacher_curriculum_n4`  
**Date**: 2026-12-18  
**Branch**: `study/dec18-ai-tutor-classroom-n4`  
**Pre-registration**: [`hypotheses.md`](hypotheses.md) (Commit 1: `15346aec6`)  
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)  
**Scale**: 135 exact IIT-4.0 network cells (75 main grid at `eps = 0.05` + 60 noise cells), 2,160 full-network states, 23,760 `sia` evaluations (runtime 258.1s at `--jobs 2`).

## Executive Summary

**Verdict tally**: `H1 R, H2 S, H3 R, H4 R, H5 S, H6 S` (Controls `C1–C3` all **PASS**).

- **Closed automation expels the teacher, but the automated loop does not always lock into `{A, E}` or `{S, A, E}` (`H1` refuted).** At `(a = 1, p = 0)` Teacher `T` inclusion is **0.0%** and the unique 4-node rate is **0.0%** in all three rules. But `{A, E}` or `{S, A, E}` is the unique maximal complex on only **35.71%** of positive states under `AND` (`{SA: 3, SE: 4, AE: 3, SAE: 2}` of 14 positive states, 2 ties) and **37.50%** under `MAJ` (`{SA: 4, SE: 4, AE: 4, SAE: 2}` of 16, 2 ties). Only `XOR` locks in: `{S, A, E}` wins **8/8** positive states (100%). Under `AND` and `MAJ` the closed automated loop fragments into student–tutor, student–assessment, and tutor–assessment dyads.
- **Teacher marginalization threshold (`H2` supported).** Along `p = 0`, `T` inclusion falls monotonically to 0% at `a_auto* = 0.75` (`AND`: 0.5625, 0.5625, 0.1875, 0, 0; `XOR`: 0.5, 0.5, 0.125, 0, 0) and at `a_auto* = 0.5` (`MAJ`: 0.625, 0.25, 0, 0, 0).
- **Teacher-in-the-loop pedagogy integrates all four only under parity (`XOR`) (`H3` refuted).** At `a = 1`, raising `p` from 0 to 1 lifts the unique 4-node rate in 2 of 3 rules (`AND` 0 → 6.25%, `XOR` 0 → **100%**), but the unique 4-node rate exceeds the unique `{S, T}` rate only under `XOR` (100% vs 0%). Under `AND` at `(1, 1)` both are 6.25% (1/16 states each; the single 4-node state `(1,1,1,1)` has `Phi_4 = 8.299779`). Under `MAJ` at `(1, 1)` the unique 4-node rate stays 0%: **14/16 states are exact ties among dyads** (e.g. `{T, A}`, `{T, E}`, `{A, E}` tie at `0.335546`; `{S, A}`, `{S, E}`, `{T, A}`, `{T, E}` tie at `1.611903`), even though `Phi_4` is positive on several of them (`1.270456`). Mean `max(0, Phi_4)` at `(1, 1)` is `AND 0.518736`, `XOR 3.016929`, `MAJ 0.476421`. Teacher pedagogy does not revert to `{S, T}` either (`{S, T}` unique on at most 1/16 states).
- **Assessment only enters the loop once automation starts.** At `a = 0` the inferred CM has no outgoing edges from `E` (nobody reads assessment), so `Phi_4 = 0` and the cores are `{S, T}`, `{S, A}`, `{T, A}`, `{S, T, A}` subsets.
- **Rule hierarchy (`H4` refuted).** Over the 72 main cells other than `(1, 0)`, mean `max(0, Phi_4)` is `XOR 0.263028 > AND 0.060573 > MAJ 0.045963` bits; mean unique 4-node rate is `XOR 0.151042 > AND 0.002604 > MAJ 0.000000`. `XOR` leads, but `AND` beats `MAJ`, and `MAJ` never produces a unique 4-node complex.
- **Noise (`H5` supported).** Mean `max(0, Phi_4)` is non-increasing across `eps` and 0 at `eps = 0.50` in every rule and regime. At `eps = 0.30`, teacher-steered `(1, 1)` keeps a unique 4-node core on 6.25% (`AND`) and 100% (`XOR`) of states vs 0% at closed automation `(1, 0)` (retention 2/3; `MAJ` 0% vs 0%).

Main-grid tie states: 102 of 1,079 positive states.

## Controls

| Control | Description | Measured value | Status |
|---|---|---|---|
| **C1** | `T`-decoupled closed automation `(a = 1, p = 0)`, 3 rules | `T` out-degree 0; `max Phi_4 = 0.000000`; `incl(T) = 0`; synthetic fully decoupled `T` at baseline gives `max abs Phi_4 = 0` | **PASS** |
| **C2** | Cyclic relabeling `(S,T,A,E)->(T,A,E,S)` at `(0.5, 0.5)` | 9 positive states checked, `max_pos_diff = 2.22e-16` | **PASS** |
| **C3** | High-noise collapse at `eps = 0.50` | 15 cells, all TPM entries 0.5, 0 nonzero `sia` values, 0 positive states | **PASS** |

## Hypothesis Verdicts

| Hypothesis | Verdict | Headline numbers |
|---|---|---|
| H1 Automation lock-in expels teacher | **R** | `incl(T) = 0`, u4 = 0 in all rules; `{A,E}`/`{S,A,E}` share of positive states AND 35.71%, XOR 100%, MAJ 37.50% |
| H2 Threshold `a_auto*` | **S** | `a*`: AND 0.75, XOR 0.75, MAJ 0.5; monotone in all rules |
| H3 Teacher-in-the-loop integrates 4 | **R** | u4 at (1,1): AND 6.25% (= `{S,T}` 6.25%), XOR 100%, MAJ 0% (14/16 tie states); exceeds `{S,T}` in 1/3 rules |
| H4 `XOR > MAJ > AND` | **R** | phi4: XOR 0.263028 > AND 0.060573 > MAJ 0.045963 |
| H5 Noise decay + retention | **S** | Monotone decay to 0; retention 2/3 rules at `eps = 0.30` |
| H6 PyPhi audit >= 3 issues | **S** | 7 issues logged |

## PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

All 77 `site-packages/pyphi/*.py` files had identical SHA-256 before and after the run. No Python warnings were emitted.

| ID | Location | Finding |
|---|---|---|
| `PYPHI-TUTOR-01` | `pyphi/network.py:98` | `Network(tpm, cm=None)` defaults to an all-ones CM. At `(a=1, p=0)` (`T` read-only sink) this slows `sia` by **20.01x (XOR) – 23.07x (AND)** and produces spurious negative `sia.phi` on 7 (AND), 12 (XOR), 1 (MAJ) of 16 states (worst `-0.760672`), while positive values agree (`max_abs_diff_pos = 0`). |
| `PYPHI-TUTOR-02` | `pyphi/tpm.py:473`, `pyphi/conf.py:722` | Ghost teacher edges at `a = 1 - 1e-6` add 4 edges per rule by exact `!=` inference; `sia` slows **43.16x (AND) – 52.93x (XOR)** vs `a = 1` while `Phi_4 <= 1.03e-6`. `PRECISION = 6` vs 13 changes MIPs on 1 (AND) and 6 (MAJ) of 16 states, changes sign on 2 (AND), 2 (XOR), 8 (MAJ) states, with max error **0.147155** bits (AND). |
| `PYPHI-TUTOR-03` | `pyphi/new_big_phi/__init__.py:297-413` | Negative `sia.phi` on **12.53% (2,977/23,760)** calls, worst `-3.376189`. Cyclic relabeling breaks **22/24** negative states (max diff **0.335620** bits) but 0/9 positive states (`<= 2.22e-16`). |
| `PYPHI-TUTOR-04` | `pyphi/new_big_phi/__init__.py:578-582, 519` | `maximal_complex()` returns `NullPhiStructure` without usable `.node_indices` on **38/240 (15.83%)** direct calls. |
| `PYPHI-TUTOR-05` | `pyphi/tpm.py:329` | `ExplicitTPM(tpm).conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D state-by-node TPM. |
| `PYPHI-TUTOR-06` | `pyphi/new_big_phi/__init__.py:578-582` | `maximal_complex()` silently resolves exact ties among maximal complexes by returning one candidate: at `MAJ (1, 1)`, 14/16 states tie among 3–4 dyads, and it returns e.g. `{A, E}` for state `(1,0,0,0)` where `{T, A}`, `{T, E}`, `{A, E}` tie at `0.335546`. A relabeling sweep over all 75 main cells (4 permutations, 4,800 `maximal_complex()` calls) found the returned complex changed under relabeling in **250 of 408** tie-state evaluations across **33** cells (`results/mc_tie_probe.txt`). Our own maximal-complex counts record such states as `TIE` rather than assigning a winner. |
| `PYPHI-TUTOR-07` | `pyphi/new_big_phi/__init__.py:350-352` | Dead code: `if partitions == "GENERAL":` nested inside `if partitions is None:` can never be true. |

Additional probe: cyclic relabeling of `Phi_4` over all 75 main cells (1,200 states) found **0** positive-`Phi_4` breaks and 365 non-positive breaks, so system specified-state tie-breaking (`pyphi/new_big_phi/__init__.py:40`) did not affect positive `Phi_4` on this grid.

Note: the installed PyPhi default `PRECISION` is 13 (`pyphi/conf.py:722`); the `PRECISION = 6` probe is a coarser non-default setting.

## Reproduction

```bash
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.ai_tutor_student_teacher_curriculum_n4.study --jobs 2
PYPHI_WELCOME_OFF=1 python ci/reproduce.py ai-tutor-student-teacher-curriculum-n4-quick
```
