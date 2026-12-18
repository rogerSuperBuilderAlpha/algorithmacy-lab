# Findings: Predictive Policing Dispatch, Precinct, Community & Arrest-Data Feedback (n = 4)

**Study**: `org_frontier/studies/predictive_policing_feedback_loop_n4`  
**Date**: 2026-12-18  
**Branch**: `study/dec18-predictive-policing-n4`  
**Pre-registration**: [`hypotheses.md`](hypotheses.md) (Commit 1: `470d3db9`)  
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)  
**Scale**: 135 exact IIT-4.0 network cells (75 main grid at `eps = 0.05` + 60 noise-sweep cells), 2,160 full-network states, 23,760 `sia` evaluations (runtime 144.2s at `--jobs 2`).

## Executive Summary

**Verdict tally**: `H1 S, H2 R, H3 R, H4 R, H5 S, H6 S` (Controls `C1–C3` all **PASS**).

- **Closed arrest feedback locks the officer-algorithm-database loop and expels the community (`H1` supported).** At `(f_loop = 1, c_over = 0)`, the loop triad `{O, P, D}` is the unique maximal complex on **16/16** states in `AND`, `XOR`, and `MAJ`; Community `M` inclusion is **0.0%**, the 4-node rate is **0%**, and the algorithm-database dyad `{P, D}` never wins on its own. The same `{O, P, D}` lock holds on 16/16 states for every `f_loop >= 0.5` at `c_over = 0`, and on 8/16 states at `f_loop = 0.25`.
- **The community-exclusion threshold depends on the rule and is not monotone (`H2` refuted).** Along `c_over = 0.25`, `M` inclusion by `f_loop = 0, 0.25, 0.5, 0.75, 1` is `AND: 0.50, 0.4375, 0.125, 0, 0` (`f* = 0.75`), `MAJ: 0.50, 0.4375, 0, 0, 0` (`f* = 0.50`), and `XOR: 0.25, 0.50, 0.0625, 0, 0` (`f* = 0.75`). Under `XOR`, tightening feedback from 0 to 0.25 *raises* community inclusion from 25% to 50%.
- **Full community oversight restores 4-node integration only under `XOR` (`H3` refuted).** At `f_loop = 1`, raising `c_over` from 0 to 1 lifts the unique 4-node rate from 0% to **50.0% (8/16 states; the other 8 have no positive complex)** under `XOR`, with mean `max(0, Phi_4)` rising from 0 to **0.436225** bits and loop-core wins at 0%. Under `AND` and `MAJ` the 4-node rate stays **0%**: oversight brings `M` back (inclusion 50.0% `AND`, 75.0% `MAJ`) but inside community dyads `{M, O}`/`{M, D}` (`AND`: `{M, D}` 6, `{M, O}` 2, `{O, P, D}` 5, none 3; `MAJ`: `{M, D}` 8, `{M, O}` 4, `{O, P, D}` 4). So under monotone rules, oversight moves the core toward the community without reuniting all four parts.
- **Only `XOR` ever produces a unique 4-node complex.** Unique `{M, O, P, D}` wins occur in 6 of 75 main-grid cells, all `XOR`: `(0.5, 0.5)` 6.25%, `(0.75, 0.5)` 6.25%, `(0.75, 0.75)` 37.5%, `(0.75, 1)` 50.0%, `(1, 0.75)` 50.0%, `(1, 1)` 50.0%. `AND` and `MAJ` have 0 unique 4-node wins in all 25 cells each.
- **Rule hierarchy (`H4` refuted).** Over the 72 main-grid cells other than `(1, 0)`, mean `max(0, Phi_4)` is `XOR 0.043485 > AND 0.013977 > MAJ 0.006740` bits, and mean unique 4-node rate is `XOR 0.0833 > AND 0.0000 = MAJ 0.0000`. `XOR` leads, but `AND` beats `MAJ`.
- **Noise robustness (`H5` supported).** At `(1, 1)`, mean `max(0, Phi_4)` falls monotonically to 0 at `eps = 0.50` in every rule (e.g. `XOR`: 0.487673, 0.436225, 0.297553, 0.109540, 0). At `eps = 0.30`, community inclusion at `(1, 1)` is **50.0%** vs **0.0%** at `(1, 0)` in all 3 rules. Caveat: `Phi_4` is identically 0 at `(1, 0)` for every `eps` because `M` is structurally decoupled, so the monotone-decay clause is trivially true there. Under `MAJ` at `(1, 1)`, `M` inclusion is non-monotone in noise (62.5% at `eps = 0.01`, 75.0% at 0.05 and 0.15, 50.0% at 0.30).

Main-grid tie states (exact ties among maximal complexes): 64 of 1,051 positive states, concentrated at `f_loop = 0` (e.g. `MAJ (0, 1)` is tied on all 16 states).

## Controls

| Control | Description | Measured value | Status |
|---|---|---|---|
| **C1** | `M`-decoupled runaway loop `(f_loop = 1, c_over = 0)`, 3 rules | `M` in-degree 0 and out-degree 0; `max Phi_4 = 0.000000`; `incl(M) = 0`; all 15 `c_over = 0` main cells have `M` decoupled | **PASS** |
| **C2** | Cyclic relabeling `(M,O,P,D)->(O,P,D,M)` at `(0.5, 0.5)` | 9 positive states checked, `max_pos_diff = 1.11e-16` | **PASS** |
| **C3** | High-noise collapse at `eps = 0.50` | 15 cells, all TPM entries 0.5, 0 nonzero `sia` values, 0 positive states | **PASS** |

C2 is scoped to `(0.5, 0.5)` as pre-registered. An extended relabeling check found one positive-`Phi_4` break elsewhere, traced to arbitrary system cause-state tie-breaking (`PYPHI-POL-06`); it is reported as a PyPhi issue, not a control failure.

## Hypothesis Verdicts

| Hypothesis | Verdict | Headline numbers |
|---|---|---|
| H1 Runaway arrest-feedback lock-in | **S** | `{O,P,D}` unique on 16/16 states in AND, XOR, MAJ; `incl(M) = 0`; u4 = 0; `{P,D}` alone 0 |
| H2 Threshold `f_loop*` at `c_over = 0.25` | **R** | `f*`: AND 0.75, MAJ 0.50, XOR 0.75; XOR non-monotone (0.25 -> 0.50) |
| H3 Oversight restores 4-node integration | **R** | At `(1,1)` u4 = 0% AND, **50%** XOR, 0% MAJ; increase in 1/3 rules |
| H4 `XOR > MAJ > AND` | **R** | phi4: XOR 0.043485 > AND 0.013977 > MAJ 0.006740 |
| H5 Noise robustness | **S** | Monotone decay to 0; retention 3/3 rules at `eps = 0.30` (50% vs 0%) |
| H6 PyPhi audit >= 3 issues | **S** | 6 issues logged |

## PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

All 77 `site-packages/pyphi/*.py` files had identical SHA-256 before and after the run. No Python warnings were emitted.

| ID | Location | Finding |
|---|---|---|
| `PYPHI-POL-01` | `pyphi/network.py:58`, `pyphi/network.py:94-100` | `Network(tpm, cm=None)` defaults to an all-ones CM. At `(1, 0)` (`M` decoupled) this slows `sia` by **15.39x (AND) – 17.28x (MAJ)**; positive values agree (`max_abs_diff_pos = 1.37e-16`). |
| `PYPHI-POL-02` | `pyphi/tpm.py:446-477` (exact `!=` at line 473), `pyphi/conf.py:722` | Ghost oversight `c_over = 1e-6` at `f_loop = 1` adds **5** edges per rule; `sia` slows **37.87x (AND), 68.53x (XOR), 39.72x (MAJ)** vs `c_over = 0` for `abs(Phi_4) <= 5.42e-6`. `PRECISION = 6` vs 13 changes the MIP on 3 (AND), 8 (XOR), 8 (MAJ) of 16 states and changes the sign on 6, 6, 11 states (max error 1.73e-6 bits). |
| `PYPHI-POL-03` | `pyphi/new_big_phi/__init__.py:297-413` | Negative `sia.phi` on **7.49% (1,780/23,760)** calls, worst **-1.369795**. C2 relabeling breaks **20/26** non-positive states (max diff 0.303363 bits) but 0/9 positive states. Extended relabeling (XOR `(0.75, 0.75)`, and `(1, 0.5)`, `(1, 1)` in all rules) breaks 46/79 non-positive states (max 0.487893) and 1/34 positive states. |
| `PYPHI-POL-04` | `pyphi/new_big_phi/__init__.py:578-582`, `519-526` | `maximal_complex()` returns `NullPhiStructure` without `.node_indices` on **25/240 (10.42%)** calls, and returns a single winner on **18/18** exact ties found by the subset census. |
| `PYPHI-POL-05` | `pyphi/tpm.py:329-345` | `ExplicitTPM(tpm).conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D state-by-node TPM. |
| `PYPHI-POL-06` | `pyphi/new_big_phi/__init__.py:32-61` (note "State ties are arbitrarily broken" at line 40; `TODO(ties)` at line 50), `pyphi/conf.py:901` | **High.** Arbitrary choice among tied system cause states breaks relabeling invariance on a positive state. Minimal reproducer: `XOR`, `f_loop = 0.75`, `c_over = 0.75`, `eps = 0.05`, state `(M,O,P,D) = (0,1,1,1)`. Cause states `(0,1,1,1)` and `(1,0,0,0)` tie at `II_c = 0.607772`; PyPhi picks `(1,0,0,0)` and returns `Phi_4 = 0.107240`, while forcing `(0,1,1,1)` gives `0.347647`. The cyclically relabeled twin state `(1,1,1,0)` picks the image of `(0,1,1,1)` and returns **0.347647**. A separate diagnostic scan of the 60 main-grid cells with `c_over > 0` (960 states) found system-state ties on 366 states, 63 of which give different `Phi_4` depending on the tied choice; only this one involves positive `Phi_4`. |

## Reproduction

```bash
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.predictive_policing_feedback_loop_n4.study --jobs 2
PYPHI_WELCOME_OFF=1 python ci/reproduce.py predictive-policing-feedback-loop-n4-quick
```
