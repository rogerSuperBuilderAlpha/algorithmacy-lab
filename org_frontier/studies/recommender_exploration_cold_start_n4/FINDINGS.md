# Findings: Recommender Cold-Start, Exploration-Exploitation & Creator Visibility (n = 4)

**Study**: `org_frontier/studies/recommender_exploration_cold_start_n4`  
**Branch**: `study/dec18-recommender-cold-start-n4`  
**Date**: 2026-12-18  
**Pre-registration**: `hypotheses.md`, commit `d7ca35140` (pushed before any experiment ran).  
**Instrument**: Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`; unused `graphillion` helper replaced by a stub, disclosed).  
**Scale**: 75 main-grid cells (`5 e_exp x 5 d x 3 rules`, `eps = 0.05`) + 90 noise-sweep cells (`5 eps x 6 anchors x 3 rules`; 15 overlap the main grid) = **147 unique systems**, **9,888** exact `sia` evaluations in study cells, plus 9 relabeled control networks (288 `sia`) and 7 audit probes. Full wall-clock runtime **104.92 s** (`--jobs 2`).

Reproduce: `PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.recommender_exploration_cold_start_n4.run_study --jobs 2` (full) or `... --quick --jobs 2`.

---

## Executive Summary

**Verdict tally**: `H1 R, H2 S, H3 R, H4 S, H5 S, H6 S`  
**Controls**: `C1 PASS, C2 PASS, C3 PASS`

- **Cold start expels the niche creator, but the lock is usually the user–recommender dyad, not the popularity triad (H1 refuted).** At `(e_exp = 0, d = 0)`, `C` inclusion is `0.0%` in all 3 rules. But `{U, R, P}` + `{R, P}` capture only `25.0%` of positive states in `AND` (`{U, R}` wins `6/8`, `{U, R, P}` `2/8`) and `25.0%` in `MAJ` (`{U, R}` `12/16`, `{U, R, P}` `4/16`); only `XOR` locks into `{U, R, P}` (`100%`, `8/8`).
- **Moderate exploration produces an interior peak in 4-node integration (H2 supported).** At `d = 0`, `mean_pos_phi_4` peaks at `e_exp = 0.5` in every rule: `AND` `0.000000 → 0.005261 → 0.011561 → 0.005261 → 0.000000`; `XOR` `0 → 0.014458 → 0.038458 → 0.020032 → 0`; `MAJ` `0 → 0.003437 → 0.007015 → 0.003233 → 0`. The peak is small: the 4-node system is never the *maximal* complex along `d = 0` (unique 4-node win rate `0%`), and the ecosystem splits into `{U, R}` / `{C, R}` dyads and `{U, C, R}` triads.
- **Subscription rescues the creator only in some rules, and never through the 4-node whole (H3 refuted).** At `(0, 1)`, `C` inclusion is `43.75%` (`AND`, below the `50%` bar), `50.0%` (`XOR`), `75.0%` (`MAJ`). `{U, C}` wins `43.75%` of states in `AND` and `75.0%` in `MAJ`, but in `XOR` full subscription hands the complex to `{U, C, R}` (`8/8` positive states; `{U, C}` `0%`). The 4-node `{U, C, R, P}` never wins at `(0, 1)`.
- **XOR leads (H4 supported).** Over the 24 main-grid cells per rule with `e_exp > 0` or `d > 0`: grand-mean `mean_pos_phi_4` `XOR 0.042260` > `AND 0.011822` > `MAJ 0.005926`; mean unique 4-node win rate `XOR 0.010417` vs `0.0` for both others. The 4-node whole is the unique maximal complex only in `XOR`, at `(0.25, 0.5)` (`6.25%` of states) and `(0.25, 0.75)` (`18.75%`). Mean `C` inclusion: `XOR 76.30%`, `AND 38.80%`, `MAJ 23.96%`.
- **Noise robustness (H5 supported).** At `eps ∈ {0.01, 0.05, 0.15, 0.30}`, cold-start `C` inclusion stays `0%`; the rule-mean `mean_pos_phi_4` at `(0.5, 0)` stays above both `(0, 0)` and `(1, 0)` (`0.022271`, `0.019011`, `0.012040`, `0.004674` bits, endpoints `0`); and `{U, C}` beats the 4-node whole at `(0, 1)` in `AND` and `MAJ` at every level.

---

## 1. Controls

| Control | Specification | Result |
|---|---|---|
| C1 C-decoupled cold start | `e_exp = 0, d = 0`, 3 rules x 5 noise levels (15 cells) | **PASS**: `C` has no in/out edges, `C` inclusion `0%`, unique 4-node wins `0%`, `max(0, Phi_4) = 0` |
| C2 relabeling invariance | cyclic `(U,C,R,P) -> (C,R,P,U)`, 9 networks, 144 state pairs | **PASS**: 15 untied positive pairs, max diff `1.94e-16`; 0 tied positive breaks; 40/97 negative pairs break (max `0.430808`), logged as `PYPHI-REC9-02` |
| C3 high-noise collapse | `eps = 0.50`, 18 cells | **PASS**: all outputs `0.5`, `cm` has 0 edges, no positive states |

No state in the main grid had tied maximal complexes (0 tied states).

---

## 2. Hypotheses

### H1 — Pure exploitation expels the niche creator: **REFUTED**
`C` inclusion `= 0.0%` in `AND`, `XOR`, `MAJ`. `{U,R,P}`+`{R,P}` share of positive states: `AND 25.0%`, `XOR 100.0%`, `MAJ 25.0%` (threshold `50%`). The expulsion half holds; the lock half fails because monotone rules settle on the `{U, R}` dyad.

### H2 — Interior peak under moderate exploration: **SUPPORTED**
`d = 0`, argmax at `e_exp = 0.5` in all 3 rules, strictly above both endpoints (`0.0` at `e_exp = 0` and `e_exp = 1`). `P` inclusion at `d = 0`: `XOR` `50% → 50% → 0% → 0% → 0%`; `AND` `12.5% → 0...`; `MAJ` `25% → 0...`. `C` inclusion at `e_exp = 1, d = 0`: `AND 50%`, `XOR 100%`, `MAJ 50%`.

### H3 — Subscription rescues C via {U, C} disintermediation: **REFUTED**
At `(0, 1)`: `C` inclusion `AND 43.75%` (fails `≥ 50%`), `XOR 50.0%`, `MAJ 75.0%`. `{U, C}` vs 4-node state share: `AND 43.75%` vs `0%`, `MAJ 75.0%` vs `0%`, `XOR 0%` vs `0%` (`{U, C, R}` wins `8/8` positive states). `C` inclusion along `d` at `e_exp = 0`: `MAJ` stays `0%` until `d = 1`; `XOR` rises to `100%` at `d = 0.75` then falls to `50%` at `d = 1`.

### H4 — XOR dominance: **SUPPORTED** (numbers above).

### H5 — Noise robustness: **SUPPORTED**
| eps | C incl. at (0,0) | mean Phi_4 (0,0) / (0.5,0) / (1,0) | {U,C} vs 4-node at (0,1): AND, XOR, MAJ |
|---|---|---|---|
| 0.01 | 0% all rules | 0 / 0.022271 / 0 | 0.4375/0, 0/0, 0.75/0 |
| 0.05 | 0% | 0 / 0.019011 / 0 | 0.4375/0, 0/0, 0.75/0 |
| 0.15 | 0% | 0 / 0.012040 / 0 | 0.4375/0, 0/0, 0.625/0 |
| 0.30 | 0% | 0 / 0.004674 / 0 | 0.4375/0, 0.4375/0.5, 0.5/0 |

At `eps = 0.30`, `XOR` at `(0, 1)` gives the 4-node whole a `50%` state share vs `{U, C}` `43.75%`, but `AND` and `MAJ` keep the majority condition.

### H6 — PyPhi 4.0 upstream audit: **SUPPORTED** (6/7 logged issues reproduced).

---

## 3. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

No file under `site-packages/pyphi/` was modified (SHA-256 over all `pyphi/*.py` identical before and after: `38a96e79…d048`).

| ID | Location | Finding | Reproduced |
|---|---|---|---|
| `PYPHI-REC9-01` | `pyphi/network.py:94-106` (`Network._build_cm`) | `cm=None` defaults to all-ones, bypassing `is_strong()`: `23.72x` slower on `XOR` cold start (8 spurious negative states, worst `-0.174554`) and `38.19x` on `AND` full exploration (4 spurious negatives, worst `-0.284517`); `max(0, Phi)` unchanged | yes |
| `PYPHI-REC9-02` | `pyphi/new_big_phi/__init__.py:389` (`shortcircuit_func=utils.is_falsy`), `sia` at `:297` | Negative `sia.phi` on `2,133 / 9,888` calls (`21.57%`), worst `-1.632313`; `40/97` negative relabeled pairs differ (max `0.430808`) while untied positive pairs agree to `1.94e-16` | yes |
| `PYPHI-REC9-03` | `pyphi/new_big_phi/__init__.py:578-582` (`maximal_complex`) | `5/80` calls return `NullPhiStructure` without `.node_indices` (e.g. `AND`, `(0, 1)`, state `0000`); no tied maximal complexes occurred in this study, so tie-dropping was not exercised | yes (NullPhiStructure) |
| `PYPHI-REC9-04` | `pyphi/new_big_phi/__init__.py:32-61` (`system_intrinsic_information`, "State ties are arbitrarily broken") | No tied positive `system_state` relabeling breaks in the 9 C2 networks | no |
| `PYPHI-REC9-05` | `pyphi/tpm.py:473` (`infer_edge`, exact `!=`), `:478-488` (`infer_cm`) | A `1e-6` exploration weight adds 3 edges (5 → 8) and slows 4-node `sia` by `39.51x` (`AND`), `55.67x` (`XOR`), `81.26x` (`MAJ`) to return `max(0, Phi_4) ≤ 2.93e-07` | yes |
| `PYPHI-REC9-06` | `pyphi/utils.py:107-110` (`eq`, `10 ** -PRECISION`); `pyphi/conf.py` `PRECISION` | At `e_exp = 1e-6`, `PRECISION = 6` vs `13`: `MAJ` max diff `0.213971` bits with `12` positive/non-positive flips (`2 → 14` positive states); `AND` `8` flips, `XOR` `4` flips | yes |
| `PYPHI-REC9-07` | `pyphi/convert.py:218` (`state_by_state2state_by_node`, alias `sbs2sbn` at `:407`) | `sbn2sbs(tpm)` → `sbs2sbn` returns shape `(2,2,2,2,4)` for a `(16,4)` input (multidimensional form; not shape-symmetric). Raw `infer_cm()` agreed with `atol = 1e-12` inference on all `147` cells (0 disagreements) | yes (shape) |

---

## 4. Interpretation

Exploration helps the niche creator become part of the ecosystem, but mostly by joining recommender-centred dyads and triads (`{C, R}`, `{U, C, R}`), not by making the whole `{U, C, R, P}` irreducible. Direct subscription is a rule-dependent rescue: it builds a `{U, C}` dyad under `AND` and `MAJ`, but under `XOR` it pulls the recommender in as well (`{U, C, R}`). The popularity prior drops out of the maximal complex as soon as exploration is positive in `AND` and `MAJ`.

## 5. Files
- `hypotheses.md` — pre-registration
- `model.py`, `run_study.py` — TPM builder, evaluator, controls, audit
- `results/grid_results.csv`, `results/noise_sweep.csv`, `results/summary.json`, `results/pyphi_audit.json`
