# Algorithmic Hospital ER Triage & Bed Allocation (n = 4) — Findings

Study: `org_frontier/studies/hospital_triage_bed_allocation_ai_n4/`. Pre-registration: `hypotheses.md` (Commit 1 `05a4e7a6d`, pushed alone before any run).
All numbers below come from `results/grid_results.csv`, `results/summary.json` and `results/pyphi_audit.json`, produced by `study.py`.

## Setup

Four binary nodes: Patient `P`, ER Clinician `C`, Triage/Acuity Algorithm `A`, Bed-Capacity Manager `B`. This models resource rationing under surge congestion, not diagnostic decision support (see `clinical_ai_diagnostic_triad_n4`).

- `k` (capacity pressure / algorithmic bed-gatekeeping): as `k` rises, `A` is rewritten by `B` and `B` is rewritten by `A`, closing the throughput loop `A <-> B`.
- `o` (clinician override / direct bedside patient–clinician feedback): as `o` rises, `C` decides from `P` and `P` responds to `C`. At `o = 0`, `P` only keeps its own state.
- Rules: `AND`, `XOR`, `MAJ`. Symmetric noise `eps`.

Scale: 153 cells = 75 main (`eps = 0.05`, 5 `k` x 5 `o` x 3 rules) + 60 noise (`eps` in {0.01, 0.15, 0.30, 0.50} at 5 corners x 3 rules) + 15 deterministic anchors (`eps = 0.0`) + 3 `P`-decoupled control cells. 25,817 exact IIT-4.0 `sia` calls. Full run wall time 162.85 s with `--jobs 2` on a shared box under heavy load (load average about 17–26). PyPhi 4.0 pinned at `b78d0e342`, `PRECISION = 13`; `graphillion` is a stub on this box (not used by `sia`). SHA-256 over `site-packages/pyphi/*.py` was identical before and after the runs.

For each reachable state, every subsystem of size >= 2 is scored with `max(0, sia.phi)`, and the maximal complex is the subsystem with the highest score (ties within 1e-9 tracked, including which subsystems tie). Rates are over reachable states unless stated.

`--quick` mode runs 36 cells (the 18 main cells with `o = 0` or `(k = 1, o = 1)`, 3 C1 cells, 15 noise cells at `eps = 0.50`) and trims two audit probes to one rule. It scores H1, H2, H3 and H6 and reports H4 and H5 as "not scored (quick)", because H4 needs the whole main grid and H5 needs the noise sweep. Quick wall time was 31.7 s and 42.9 s in two runs under load.

## Controls

| Control | Result |
|---|---|
| C1 `P`-decoupled (`k = 0, o = 0.5, eps = 0.05`) | PASS: 0% `P` inclusion and `Phi_4 = 0` in all 3 rules |
| C2 relabeling `(P,C,A,B) -> (B,A,C,P)` on untied positive states | PASS: 11 untied positive states, max diff 2.78e-17 |
| C3 high-noise collapse at `eps = 0.50` | PASS: 0 positive states across 12 cells |

## Hypothesis verdicts: H1 R, H2 S, H3 R, H4 S, H5 S, H6 S

### H1 — Surge gatekeeping capture by `{A, B}` decouples `P` and `C`: REFUTED
At `o = 0, k >= 0.5, eps = 0.05` (9 cells), combined `P`-or-`C` inclusion reaches 37.5% (XOR at `k = 0.5`), so the 0.0% requirement fails. The capture part does hold: of 140 positive states, 133 (95.0%) have `{A, B}` as their only maximal complex. At `k >= 0.75` the claim holds cell by cell: `{A, B}` wins 16/16 states and `P`-or-`C` inclusion is 0.0% in all 3 rules. The exceptions are at `k = 0.5`: XOR keeps the clinician in on 6/16 states (`{C, A}` on 4, `{C, A, B}` on 2), and AND keeps the clinician in on 1/16 states (`{C, A, B}`). The Patient `P` is never included at `o = 0` (0.0% in every `o = 0` cell), because without bedside feedback `P` receives nothing.

### H2 — Threshold in `k` for bedside expulsion: SUPPORTED
At `o = 0`, combined `P`-or-`C` inclusion (which is all clinician inclusion) across `k = 0, 0.25, 0.5, 0.75, 1.0`:
- AND: [0.125, 0.125, 0.0625, 0.0, 0.0], reaches 0 at `k = 0.75`
- XOR: [0.5, 0.875, 0.375, 0.0, 0.0], reaches 0 at `k = 0.75`
- MAJ: [0.4375, 0.375, 0.0, 0.0, 0.0], reaches 0 at `k = 0.5`

Each rule starts above 0 and falls to 0 at one step, then stays at 0. The drop is not monotone before the threshold: XOR rises from 0.5 to 0.875 between `k = 0` and `k = 0.25`.

### H3 — Clinician override restores whole-ER integration: REFUTED
At `k = 1.0`, raising `o` from 0 to 1 raises combined `P`-or-`C` inclusion from 0.0% to 100.0% in all 3 rules (`P` and `C` each 100.0%). But the unique 4-node win rate at `(k = 1, o = 1)` is 0.0%, and the unique `{P, C}` win rate is also 0.0%, so the strict comparison fails. What happens instead is a split: on 16/16 states in every rule, the maximal complex is an exact tie between the bedside dyad `{P, C}` and the throughput dyad `{A, B}`, and mean `max(0, Phi_4)` is 0. The split appears only at full override: at `k = 1`, `o <= 0.75`, `{A, B}` still wins 16/16 states and `P`-or-`C` inclusion is 0.0% in all 3 rules. The same `{P, C}` vs `{A, B}` tie holds at the deterministic anchor `(k = 1, o = 1, eps = 0)` on 16/16 states in all 3 rules.

Across the main grid, the 4-node whole wins uniquely on only 2 states, both XOR at `o = 0.5` (`k = 0` and `k = 0.25`, 1/16 states each). Of 57 tied states in the main grid, 54 are `{P, C}` vs `{A, B}` ties.

At partial override, the bedside dyad can win outright when surge is not full. For example, at `o = 0.75`, `{P, C}` is the unique winner on 16/16 states for every rule at `k <= 0.5`, and at `k = 0.75` on 12/16 XOR and 8/16 MAJ states but only 5/16 AND states.

### H4 — Rule ordering of whole-ER integration: SUPPORTED
Mean `max(0, Phi_4)` across the 25 main cells per rule: XOR 0.013372 > AND 0.006332 > MAJ 0.004795 bits.

### H5 — Noise monotonicity: SUPPORTED
All 15 rule-corner sweeps are non-increasing across `eps = 0.01, 0.05, 0.15, 0.30, 0.50`. Twelve of them (the four corners `(0,0), (1,0), (0,1), (1,1)`) are 0 at every `eps`. The interior corner `(0.5, 0.5)` falls steadily: AND 0.019304 -> 0.017371 -> 0.010850 -> 0.003337 -> 0; XOR 0.053174 -> 0.046011 -> 0.029413 -> 0.010914 -> 0; MAJ 0.027073 -> 0.024552 -> 0.018049 -> 0.008534 -> 0.

## PyPhi 4.0 upstream audit (H6: SUPPORTED, 9 issues)

| ID | Severity | Location | Finding |
|---|---|---|---|
| PYPHI-HOSP-01 | high | `pyphi/new_big_phi/__init__.py:297-413` | Negative `sia.phi` on 3,040/25,289 calls (12.02%), worst -2.149124 bits; relabeling changes 16/28 negative states (max diff 0.167663 bits), while 11/11 untied positive states are invariant |
| PYPHI-HOSP-02 | medium | `pyphi/network.py:94-106` | `Network(tpm, cm=None)` assumes all-ones connectivity; at `(k = 1, o = 0)` mean slowdown 15.14x, no value changes |
| PYPHI-HOSP-03 | medium | `pyphi/new_big_phi/__init__.py:578-582` | `maximal_complex()` returns one winner; 51/208 positive states at the corners (24.52%) have tied maximal complexes, including the `{P, C}` vs `{A, B}` splits; no `NullPhiStructure` returns in 240 calls here |
| PYPHI-HOSP-04 | medium | `pyphi/tpm.py:446-488`; `pyphi/new_big_phi/__init__.py:297-413` | `infer_edge()` exact `!=` counts an `o = 1e-6` ghost bedside edge as real (11 -> 13 edges), mean slowdown 36.82x; `PRECISION = 6` vs 13 changes the partition on 13 states, max error 0.501684 bits |
| PYPHI-HOSP-05 | low | `pyphi/new_big_phi/__init__.py:32-62, 369-370` | Silent cause/effect `system_state` ties on 2,471/25,289 calls (9.77%) |
| PYPHI-HOSP-06 | low | `pyphi/exceptions.py:16-19` | `StateUnreachableError` message doubles after pickling |
| PYPHI-HOSP-07 | low | `pyphi/new_big_phi/__init__.py:350, 352` | Unreachable `partitions == "GENERAL"` branch inside `if partitions is None:` |
| PYPHI-HOSP-08 | medium | `pyphi/tpm.py:329-345`; `pyphi/convert.py:218-300` | `ExplicitTPM.conditionally_independent()` crashes on a valid 2D TPM: `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` |
| PYPHI-HOSP-09 | high | `pyphi/convert.py:218-300`; `pyphi/tpm.py:473-488` | `sbn2sbs -> sbs2sbn` round trip returns shape (2,2,2,2,4) with up to 1.11e-16 drift; `infer_cm()` then changes connectivity on 75/75 main networks and adds 338 spurious edges |

No PyPhi warnings were captured in the parent process.

## Reading

Under surge pressure with no clinician override, the algorithm and the bed manager form the core of the ER, and the patient is never part of it. The clinician stays partly in at moderate pressure (`k = 0.5`) under XOR and AND, and drops out by `k = 0.75`. Full clinician override at full surge brings the patient and clinician back, but as a separate bedside dyad that ties exactly with the throughput dyad; it does not rebuild one ER-wide system. Partial override (`o <= 0.75`) at full surge changes nothing.

Limits: four binary nodes, linear mixing between regimes, three symmetric rules, one main noise level plus a sweep and anchors.
