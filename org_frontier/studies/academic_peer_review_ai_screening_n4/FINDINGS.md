# Findings: Academic Peer Review — Author, Reviewer, Editor & AI Desk-Screening (n = 4)

**Study**: `org_frontier/studies/academic_peer_review_ai_screening_n4`  
**Date**: 2026-12-18  
**Branch**: `study/dec18-peer-review-ai-n4`  
**Pre-registration**: [`hypotheses.md`](hypotheses.md) (Commit 1: `a024e8279`)  
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)  
**Scale**: 135 exact IIT-4.0 network cells (75 main grid at `eps = 0.05` + 60 review-noise cells), 2,160 full-network states, 23,760 `sia` evaluations. Grid evaluation took 114.3 s at `--jobs 2`; the full run including controls and the PyPhi audit took 603.9 s wall, inflated by heavy shared-box load (load average 13–20 on 8 cores) and by the four-permutation relabeling probe in the audit.

## Executive Summary

**Verdict tally**: `H1 S, H2 S, H3 R, H4 R, H5 R, H6 S` (Controls `C1–C3` all **PASS**).

- **Heavy AI desk-screening locks the Editor–AI loop and expels Author and Reviewer (`H1` supported).** At `(s_ai = 1, r_open = 0)`, the dyad `{E, S}` is the unique maximal complex on **100% (16/16)** of states in `AND`, `XOR`, and `MAJ`; Author `A` and Reviewer `R` inclusion are both **0.0%**, and the 4-node complex never wins.
- **The author drops out at the halfway point (`H2` supported).** Along `r_open = 0`, Author inclusion by `s_ai = 0, 0.25, 0.5, 0.75, 1.0` is `1.00, 1.00, 0.00, 0.00, 0.00` in all three rules, so `s_ai* = 0.5` everywhere and the decline is monotone. At `s_ai = 0.5`, 12 of 16 states are exact ties among maximal complexes, and Reviewer inclusion is 12.5%.
- **Open rebuttal restores the full 4-node pipeline only under `XOR` (`H3` refuted).** At `s_ai = 1`, raising `r_open` from 0 to 1 lifts the unique 4-node rate from 0% to **50.0% (8/16)** under `XOR` (the other 8 states are reducible), but it stays **0%** under `AND` and `MAJ`. Under `AND` at `(1, 1)`, the human triad `{A, R, E}` wins 6.25% while the 4-node complex wins 0%; under `MAJ` at `(1, 1)`, the whole system has `Phi_4 = 0` and the core splits into dyads (`{R, E}` 6/16, `{A, R}`, `{A, E}`, `{E, S}` 2/16 each, `{A, R, S}` 2/16). At full open rebuttal (`r_open = 1`) the outcome no longer depends on `s_ai` at all: results are identical for every `s_ai` in each rule.
- **Partial open rebuttal is where the author comes back under full AI screening.** At `s_ai = 1`, Author inclusion by `r_open = 0, 0.25, 0.5, 0.75, 1.0` is `XOR 0, 0, 0.8125, 0.875, 0.50`, `AND 0, 0, 0, 0.25, 0.3125`, `MAJ 0, 0, 0, 0.375, 0.375`. Under `XOR` at `(1, 0.5)`, `{A, R, S}` wins 13/16 states.
- **Rule hierarchy (`H4` refuted).** Over the 72 main cells other than `(1, 0)`, mean `max(0, Phi_4)` is `XOR 0.213457 > AND 0.071099 > MAJ 0.008326` bits, and mean unique 4-node rate is `XOR 0.1953 > AND 0.0130 > MAJ 0.0000`. `XOR` leads, but `AND` beats `MAJ`. Unique 4-node wins occur in 13/25 `XOR` cells, 5/25 `AND` cells (all at 6.25%), and 0/25 `MAJ` cells.
- **Noise (`H5` refuted on the retention clause).** Mean `max(0, Phi_4)` is non-increasing to 0 at `eps = 0.50` in every rule and regime. At `eps = 0.30`, only `XOR` keeps a higher unique 4-node rate under open rebuttal `(1, 1)` (50.0%) than under desk-screening `(1, 0)` (0%); `AND` and `MAJ` are 0% in both (retention 1/3 rules). Note that `Phi_4 = 0` at `(0, 0)` and `(1, 0)` for all `eps`, because `S` (resp. `A`, `R`) is a read-only sink there.

## Controls

| Control | Description | Measured value | Status |
|---|---|---|---|
| **C1** | A-decoupled desk-reject `(s_ai = 1, r_open = 0)`, 3 rules | `A` out-degree 0; `max Phi_4 = 0.000000`; `incl(A) = 0`; synthetic fully decoupled `A` gives `max abs Phi_4 = 0` | **PASS** |
| **C2** | Cyclic relabeling `(A,R,E,S)->(R,E,S,A)` at `(0.5, 0.5)` on positive states | 5 positive states checked, `max_pos_diff = 0.00e+00` | **PASS** |
| **C3** | High-noise collapse at `eps = 0.50` | 15 cells, all TPM entries 0.5, 0 nonzero `sia` values, 0 positive states | **PASS** |

Main-grid tie states (exact ties among maximal complexes): 41 of 1,113 positive states.

## Hypothesis Verdicts

| Hypothesis | Verdict | Headline numbers |
|---|---|---|
| H1 AI desk-screen lock-in | **S** | `{E,S}` unique on 16/16 states in AND, XOR, MAJ; `incl(A) = incl(R) = 0`; u4 = 0 |
| H2 Threshold `s_ai*` | **S** | `s_ai* = 0.5` in all 3 rules; `incl(A)` = 1, 1, 0, 0, 0 (monotone) |
| H3 Open rebuttal restores 4-node | **R** | At `(1,1)` u4: AND 0%, XOR 50.0%, MAJ 0%; increase in 1/3 rules |
| H4 `XOR > MAJ > AND` | **R** | phi4: XOR 0.213457 > AND 0.071099 > MAJ 0.008326 |
| H5 Noise decay + retention | **R** | Monotone decay holds; retention 1/3 rules at `eps = 0.30` |
| H6 PyPhi audit >= 3 issues | **S** | 7 issues logged |

## PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

All 77 `site-packages/pyphi/*.py` files had identical SHA-256 before and after the run. No Python warnings were emitted.

| ID | Location | Finding |
|---|---|---|
| `PYPHI-PRAI-01` | `pyphi/network.py:94-106` | `Network(tpm, cm=None)` defaults to an all-ones CM. At `(s_ai=1, r_open=0)` (`A`, `R` sinks) this slows `sia` by **18.26x (AND) – 19.64x (XOR)** and yields 4 spurious negative `sia.phi` states per rule (worst `-0.749510`), while positive values agree (`max_abs_diff_pos = 0`). |
| `PYPHI-PRAI-02` | `pyphi/tpm.py:470-477`, `pyphi/conf.py:722` | Ghost screening `s_ai = 1 - 1e-6` adds 3 edges per rule by exact `!=` inference; `sia` slows **58.36x – 62.44x** vs `s_ai = 1`. `PRECISION = 6` vs 13 changes the MIP on 4/16 states and flips 2/16 states from `0.0`/`-0.0` to `+1.113e-06` per rule (max error `1.0e-06`). The installed default `PRECISION` is 13. |
| `PYPHI-PRAI-03` | `pyphi/new_big_phi/__init__.py:297-413` | Negative `sia.phi` on **12.63% (3,001/23,760)** calls, worst `-1.667952`. Cyclic relabeling breaks **25/32** negative states (max diff **0.217706** bits) but 0/5 positive states. |
| `PYPHI-PRAI-04` | `pyphi/new_big_phi/__init__.py:578-582` | `maximal_complex()` returns `NullPhiStructure` without `.node_indices` on **34/240 (14.17%)** direct calls. |
| `PYPHI-PRAI-05` | `pyphi/tpm.py:329-345` | `ExplicitTPM(tpm).conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D state-by-node TPM. |
| `PYPHI-PRAI-06` | `pyphi/new_big_phi/__init__.py:32-61` (docstring line 41: "State ties are arbitrarily broken (for now).") | System cause/effect states are tied on **321/1,200** whole-system states. Specified system states are not equivariant under relabeling: mismatches on 67 (cycle), 9 (`A<->R`), 93 (reverse), 30 (`E<->S`) of 1,200 checks, and the tie-set size differs between labellings (e.g. `AND (0, 0.5)` state `(1,0,0,0)`: 4 tied cause states vs 2 after cyclic relabeling). Positive `Phi_4` is invariant (0 breaks in 217 checks per permutation), but non-positive `sia.phi` changes on 538, 508, 497, 62 checks. |
| `PYPHI-PRAI-07` | `pyphi/new_big_phi/__init__.py:350-352` | Dead code: `if partitions == "GENERAL":` nested inside `if partitions is None:` can never execute. |

## Reproduction

```bash
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.academic_peer_review_ai_screening_n4.study --jobs 2
PYPHI_WELCOME_OFF=1 python ci/reproduce.py academic-peer-review-ai-screening-n4-quick
```

The `--quick` check runs 42 cells (8,976 `sia` calls), skips audit probes 04 and 06, and checks H5 monotonicity over `eps in {0.05, 0.30, 0.50}`; its H4 means are over the quick subset, so they differ from the full-grid means above.
