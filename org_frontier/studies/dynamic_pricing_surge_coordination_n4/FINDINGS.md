# Findings: Two-Sided Marketplace Surge Pricing & Worker-Rider Coupling (n = 4)

**Study**: `org_frontier/studies/dynamic_pricing_surge_coordination_n4`  
**Branch**: `study/dec18-surge-pricing-n4`  
**Date**: 2026-12-18  
**Instrument**: Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`; unused `graphillion` helper replaced by a stub, disclosed).  
**Scale**: 150 main-grid cells (`5 kappa x 5 rho x 3 rules x 2 modes`) + 12 exogenous-`D` control cells (C1) + 12 relabeled networks (C3) + 6 PyPhi 4.0 upstream audit probes; **17,088** main-grid exact `sia` evaluations (**672** C1 `sia` evaluations); full wall-clock runtime **144.98s** (`--jobs 2`).

---

## Executive Summary

**Verdict tally**: `H1 R, H2 R, H3 R, H4 R, H5 S, H6 S`  
**Controls**: `C1 PASS, C2 PASS, C3 PASS` (untied positive states invariant to `5.83e-16`, while tied `system_state` cases expose a headline PyPhi 4.0 sign-flip bug logged as `PYPHI-SURGE-06`).

Algorithmic surge pricing under **opaque** intermediation (no direct `W <-> B` link) fails to integrate drivers, riders, the surge algorithm, and demand shocks into a dominant 4-node market. Even at maximum surge sensitivity (`kappa = 1.0`) with fully compliant drivers (`rho = 0.0`), the 4-node market `{W, B, S, D}` is the unique maximal complex on only **6.25%** of states in `XOR` and `MAJ` (and **0.00%** in `AND`), while asymmetric 2-node algorithmic loops (`{W, S}`, `{B, S}`, `{S, D}`) dominate the interior in all 3 dispatch rules (**H5 supported**).

Adding **price transparency** (a direct `W <-> B` link) dramatically rescues driver inclusion under full algorithmic refusal (`rho = 1.0`) — jumping from **0.0%** (opaque) to **87.5%** (`AND`) and **68.75%** (`XOR`, `MAJ`) — and triggers a **dispatch-rule reversal**: `XOR` leads under opaque pricing (`0.019397` vs. `MAJ` `0.010817` bits), whereas `MAJ` overtakes `XOR` by **+92.2%** under transparent pricing (`0.034176` vs. `0.017786` bits).

---

## 1. Controls (C1–C3)

| Control | Specification | Result | Exact Measurement |
|---|---|---|---|
| **C1** | Exogenous `D` without feedback (`P(D'=1)=0.5`, 12 cells) | **PASS** | `cm[:, 3] == 0`, `max_pos_phi_4 == 0.0`, `D` inclusion `== 0.0%` across all 192 states |
| **C2** | Static price `kappa = 0.0` (30 cells in main grid) | **PASS** | `cm[:, 2] == 0`, `max_pos_phi_4 == 0.0`, `S` inclusion `== 0.0%` across all 480 states |
| **C3** | Cyclic relabeling `perm = (1, 2, 3, 0)` (12 networks, 192 pairs) | **PASS** | `30/30` untied positive pairs invariant to `max_diff = 5.83e-16`; `2` tied-`system_state` pairs flip sign across zero (logged as `PYPHI-SURGE-06`); `96/139` negative pairs break invariance up to `0.603465` bits (logged as `PYPHI-SURGE-02`) |

---

## 2. Pre-Registered Hypothesis Verdicts (H1–H6)

### H1 — Opaque surge-pricing integration: **REFUTED (`R`)**
- At `opaque, rho = 0.0`, raising `kappa` from `0.25` to `1.0` leaves `AND` flat at `0.000000 -> 0.000000` bits, while raising `XOR` (`0.006628 -> 0.057658`) and `MAJ` (`0.004483 -> 0.030888`).
- Unique 4-node maximal-complex capture at `(opaque, 1.0, 0.0)` is only **`0.00%` (`AND`)**, **`6.25%` (`XOR`)**, and **`6.25%` (`MAJ`)** — far below the pre-registered `50%` threshold.

### H2 — Worker refusal expels `W` and shifts control to `{B, S, D}` / `{S, D}`: **REFUTED (`R`)**
- At `opaque, kappa = 1.0, rho = 1.0`, driver `W` inclusion drops to **`0.0%`** in all 3 rules.
- However, `mean_pos_phi_4` across `rho in {0.0, 0.25, 0.5, 0.75, 1.0}` is **non-monotone in `MAJ`** (`0.030888, 0.030382, 0.040248, 0.018943, 0.000000`, peaking at mid-refusal `rho = 0.5`), flat at `0` in `AND`, and monotonically decreasing only in `XOR` (`0.057658 -> 0.037343 -> 0.031309 -> 0.014221 -> 0.000000`).
- Combined `{B, S, D} + {S, D}` positive-state share at `rho = 1.0` is **`12.5%` (`AND`)**, **`50.0%` (`XOR`)**, and **`18.75%` (`MAJ`)** (all `< 75%`, as the `{B, D}` rider-demand dyad captures the remaining states).

### H3 — Price transparency rescues 4-node integration under worker refusal: **REFUTED (`R`)**
- Enabling direct `W <-> B` transparency rescues `W` inclusion at `(transparent, kappa = 1.0, rho = 1.0)` to **`87.5%` (`AND`)**, **`68.75%` (`XOR`)**, and **`68.75%` (`MAJ`)** (all `> 50%`, vs. `0.0%` opaque).
- Over active refusal cells (`kappa > 0, rho > 0`), transparency increases `mean_pos_phi_4` for `AND` (`0.000000 -> 0.008696`) and `MAJ` (`0.009487 -> 0.030821`, **+224.9%**), but **slightly decreases `XOR`** (`0.015630 -> 0.015165`, `-3.0%`), refuting universal increase across all 3 rules.

### H4 — `XOR` parity dispatch dominance in both regimes: **REFUTED (`R`)**
- Under `opaque` pricing (`kappa > 0`), `XOR` leads: `mean_pos_phi_4` = `0.019397` (`MAJ` `0.010817`, `AND` `0.000000`); unique 4-node win rate = `2.19%` (`MAJ` `1.56%`, `AND` `0.00%`).
- Under `transparent` pricing (`kappa > 0`), **`MAJ` overtakes `XOR`** on both metrics: `mean_pos_phi_4` = **`0.034176`** vs. `XOR` `0.017786` (`AND` `0.010002`), and unique 4-node win rate = **`3.125%`** vs. `XOR` `2.1875%` (`AND` `0.00%`).

### H5 — Interior opaque decoupling into asymmetric 2-node loops: **SUPPORTED (`S`)**
- Over the opaque interior (`kappa, rho in {0.25, 0.5, 0.75}`), combined 2-node algorithmic loops (`{W, S} + {B, S} + {S, D}`) beat the 4-node market `{W, B, S, D}` in **3 of 3 rules**:
  - `AND`: `13.19%` vs. `0.00%`
  - `XOR`: `15.28%` vs. `2.78%`
  - `MAJ`: `13.89%` vs. `0.00%`

### H6 — PyPhi 4.0 upstream audit (standing rule): **SUPPORTED (`S`)**
- **6 of 6** probed PyPhi 4.0 upstream issues reproduced empirically with exact file/line citations (logged in `results/pyphi_audit.json`).

---

## 3. PyPhi 4.0 Upstream Audit Log (`results/pyphi_audit.json`)

All experiments ran on unmodified pinned PyPhi `1.2.1.dev1470+gb78d0e342` (`PRECISION = 13`).

1. **`PYPHI-SURGE-01`** (`pyphi/network.py:94-106`, `_build_cm`): Omitting `cm` defaults to an all-ones connectivity matrix, bypassing `is_strong()` on decoupled marketplace boundaries and causing a **`16.06x–30.25x` slowdown** (`19.60x` on `XOR kappa=0`, `16.06x` on `AND rho=1`, `30.25x` on `MAJ exogenous_D`).
2. **`PYPHI-SURGE-02`** (`pyphi/new_big_phi/__init__.py:381-410`, `sia`): First-falsy partition short-circuiting (`shortcircuit_func=utils.is_falsy`) yielded negative `sia.phi` on **`23.46%` (`4,008 / 17,088`)** of main-grid evaluations (worst `-0.686562` bits) and broke node-relabeling invariance on **`96 / 139` (`69.06%`)** negative C3 pairs (max diff `0.603465` bits), while untied positive pairs remained invariant to `5.83e-16`.
3. **`PYPHI-SURGE-03`** (`pyphi/new_big_phi/__init__.py:578-582`, `maximal_complex`): Python `max()` silently drops tied complexes (`3 / 48` sampled states; `86` tied maximal-complex states across the 150-cell grid) and falls back to `NullPhiStructure()` which lacks `.node_indices`.
4. **`PYPHI-SURGE-04`** (`pyphi/tpm.py:446-476`, `ExplicitTPM.infer_edge`): Exact `!=` edge test causes a `kappa = 1e-6` ghost edge to trigger full 4-node MIP search — **`26.89x` (`AND`), `50.04x` (`MAJ`), `80.72x` (`XOR`)** slower than `kappa = 0` while returning `<= 2.78e-7` bits (`0.0` on `AND`).
5. **`PYPHI-SURGE-05`** (`pyphi/new_big_phi/__init__.py:290-295` & `pyphi/conf.py`, `PRECISION`): Lowering `PRECISION` from `13` to `6` at `kappa = 1e-6` creates **`18` false-positive sign flips** across the 3 rules (`AND`: `0 -> 3`, `XOR`: `2 -> 12`, `MAJ`: `1 -> 6` positive states).
6. **`PYPHI-SURGE-06`** (`pyphi/new_big_phi/__init__.py:32-61`, `system_intrinsic_information`): Arbitrary tie-breaking among equal-`II` cause states (`# TODO(ties) deal with ties here`) breaks node-relabeling invariance on positive states and **flips `Phi_4` across zero** on `2` C3 states (`XOR`, `transparent`, state `(0,1,1,0)`): at `(kappa=0.5, rho=0.5)` from `-0.067524` to `+0.027602` (`diff = 0.095126` bits), and at `(kappa=1.0, rho=0.25)` from `-0.042188` to `+0.029835` (`diff = 0.072022` bits).

---

## 4. Artifacts & Reproduction

- Code: `model.py`, `run_study.py`
- Pre-registration: `hypotheses.md` (committed before running experiments)
- Data: `results/grid_results.csv`, `results/summary.json`, `results/pyphi_audit.json`
- Quick CI check: `python ci/reproduce.py dynamic-pricing-surge-coordination-n4-quick`
