# Findings: Algorithmic Gig-Delivery Dispatch & Multi-Sided Labor Coordination (n = 4)

**Study**: `org_frontier/studies/gig_dispatch_rider_restaurant_n4`  
**Branch**: `study/dec18-gig-dispatch-n4`  
**Date**: 2026-12-18  
**Instrument**: Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`; the unused `graphillion` helper is replaced by a stub, disclosed).  
**Scale**: 75 main-grid cells (`5 b x 5 h x 3 rules`, `eps = 0.05`) + 45 noise sweep cells (`eps in {0.01, 0.05, 0.15, 0.30, 0.50}` at 3 `(b, h)` points x 3 rules; 9 overlap the main grid) + 9 relabeled networks (C2) + 9 PyPhi 4.0 upstream audit probes. **11,856** main-grid + **4,608** sweep + **288** C2 = **16,752** exact `sia` evaluations. Full wall-clock runtime **327.28 s** (`--jobs 2`; the shared box was under heavy load, load average about 17–27, during the run).

---

## Executive Summary

**Verdict tally**: `H1 R, H2 S, H3 R, H4 S, H5 R, H6 S`  
**Controls**: `C1 PASS, C2 PASS, C3 PASS`

- **Opaque batched dispatch does sever the kitchen, but it does not lock platform dyads in most rules (H1 refuted).** At `b = 1.0, h = 0.0`, kitchen `M` inclusion is **0.0%** in all 3 rules. But the platform dyads `{W, D}` + `{C, D}` are the unique maximal complex on **0%** of positive states in `AND` (both positive states are exact `{C, D}`/`{W, D}` ties), **0%** in `XOR` (the customer–worker–dispatch triad `{C, W, D}` wins 8/8 positive states), and **66.67%** in `MAJ` (`{C, D}` 4, `{W, D}` 4, `{C, W, D}` 4 of 12 positive states). Only 1 of 3 rules reaches the 50% dyad-capture bar.
- **Joint kitchen–worker–customer coordination collapses early (H2 supported, with a vacuous case).** At `h = 0`, the joint `{C, M, W}` share halves by `b* = 0.25` in every rule and never rises afterwards: `AND 0.25 -> 0`, `XOR 1.00 -> 0.25`. In `MAJ` the joint share is already `0` at `b = 0`, so the halving test passes vacuously; kitchen inclusion in `MAJ` does drop from `50%` to `0%` at `b = 0.25`.
- **Direct human coordination restores 4-node integration only under parity (H3 refuted).** At `b = 1.0`, raising `h` from `0` to `1` lifts the unique 4-node win rate only in `XOR` (`0% -> 50%`, 8/16 states). `AND` and `MAJ` stay at `0%` and split into human pairs: `AND` `{C, M}` 2, `{M, W}` 2, `{C, W}` 1 unique wins; `MAJ` `{C, W}` 6, `{C, M}` 2, `{M, W}` 2. Direct coordination does bring the kitchen back (`M` inclusion `0% -> 37.5%` `AND`, `0% -> 50%` `XOR`, `0% -> 50%` `MAJ`), but in `MAJ` dispatch `D` drops out entirely (`D` inclusion `0%` at `(1, 1)`).
- **Parity coordination integrates the four nodes best (H4 supported).** Interior grid (`b, h in {0.25, 0.5, 0.75}`, 9 cells per rule): mean `mean_pos_phi_4` `XOR 0.224966 > AND 0.096756 > MAJ 0.021388` bits; mean unique 4-node win rate `XOR 0.291667 > AND 0.020833 > MAJ 0.000000`. `MAJ` never makes `{C, M, W, D}` the unique winner anywhere on the grid.
- **Noise erodes integration where integration exists (H5 refuted on the letter).** At `(0.5, 0.5)`, `AND` and `XOR` decay monotonically to `0` at `eps = 0.50`, but `MAJ` is `0` at every `eps`, so the strict-decrease clause fails.

---

## 1. Controls (C1–C3)

| Control | Specification | Result | Exact measurement |
|---|---|---|---|
| **C1** | Dispatch-following baseline `h = 0` (15 cells) | **PASS** | `C`, `M`, `W` next-state probabilities depend only on `d`, no human–human `cm` edges, in all 15 cells; `M` out-edges `0` in the 3 `b = 1, h = 0` cells |
| **C2** | Cyclic relabeling `perm = (1, 2, 3, 0)` (9 networks, 144 pairs) | **PASS** | 29 untied positive pairs invariant to `max_diff = 3.89e-16`; 8 tied positive pairs, 0 breaks; 47/62 negative pairs break invariance, max diff `1.287972` bits (logged as `PYPHI-GIG-02`) |
| **C3** | Noise collapse `eps = 0.50` (9 cells) | **PASS** | TPM all `0.5`, `cm` all zero, 0 positive states, `max abs(sia.phi) = 0` |

---

## 2. Pre-Registered Hypothesis Verdicts (H1–H6)

### H1 — Opaque batched dispatch locks `{W, D}` / `{C, D}` and severs the kitchen: **REFUTED (`R`)**
At `b = 1.0, h = 0.0`:

| Rule | `M` inclusion | `{C, D}` unique | `{W, D}` unique | `{C, W, D}` unique | `{W,D}+{C,D}` unique share of positive states | positive states | tied states |
|---|---|---|---|---|---|---|---|
| `AND` | 0.0% | 0 | 0 | 0 | 0.00% | 2 | 2 |
| `XOR` | 0.0% | 0 | 0 | 8 | 0.00% | 8 | 0 |
| `MAJ` | 0.0% | 4 | 4 | 4 | 66.67% | 12 | 0 |

The kitchen is excluded in every rule, as predicted, but platform dyads uniquely capture only `MAJ`. In `AND` the two positive states tie `{C, D}` with `{W, D}` exactly (both appear among tied winners on 2 states). `mean_pos_phi_4 = 0` in all 3 rules here: the four nodes never integrate when dispatch ignores the kitchen and everyone follows dispatch.

### H2 — Critical opacity `b*` for severing kitchen–worker–customer coordination: **SUPPORTED (`S`)**
Joint `{C, M, W}` share of positive states at `h = 0`, `b = 0, 0.25, 0.5, 0.75, 1.0`:
- `AND`: `0.250, 0.000, 0.000, 0.000, 0.000` (`b* = 0.25`)
- `XOR`: `1.000, 0.250, 0.125, 0.000, 0.000` (`b* = 0.25`)
- `MAJ`: `0.000, 0.000, 0.000, 0.000, 0.000` (`b* = 0.25`, vacuous: already `0` at `b = 0`)

All sequences are non-increasing and every `b*` lies in `{0.25, 0.5, 0.75}`, so the registered test passes. Caveat: `MAJ` never has joint `{C, M, W}` coordination at `h = 0`, so its `b*` is vacuous. Kitchen `M` inclusion at `h = 0`: `AND 0.25, 0.125, 0.0625, 0.0625, 0`; `XOR 0.25, 1.00, 0.875, 0.25, 0` (rises at low opacity before falling); `MAJ 0.50, 0, 0, 0, 0`.

### H3 — Direct human coordination restores `{C, M, W, D}`: **REFUTED (`R`)**
At `b = 1.0`, unique 4-node win rate by `h = 0, 0.25, 0.5, 0.75, 1.0`:
- `AND`: `0, 0, 0, 0, 0`
- `XOR`: `0, 0, 0.125, 0.5, 0.5`
- `MAJ`: `0, 0, 0, 0, 0`

At `(1.0, 1.0)`: `AND` unique `{C, M}` 2, `{M, W}` 2, `{C, W}` 1, 2 tied states, `M` inclusion `37.5%`, `D` inclusion `6.25%`, `mean_pos_phi_4 = 0.091046`; `XOR` unique `{C, M, W, D}` 8/16 (`50%`), `M` and `D` inclusion `50%`, `mean_pos_phi_4 = 0.625054`; `MAJ` unique `{C, W}` 6, `{C, M}` 2, `{M, W}` 2, 4 tied states, `M` inclusion `50%`, `D` inclusion `0%`, `mean_pos_phi_4 = 0.079403`. The unique `{C, M, W}` win rate at `(1, 1)` is `0` in all rules: the human triad rarely wins outright; instead the humans split into pairs and dispatch drops out under `MAJ`. Only `XOR` meets the restoration clause, and the strict increase fails in `AND` and `MAJ`.

### H4 — `XOR` integrates the four nodes best: **SUPPORTED (`S`)**

| Rule | mean `mean_pos_phi_4` (interior) | mean unique 4-node win rate (interior) | cells with any unique 4-node win (of 25) |
|---|---|---|---|
| `AND` | 0.096756 | 0.020833 | 8 |
| `XOR` | 0.224966 | 0.291667 | 24 |
| `MAJ` | 0.021388 | 0.000000 | 0 |

Peak: `XOR` at `(b = 0, h = 1)` makes `{C, M, W, D}` the unique winner on 16/16 states, with `mean_pos_phi_4 = 3.0169` bits.

### H5 — Noise monotonically erodes integration: **REFUTED (`R`)**
`mean_pos_phi_4` at `(b, h) = (0.5, 0.5)`, `eps = 0.01, 0.05, 0.15, 0.30, 0.50`:
- `AND`: `0.067513, 0.059553, 0.032551, 0.029176, 0.000000`
- `XOR`: `0.128195, 0.112782, 0.075693, 0.029739, 0.000000`
- `MAJ`: `0.000000, 0.000000, 0.000000, 0.000000, 0.000000`

`AND` and `XOR` satisfy every clause; `MAJ` is flat at zero, so it is not strictly lower at `eps = 0.50`. At `(1.0, 1.0)` all three rules decay monotonically to `0`: `AND 0.117489 -> 0`, `XOR 0.724343 -> 0`, `MAJ 0.098506 -> 0`. At `(1.0, 0.0)` all are `0` throughout.

### H6 — PyPhi 4.0 upstream audit: **SUPPORTED (`S`)**
8 of 9 logged issues reproduced (at least 3 required).

---

## 3. PyPhi 4.0 Upstream Audit Log (`results/pyphi_audit.json`)

All runs used unmodified pinned PyPhi `1.2.1.dev1470+gb78d0e342`; SHA-256 of all **77/77** `pyphi/**/*.py` files is identical before and after the runs.

1. **`PYPHI-GIG-01`** (`pyphi/network.py:94-106`, `Network._build_cm`; `cm=None` -> all-ones at lines 98–100): omitting `cm` treats the unread kitchen as connected. At `b = 1, h = 0`: **21.05x** slower (`AND`) and **21.19x** (`MAJ`), and nonzero `Phi_4` where the inferred `cm` gives `0` (max abs `1.024799` `AND`, `0.908540` `MAJ`; 5 and 6 negative states). Fully noisy `eps = 0.50`: **11.68x** slower, values `0`. **Reproduced.**
2. **`PYPHI-GIG-02`** (`pyphi/new_big_phi/__init__.py:381-410`, `sia` with `shortcircuit_func=utils.is_falsy`): negative `sia.phi` on **17.72%** (`2,917 / 16,464`) of grid + sweep calls, worst `-4.350728` bits; **47/62** negative relabeled pairs break invariance, max diff `1.287972` bits. **Reproduced.**
3. **`PYPHI-GIG-03`** (`pyphi/new_big_phi/__init__.py:578-582`, `maximal_complex`; line 519, `NullPhiStructure`): over 144 probed states, `NullPhiStructure` without `.node_indices` on **30**; Python `max()` silently drops a tied runner-up on **24** of 114 positive states; the winner changes under relabeling on **21/114** positive states. The grid + sweep has **244** tied maximal-complex states. **Reproduced.**
4. **`PYPHI-GIG-04`** (`pyphi/tpm.py:446-476`, `ExplicitTPM.infer_edge`; exact `!=` at line 473): a ghost `h = 1e-6` at `b = 1` adds 6 `cm` edges (6 -> 12) and slows the 16-state 4-node evaluation **42.90x** (`AND`), **71.83x** (`XOR`), **27.88x** (`MAJ`). At `b = 0.5` the same ghost adds edges (7 -> 13) with only `1.02x–1.48x` slowdown, but shifts `Phi_4` by up to `0.778066` bits (`AND`). A ghost `b = 1e-6` at `h = 0.5` shifts `AND` `Phi_4` by up to `0.507528` bits (a negative state moves from `-0.514205` to `-0.006677`). **Reproduced.**
5. **`PYPHI-GIG-05`** (`pyphi/data_structures/pyphi_float.py:33`; `pyphi/metrics/distribution.py:282`; `pyphi/conf.py:722-724`, `PRECISION` default 13): at `b = 1e-6, h = 0`, `PRECISION = 6` vs `13` flips the positive/non-positive verdict on **1** `AND` state (1 -> 2 positive, max diff `5.6e-07`) and **4** `MAJ` states (0 -> 4 positive, max diff `0.452600` bits). **Reproduced.**
6. **`PYPHI-GIG-06`** (`pyphi/new_big_phi/__init__.py:32-61`, `system_intrinsic_information`, NOTE lines 38–39): arbitrary tie-break. **Not reproduced here**: 8 tied positive pairs, 0 relabeling breaks.
7. **`PYPHI-GIG-07`** (`pyphi/new_big_phi/__init__.py:350-353`, `sia`): dead code — `if partitions == "GENERAL":` sits inside `if partitions is None:`. **Reproduced (static).**
8. **`PYPHI-GIG-08`** (`pyphi/conf.py:336-338`, `_override.__exit__`; `pyphi/conf.py:376-388`): leaving `config.override(PROGRESS_BARS=False)` emits a `PyPhiWarning` about `DISTINCTION_PHI_NORMALIZATION` caching although that option was never changed, because exit reloads the full snapshot and fires the option's `on_change` hook. **Reproduced.**
9. **`PYPHI-GIG-09`** (`pyphi/jsonify.py:131`, `to_json`; `pyphi/jsonify.py:186`, `dumps`): `jsonify.dumps()` on a `sia` result succeeds but emits `PyPhiWarning` "Serializing ties in SystemIrreducibilityAnalysis / RepertoireIrreducibilityAnalysis / StateSpecification is not currently supported; tie information will be lost", and the JSON has no tie data. **Reproduced.**

Minimal reproducers are the probe functions in `run_study.py` (`run_pyphi_audit`, `run_control_c2`).

---

## 4. Quick Mode (CI)

`--quick --jobs 2` uses `b, h in {0.0, 0.5, 1.0}` (27 cells), the noise sweep at `(0.5, 0.5) and reduced audit probes. H2 is `N` (needs `b in {0.25, 0.75}`). Quick tally: `H1 R, H2 N, H3 R, H4 S, H5 R, H6 S`. Quick runtime was **103.42 s** standalone and **69.7 s** through `ci/reproduce.py` on the shared box (load average about 15–20), above the 45 s target because of contention from other concurrent runs.

## 5. Artifacts & Reproduction

- Code: `model.py`, `run_study.py`
- Pre-registration: `hypotheses.md` (Commit 1, `5cd987077ac24f5e006418f167aeb6b03dd3de70`, pushed before running experiments)
- Data: `results/grid_results.csv`, `results/summary.json`, `results/pyphi_audit.json`
- Quick CI check: `python ci/reproduce.py gig-dispatch-rider-restaurant-n4-quick`
