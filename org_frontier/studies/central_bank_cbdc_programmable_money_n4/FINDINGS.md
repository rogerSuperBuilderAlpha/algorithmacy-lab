# Programmable Money / CBDC Policy Transmission & Commercial Bank Disintermediation (n = 4) — Findings

Study: `org_frontier/studies/central_bank_cbdc_programmable_money_n4/`. Pre-registration: `hypotheses.md` (Commit 1 on `study/dec18-cbdc-programmable-n4`, pushed before any run).
All numbers below come from `results/grid_results.csv`, `results/summary.json` and `results/pyphi_audit.json`, produced by `study.py`.

## Setup

Four binary nodes: Household `H`, Commercial Bank `B`, Programmable Payment Ledger `L`, Central Bank `C`.

- `d` (direct central-bank programmability / retail disintermediation): as `d` rises, `H` reads `L` and `C` instead of `B`, `L` records household payments under central-bank rules instead of bank settlement, and `C` reads the ledger alone unless the bank stays coupled.
- `c` (commercial-bank credit-intermediation coupling): as `c` rises, `B` reads `H` and `L`, and `B` writes into `L` and `C`. At `c = 0`, `B` keeps only its own state.
- Rules: `AND`, `XOR`, `MAJ`. Symmetric noise `eps`.

Scale: 153 cells = 75 main (`eps = 0.05`, 5 `d` x 5 `c` x 3 rules) + 60 noise (`eps` in {0.01, 0.15, 0.30, 0.50} at 5 corners x 3 rules) + 15 deterministic anchors (`eps = 0.0`) + 3 `B`-decoupled control cells. 25,656 exact IIT-4.0 `sia` calls. Full run wall time 317.45 s with `--jobs 2` (the box was shared, load average about 16-26). PyPhi 4.0 pinned at `b78d0e342`, `PRECISION = 13`; `graphillion` is a stub on this box (not used by `sia`). SHA-256 over `site-packages/pyphi/*.py` was `4fc999d0...0850b5` before and after the runs.

For each reachable state, every subsystem of size >= 2 is scored with `max(0, sia.phi)`, and the maximal complex is the subsystem with the highest score (ties within 1e-9 tracked). Rates are over reachable states unless stated.

## Controls

| Control | Result |
|---|---|
| C1 `B`-decoupled (`d = 0, c = 1, eps = 0.05`) | PASS: 0% `B` inclusion and `Phi_4 = 0` in all 3 rules |
| C2 relabeling `(H,B,L,C) -> (C,L,B,H)` on untied positive states | PASS: 3 untied positive states, max diff 0.00e+00 |
| C3 high-noise collapse at `eps = 0.50` | PASS: 0 positive states across 12 cells |

## Hypothesis verdicts: H1 R, H2 R, H3 R, H4 S, H5 S, H6 S

### H1 — Full direct programmability without bank coupling excludes B and collapses into {L, C} rather than {H, L}: REFUTED
At `(d = 1, c = 0)`, `B` inclusion is 0.0% in all 3 rules, so the exclusion half holds. The collapse half holds only for MAJ:
- AND: 2 positive states, both ties between maximal complexes; 0 unique `{L, C}` wins and 0 unique `{H, L}` wins.
- XOR: 8 positive states, all won uniquely by `{H, L, C}`; 0 `{L, C}` and 0 `{H, L}`.
- MAJ: 12 positive states; `{L, C}` wins 8 and `{H, L}` wins 4.

So direct retail programmability without bank coupling does leave the commercial bank out, but the surviving core depends on the rule: ledger-central-bank control `{L, C}` (MAJ, mostly), a household-ledger-central-bank triad `{H, L, C}` (XOR), or tied complexes (AND).

### H2 — Threshold in d for commercial-bank expulsion at low coupling: REFUTED
At `c = 0`, `B` inclusion is 0.0% at every `d` in all 3 rules (`[0.0, 0.0, 0.0, 0.0, 0.0]` for AND, XOR and MAJ). There is no threshold in `d`: a commercial bank that does not read the household or the ledger is never in a maximal complex, even in the fully two-tier system (`d = 0`). Across all 15 `c = 0` main cells, all 108 positive states have every maximal complex outside `B`.

Household inclusion at `c = 0` does rise with direct programmability: XOR 0% -> 12.5% -> 12.5% -> 50% -> 50%, MAJ 0% -> 0% -> 0% -> 12.5% -> 25%, AND 0% -> 0% -> 0% -> 0% -> 12.5% as `d` goes 0, 0.25, 0.5, 0.75, 1.0.

### H3 — Two-tier bank coupling sustains 4-node integration: REFUTED
Unique 4-node `{H, B, L, C}` win rates:
- AND: `d = 0, c = 1`: 0.0%; `d = 1, c = 1`: 0.0% (`c = 0` also 0.0% at both).
- XOR: `d = 0, c = 1`: 0.0%; `d = 1, c = 1`: 50.0% (`c = 0`: 0.0% at both).
- MAJ: `d = 0, c = 1`: 0.0%; `d = 1, c = 1`: 0.0% (`c = 0` also 0.0% at both).

Full bank coupling does bring `B` into maximal complexes (mean `B` inclusion over `d`: XOR 55%, MAJ 30%, AND 5% at `c = 1`, versus 0% at `c = 0` for all rules), but mostly inside bank triads and dyads: at `d = 0, c = 1`, XOR winners are `{B, L, C}` on 8/16 states, and MAJ winners are `{H, B}` on 6/16. The 4-node system wins uniquely only under XOR, and only when direct programmability and bank coupling are both present: 8/16 states at `(d = 1, c = 1)`, 8/16 at `(1, 0.75)`, 7/16 at `(0.75, 0.75)`. Across the 75 main cells there are 34 unique 4-node wins: XOR 33, AND 1 (at `(0.5, 0.75)`), MAJ 0.

### H4 — Rule ordering of mean max(0, Phi_4): SUPPORTED
Across the 25 main cells per rule, mean `max(0, Phi_4)` is XOR 0.056718 > AND 0.034694 > MAJ 0.000000 bits. MAJ never gives the 4-node system positive `Phi` in the main grid.

### H5 — Noise monotonicity: SUPPORTED
All 15 sequences (3 rules x 5 corners) of mean `max(0, Phi_4)` are non-increasing across `eps` in {0.01, 0.05, 0.15, 0.30, 0.50}, and all reach 0 at `eps = 0.50`. Example: XOR at `(d = 1, c = 1)` falls 0.482895 -> 0.416703 -> 0.268197 -> 0.100475 -> 0.

### H6 — PyPhi 4.0 upstream audit: SUPPORTED
10 distinct issues are logged in `results/pyphi_audit.json` (see below).

## Overall picture

Across the 75 main cells, 626 of 1,200 reachable states have a positive maximal complex. Unique winners: `{L, C}` is the most common non-empty winner (AND 36, XOR 64, MAJ 236 state-cells), followed by bank triads `{B, L, C}` (XOR 56) and `{H, L, C}` (XOR 50). Direct programmability reliably removes an uncoupled commercial bank, but it does not by itself decide whether the core is ledger-central-bank control or includes the household; that depends on the update rule. Bank coupling brings the bank back, but usually into smaller complexes, and the full 4-node monetary system integrates only under XOR with both channels active.

## PyPhi 4.0 upstream audit (standing rule)

| ID | Severity | Location | Issue |
|---|---|---|---|
| PYPHI-CBDC-01 | high | `pyphi/new_big_phi/__init__.py:297-413` | Negative `sia.phi` on 4,977/25,128 calls (19.81%, worst -4.158639 bits); under relabeling 29/30 negative states changed (max diff 0.818484 bits), e.g. AND state (1,1,0,0) 0.0 vs -0.078947. Untied positive states were invariant. |
| PYPHI-CBDC-02 | medium | `pyphi/network.py:94-106` | `Network(tpm, cm=None)` silently assumes all-ones connectivity; at `(d=1, c=0)` mean slowdown 20.08x and 20 states gain spurious negative `sia.phi`. |
| PYPHI-CBDC-03 | medium | `pyphi/new_big_phi/__init__.py:578-582` | `maximal_complex()` returns `NullPhiStructure` without `.node_indices` on 17/240 calls, and returns one arbitrary winner on 4/106 tied positive states. |
| PYPHI-CBDC-04 | medium | `pyphi/tpm.py:446-488`; `pyphi/new_big_phi/__init__.py:297-413` | `infer_edge()` exact `!=` counts a `c = 1e-6` ghost bank-coupling edge as real (mean slowdown 37.01x); the ghost edge moves `Phi_4` by up to 0.513707 bits into negative values; `PRECISION = 6` vs 13 changes 1 partition, max error 0.513707 bits. |
| PYPHI-CBDC-05 | low | `pyphi/new_big_phi/__init__.py:32-62, 369-370` | Silent cause/effect `system_state` ties on 3,075/25,128 calls (12.24%); 31 tied maximal-complex states in the grid. |
| PYPHI-CBDC-06 | low | `pyphi/exceptions.py:16-18` | `StateUnreachableError` doubles its message after pickling. |
| PYPHI-CBDC-07 | low | `pyphi/new_big_phi/__init__.py:350, 352` | Dead `partitions == 'GENERAL'` branch nested inside `if partitions is None:`. |
| PYPHI-CBDC-08 | medium | `pyphi/tpm.py:329-345`; `pyphi/convert.py:218-300` | `ExplicitTPM.conditionally_independent()` crashes on a valid 2D state-by-node TPM (`ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`). |
| PYPHI-CBDC-09 | high | `pyphi/convert.py:218-300`; `pyphi/tpm.py:473-488` | `sbn2sbs -> sbs2sbn` round-trip returns shape (2,2,2,2,4) with up to 1.11e-16 drift; `infer_cm()` then changed 73/75 networks and added 227 spurious edges. |
| PYPHI-CBDC-10 | medium | `pyphi/subsystem.py:1038-1052` | `intrinsic_information()` collects tied purview states with exact float `==` (beside `# TODO(ties): use resolve_ties here`); 39,635 of 540,000 specifications drop a state whose intrinsic information differs from the maximum only by ~1e-16 ULP drift (e.g. 0.12774110082765985 vs 0.12774110082765902, returned ties 2 instead of 3). |

No PyPhi warnings were recorded in the parent process. No file under `site-packages/pyphi/` was modified.

## Reproduce

```
PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.central_bank_cbdc_programmable_money_n4.study --jobs 2
PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.central_bank_cbdc_programmable_money_n4.study --quick --jobs 2
```

`--quick` runs 39 cells (C1, the 21 main cells used by H1-H3, and the 15 `eps = 0.50` noise cells for C3) and lighter audit probes; H4 and H5 are reported as `N` (not scored) in quick mode because they need the full main grid and noise sweep.
