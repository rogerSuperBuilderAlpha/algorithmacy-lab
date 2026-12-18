# Algorithmic Credit Underwriting & Feedback Loop Traps (n = 4) — Findings

Study: `org_frontier/studies/algorithmic_credit_scoring_feedback_n4/`. Pre-registration: `hypotheses.md` (pushed first, before any run).
All numbers below come from `results/grid_results.csv`, `results/summary.json` and `results/pyphi_audit.json`, produced by `study.py`.

## Setup

Four binary nodes: Applicant `A`, Credit Scoring Model `S`, Lender `L`, Credit Bureau / Repayment History `R`.

- `beta` (bureau feedback opacity / lock-in): as `beta` rises, `S` is rewritten by `R` and `R` is rewritten by `S`, closing the self-fulfilling `S <-> R` loop.
- `tau` (adverse-action transparency & contestation): as `tau` rises, `L` reads `A` directly and `A` reads `L` and `R`. At `tau = 0`, `A` only keeps its own state.
- Rules: `AND`, `XOR`, `MAJ`. Symmetric noise `eps`.

Scale: 153 cells = 75 main (`eps = 0.05`, 5 `beta` x 5 `tau` x 3 rules) + 60 noise (`eps` in {0.01, 0.15, 0.30, 0.50} at 5 corners x 3 rules) + 15 deterministic anchors (`eps = 0.0`) + 3 `A`-decoupled control cells. 25,953 exact IIT-4.0 `sia` calls. Full run wall time 66.7 s with `--jobs 2`. PyPhi 4.0 pinned at `b78d0e342`, `PRECISION = 13`; `graphillion` is a stub on this box (not used by `sia`).

For each reachable state, every subsystem of size >= 2 is scored with `max(0, sia.phi)`, and the maximal complex is the subsystem with the highest score (ties within 1e-9 tracked). Rates are over reachable states.

## Controls

| Control | Result |
|---|---|
| C1 `A`-decoupled (`beta = 0, tau = 0.5, eps = 0.05`) | PASS: 0% `A` inclusion and `Phi_4 = 0` in all 3 rules |
| C2 relabeling `(A,S,L,R) -> (R,L,S,A)` on untied positive states | PASS: 5 untied positive states, max diff 1.39e-16 |
| C3 high-noise collapse at `eps = 0.50` | PASS: 0 positive states across 12 cells |
| C4 opaque loop at `(beta = 1, tau = 0)` | PASS: `A` has no edge to or from `S`, `L`, `R` other than its self-loop, and 0% `A` inclusion, in all 3 rules |

Implementation note: the first full run scored C4 as FAIL because the edge count included `A`'s self-loop twice. The counter was corrected to exclude the self-loop, as C4 was pre-registered; no model or hypothesis changed.

## Hypothesis verdicts: H1 S, H2 R, H3 R, H4 R, H5 R, H6 S

### H1 — Opaque bureau-scoring loops exclude the Applicant: SUPPORTED
At `tau = 0, beta >= 0.5, eps = 0.05` (9 cells), `A` inclusion is 0.0% in every cell. Of the 132 positive states, 132 (100.0%) have all their maximal complexes inside `{S, L, R}`. The unique winner is `{S, R}` or `{L, S, R}` in 91.67% of reachable states on average; at `beta >= 0.75` the winner is `{S, R}` on 16/16 states in all 3 rules.

### H2 — Sharp threshold in beta for Applicant expulsion: REFUTED
At `tau = 0`, `A` inclusion is already 0.0% at `beta = 0.0` in all 3 rules (AND, XOR, MAJ each `[0.0, 0.0, 0.0, 0.0, 0.0]` across `beta`). There is no threshold because the Applicant is never in a maximal complex when it has no dispute channel: at `tau = 0`, `A` is an unobserved input that drives `S` but receives nothing back. What does change with `beta` is which institutional subset wins: at `beta = 0` the positive states are `{S, L, R}` (AND 1, MAJ 8) or none (XOR 0/16); from `beta = 0.5` they are almost all `{S, R}`.

### H3 — Transparency rescues A and restores the 4-node system: REFUTED
At `beta = 1.0`, moving `tau` from 0 to 1 raises `A` inclusion only in AND (0.0% -> 6.25%, one tied state), and not in XOR or MAJ (0.0% -> 0.0%). The unique 4-node win rate at `(1, 1)` is 0.0% in all 3 rules. `{S, R}` stays the winner on 15/16 (AND) and 16/16 (XOR, MAJ) states.

Transparency does bring `A` in when lock-in is not total, but through dispute dyads and triads, not the 4-node system:
- XOR at `beta = 0`: `A` inclusion rises 0% -> 25% -> 37.5% -> 100% -> 100% as `tau` goes 0, 0.25, 0.5, 0.75, 1.0, and the winner is `{A, L}` on 16/16 states at `tau >= 0.75`.
- MAJ at `beta = 0`: `A` inclusion reaches 75% at `tau = 1` (`{A, L}` 8, `{A, L, R}` 4 of 16 states).
- AND: `A` inclusion never exceeds 12.5%.
- Across the main grid, the unique 4-node complex wins only 4 states in 3 cells: AND `(0.25, 0.5)` 1, AND `(0.5, 0.5)` 1, MAJ `(0.0, 0.25)` 2.

So contestation re-integrates the Applicant mostly as an `{A, L}` dispute pair that bypasses the scoring model and bureau loop, and only while `beta < 1`.

### H4 — XOR resists feedback lock-in better than AND/MAJ: REFUTED
Across `beta >= 0.5, tau <= 0.25, eps = 0.05`, mean `A` inclusion is 0.0% for AND, XOR and MAJ. No rule keeps the Applicant in under lock-in without transparency.

Outside the pre-registered lock-in region, the rules differ in how much transparency helps (mean `A` inclusion over `tau > 0`, by `beta`): XOR 65.62%, 62.50%, 37.50%, 21.88%, 0.00%; MAJ 53.12%, 46.88%, 15.62%, 6.25%, 0.00%; AND 9.38%, 9.38%, 6.25%, 1.56%, 1.56%. XOR gains the most from contestation at low lock-in and loses all of it at `beta = 1`.

### H5 — Noise robustness: REFUTED
At `(beta = 1, tau = 0)`, `A` inclusion is 0.0% at every `eps` in {0.01, 0.05, 0.15, 0.30} for all 3 rules, so the exclusion half holds. The rescue half fails: at `(beta = 1, tau = 1)`, `A` inclusion exceeds the `tau = 0` value only for AND at `eps` 0.01, 0.05 and 0.15 (6.25%); at `eps = 0.30` AND also drops to 0.0%. XOR and MAJ stay at 0.0% at every noise level. 3 of 12 rule-noise pairs pass.

### H6 — PyPhi 4.0 upstream audit: SUPPORTED
9 distinct issues logged (below).

## PyPhi 4.0 upstream audit

No file under `site-packages/pyphi/` was modified (all 77 `.py` files dated 2026-12-13 11:53 ET). Details and reproducers are in `results/pyphi_audit.json`.

| ID | Location | Finding |
|---|---|---|
| PYPHI-CRED-01 (high) | `pyphi/new_big_phi/__init__.py:297-413` | Negative `sia.phi` on 2,558 / 25,425 calls (10.06%), worst -1.815674 bits. Under relabeling, 35 / 39 negative states change (max diff 0.528896 bits, no sign flips); untied positive states match to 1.39e-16. |
| PYPHI-CRED-02 (medium) | `pyphi/network.py:94-106` | `Network(tpm, cm=None)` defaults to all-ones CM. At `(1, 0)`, where `A` is decoupled, mean slowdown 23.13x (AND 36.26x, XOR 16.91x, MAJ 16.21x; timings vary with box load); `sia.phi` unchanged on all states here. |
| PYPHI-CRED-03 (medium) | `pyphi/new_big_phi/__init__.py:578-582` | `maximal_complex()` returns `NullPhiStructure` without `.node_indices` on 10 / 240 calls (4.17%), and returns one winner on 1 / 173 positive states with tied maximal complexes. |
| PYPHI-CRED-04 (medium) | `pyphi/tpm.py:446-488`, `pyphi/new_big_phi/__init__.py:297-413` | Exact `!=` in `infer_edge()` counts a `tau = 1e-6` ghost dispute edge (at `beta = 0.5`) as real: CM edges 9 -> 12 (AND), 7 -> 10 (XOR, MAJ); mean slowdown 55.37x (AND 36.25x, XOR 64.59x, MAJ 65.26x; timings vary with box load). `PRECISION = 6` vs 13 changes the partition on 14 states, max error 0.191102 bits, 0 false positives. |
| PYPHI-CRED-05 (low) | `pyphi/new_big_phi/__init__.py:32-62, 369-370` | Silent cause/effect `system_state` ties on 877 / 25,425 calls (3.45%); 24 complex-tie states in the grid. |
| PYPHI-CRED-06 (low) | `pyphi/exceptions.py:13-19` | `StateUnreachableError` message is double-wrapped after pickle: "The state The state (1, 0, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM." |
| PYPHI-CRED-07 (low) | `pyphi/new_big_phi/__init__.py:350, 352` | Dead code: `if partitions == 'GENERAL':` (line 352) is nested inside `if partitions is None:` (line 350), so it is unreachable. |
| PYPHI-CRED-08 (medium) | `pyphi/tpm.py:329-345`, `pyphi/convert.py:218-300` | `ExplicitTPM(tpm_16x4).conditionally_independent()` crashes with `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D state-by-node TPM. |
| PYPHI-CRED-09 (high) | `pyphi/convert.py:218-300`, `pyphi/tpm.py:473-488` | `convert.sbn2sbs -> convert.sbs2sbn` round-trip of a clean 16x4 TPM adds drift up to 1.11e-16 and returns shape (2,2,2,2,4). After converting back to 2D, `ExplicitTPM.infer_cm()` changes the CM on 74 / 75 main-grid networks, adding 432 spurious edges. |

No warnings were recorded in the parent process.

## Reproduction

```
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_credit_scoring_feedback_n4.study --jobs 2
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python ci/reproduce.py algorithmic-credit-scoring-feedback-n4-quick
```

The `--quick` CI mode runs 60 cells (every cell used by C1-C4 and H1-H5 scoring) and writes to a temporary directory, so it does not overwrite `results/`.
