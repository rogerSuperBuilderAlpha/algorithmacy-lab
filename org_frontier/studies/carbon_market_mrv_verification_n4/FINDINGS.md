# Algorithmic Carbon-Offset MRV & Greenwashing Coordination (n = 4) — Findings

Study: `org_frontier/studies/carbon_market_mrv_verification_n4/`. Pre-registration: `hypotheses.md` (commit `3b60972da`, pushed first, before any run).
All numbers below come from `results/grid_results.csv`, `results/summary.json` and `results/pyphi_audit.json`, produced by `study.py`.

## Setup

Four binary nodes: Project Developer `D` (physical project reality), Satellite/AI MRV Oracle `M`, Carbon Registry `R`, Corporate Buyer `B`.

- `a` (automated oracle-trust / rubber-stamping): as `a` rises, `M` reports the registry's booked credits instead of the project, and `R` books the oracle report without checking `D`.
- `g` (independent buyer-developer ground-truth audit): as `g` rises, `D` responds to `B` and `B` reads `D`.
- Rules: `AND`, `XOR`, `MAJ`. Symmetric noise `eps`.

Scale: 153 cells = 75 main (`eps = 0.05`, 5 `a` x 5 `g` x 3 rules) + 60 noise (`eps` in {0.01, 0.15, 0.30, 0.50} at 5 corners x 3 rules) + 15 deterministic anchors (`eps = 0.0`) + 3 `D`-decoupled control cells. 25,830 exact IIT-4.0 `sia` calls. Full run wall time 74.63 s with `--jobs 2` (box under heavy concurrent load). PyPhi 4.0 pinned at `b78d0e342`, `PRECISION = 13`; `graphillion` is a stub on this box (not used by `sia`). SHA-256 over `site-packages/pyphi/*.py` was identical before and after the runs.

For each reachable state, every subsystem of size >= 2 is scored with `max(0, sia.phi)`, and the maximal complex is the subsystem with the highest score (ties within 1e-9 tracked). Rates are over reachable states.

## Controls

| Control | Result |
|---|---|
| C1 `D`-decoupled (`a = 0, g = 0.5, eps = 0.05`) | PASS: 0% `D` inclusion and `Phi_4 = 0` in all 3 rules |
| C2 relabeling `(D,M,R,B) -> (B,R,M,D)` on untied positive states | PASS: 3 untied positive states, max diff 2.22e-16 |
| C3 high-noise collapse at `eps = 0.50` | PASS: 0 positive states across 12 cells |

## Hypothesis verdicts: H1 R, H2 R, H3 R, H4 R, H5 S, H6 S

### H1 — Paper-credit loop excludes D and B: REFUTED (exclusion holds, the {M, R} winner does not hold for every rule)
At `(a = 1, g = 0, eps = 0.05)`, `D` inclusion and `B` inclusion are 0.0% under all three rules. But the unique winner is `{M, R}` on 16/16 states only under `MAJ`; under `AND` it is `{M, R}` on 4/16 states (the other 12 have no positive integration), and under `XOR` on 0/16 (no state is positive). H1 required `{M, R}` on 100% of states for each rule. Under `XOR` at `a = 1`, `R' = M XOR M XOR R = R`, so the registry stops reading the oracle (inferred `cm`: `M` has no outgoing edge) and the paper loop does not close.

### H2 — Sharp rubber-stamping threshold: REFUTED
At `g = 0`, `D` inclusion is 0.0% at every `a`, including `a = 0`, under all three rules: AND [0.0, 0.0, 0.0, 0.0, 0.0], XOR [0.0, 0.0, 0.0, 0.0, 0.0], MAJ [0.0, 0.0, 0.0, 0.0, 0.0]. Without an audit, `D` keeps only its own state and receives nothing back, so it is an input that never joins a maximal complex, whatever the rubber-stamping level. Across all 25 main cells with `g = 0`, `D` and `B` inclusion are 0.0%. What `a` changes is the `{M, R}` paper pair: at `g = 0`, `{M, R}` unique wins by `a` = 0, 0.25, 0.5, 0.75, 1 are AND 0, 2, 4, 4, 4; XOR 0, 4, 6, 4, 0; MAJ 0, 4, 16, 16, 16 (out of 16 states).

### H3 — Ground-truth audit restores 4-node integration: REFUTED
At `a = 1`, raising `g` from 0 to 1 lifts `D` inclusion only under `AND` (0.0% to 12.5%: 1 unique `{D, B}` state and 1 tie), not under `XOR` or `MAJ` (0.0% to 0.0%). The unique 4-node win rate at `(a = 1, g = 1)` is 0.0% under every rule. At full rubber-stamping, `MAJ` stays at `{M, R}` on 16/16 states for every `g`. Where the audit does bring `D` and `B` in, it mostly builds a separate real-world pair: over the 75 main cells the unique winners are `{M, R}` 373, `{D, B}` 83, `{D, R, B}` 23, `{D, M, R, B}` 12, ties 1, and no positive integration 708 (of 1,200 states). The full 4-node complex wins uniquely only under `MAJ`, on 2 states in each of 6 cells: `(a, g)` = (0, 0.25), (0.25, 0.25), (0.25, 0.5), (0.25, 0.75), (0.25, 1), (0.5, 0.5). So 4-node integration needs low-to-moderate rubber-stamping plus an audit, and even then it is rare.

### H4 — XOR integrates the four nodes more than AND/MAJ: REFUTED
Mean `max(0, Phi_4)` over the main grid: AND 0.015981, MAJ 0.00732, XOR 0.0 bits. `XOR` has `Phi_4 = 0` in every main cell, and `D` and `B` inclusion are 0.0% in all 25 `XOR` main cells; its only positive complexes are `{M, R}` (70 states). `AND` brings `D` and `B` in only as `{D, B}` (34 states; `D` inclusion up to 12.5%).

### H5 — Noise monotonicity: SUPPORTED
15/15 rule-corner sweeps are non-increasing in mean `max(0, Phi_4)` along `eps` = 0.01, 0.05, 0.15, 0.30, 0.50 and reach 0 at `eps = 0.50`. Most sweeps are identically 0; the non-trivial ones are AND (0, 1): 0.059167, 0.04714, 0.024976, 0.007284, 0; AND (0.5, 0.5): 0.024627, 0.019851, 0.01085, 0.003337, 0; MAJ (0.5, 0.5): 0.036812, 0.033109, 0.023765, 0.010568, 0.

### H6 — PyPhi 4.0 upstream audit: SUPPORTED
9 distinct reproducible issues are logged in `results/pyphi_audit.json` (details below).

## Deterministic anchors (eps = 0.0)
Some deterministic states are unreachable, so rates are over fewer states. At corners, `{M, R}` wins on 8/8 reachable `MAJ` states and 4/10 `AND` states at `(1, 0)`; `MAJ` at (0.5, 0.5) gives `{D, M, R, B}` on 2 states and `{M, R}` on 13; `XOR` gives `{M, R}` on 8/16 at (0.5, 0.5) and nothing elsewhere.

## PyPhi 4.0 upstream issues (`results/pyphi_audit.json`)

| ID | Location | Finding |
|---|---|---|
| PYPHI-MRV-01 | `pyphi/new_big_phi/__init__.py:297-413` | Negative `sia.phi` on 1,524/25,830 calls (5.90%; audit denominator 25,302 excluding control cells gives 6.02%), worst -2.060935 bits; relabeling changed 11/24 negative states, max diff 0.900107 bits, while untied positive states were invariant to 2.22e-16 |
| PYPHI-MRV-02 | `pyphi/network.py:94-106` | `Network(tpm, cm=None)` assumes an all-ones CM; at `(a=1, g=0)` mean slowdown 14.98x, no value changes |
| PYPHI-MRV-03 | `pyphi/new_big_phi/__init__.py:578-582` | `maximal_complex()` returned `NullPhiStructure` without `.node_indices` on 9/240 calls; 1 tied positive state collapsed to one winner |
| PYPHI-MRV-04 | `pyphi/tpm.py:446-488`; `pyphi/new_big_phi/__init__.py:297-413` | A `g = 1e-6` ghost audit edge is counted as real by `infer_edge()` (exact `!=`): slowdown 53.65x AND, 59.85x MAJ, 0.93x XOR (mean 38.14x); `PRECISION = 6` vs 13 changed the partition on 3 states, max error 0.229800 bits |
| PYPHI-MRV-05 | `pyphi/new_big_phi/__init__.py:32-62, 369-370` | Silent `system_state` ties on 562 calls |
| PYPHI-MRV-06 | `pyphi/exceptions.py:14-19` | `StateUnreachableError` message doubled after pickling |
| PYPHI-MRV-07 | `pyphi/new_big_phi/__init__.py:350-352` | Dead `partitions == "GENERAL"` branch inside `if partitions is None:` |
| PYPHI-MRV-08 | `pyphi/tpm.py:329-345`; `pyphi/convert.py:218-300` | `ExplicitTPM.conditionally_independent()` crashes on a valid 2D TPM (`ValueError` shapes (16,4) vs (2,2,2,2,4)) |
| PYPHI-MRV-09 | `pyphi/convert.py:218-300`; `pyphi/tpm.py:473-488` | `sbn2sbs -> sbs2sbn` round-trip adds up to 1.11e-16 drift and returns shape (2,2,2,2,4); `infer_cm()` then changed all 75 main networks and added 356 spurious edges |

No warnings were captured in the parent process.

## What it means

Without an independent audit, the project developer and the buyer are outside the integrated MRV system at every level of rubber-stamping, because neither gets anything back from the oracle or the registry. Rubber-stamping mostly decides whether the oracle-registry pair becomes the integrated unit. A ground-truth audit brings the developer and buyer in, but usually as their own `{D, B}` pair beside the paper pair, not as one four-part system; the four-part system appears only under `MAJ`, at low or moderate rubber-stamping, on 2 states per cell.

## Limits
Four binary nodes, a linear mix between the project-reading and rubber-stamping rules, one main noise level (`eps = 0.05`) plus a noise sweep and deterministic anchors, and three symmetric update rules.
