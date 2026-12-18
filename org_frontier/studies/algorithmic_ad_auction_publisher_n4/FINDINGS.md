# Findings: Programmatic Ad Exchange, Advertiser, Publisher & Direct Reader Patronage (n = 4)

**Study**: `org_frontier/studies/algorithmic_ad_auction_publisher_n4`  
**Branch**: `study/dec18-ad-exchange-patronage-n4`  
**Date**: 2026-12-18  
**Instrument**: Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`; unused `graphillion` helper replaced by a stub, disclosed).  
**Pre-registration**: `hypotheses.md` was pushed as commit 1 (`c9f7c9c64fc3061d4121dfde356cfeea271354c1`) before any experiment ran.  
**Scale**: 75 main-grid cells (`5 x_ad x 5 s_pat x 3 rules`) + 15 U-decoupled control cells (C1) + 30 noise-sweep cells + 9 relabeled networks (C2, 144 state pairs) + 7 PyPhi 4.0 audit probes. Exact `sia` evaluations: **5,856** (main grid) + **576** (C1) + **1,728** (noise) = **8,160**. Full wall-clock runtime **104.05s** (`--jobs 2`).

---

## Executive Summary

**Verdict tally**: `H1 R, H2 S, H3 R, H4 R, H5 S, H6 S`  
**Controls**: `C1 PASS, C2 PASS, C3 PASS`

- **Full programmatic mediation expels the reader, but the leftover is not always the advertiser-exchange lock (`H1` refuted).** At `(x_ad = 1.0, s_pat = 0.0)`, Reader `U` inclusion is **0.0%** in all 3 rules. `{A, X}` + `{B, A, X}` capture **100%** of positive states in `AND` (only 2 positive states, one a tie among `{B, X}`, `{A, X}`, `{B, A, X}`) and **100%** in `XOR` (all 16 states won by `{A, X}`), but only **66.7%** in `MAJ` (winners `{B, X}` 4, `{A, X}` 4, `{B, A, X}` 4 of 12 positive states), below the pre-registered 75%.
- **The reader drops out at the same grid threshold in every rule (`H2` supported).** At `s_pat = 0`, `U` inclusion over `x_ad = 0, 0.25, 0.5, 0.75, 1.0` is `AND`: 100%, 100%, 87.5%, 43.75%, 0%; `XOR`: 100%, 100%, 75%, 0%, 0%; `MAJ`: 100%, 100%, 93.75%, 31.25%, 0%. So `x_ad* = 0.75` in all 3 rules.
- **Patronage restores the reader-publisher dyad under `AND` and `MAJ`, but not under `XOR` (`H3` refuted).** At `x_ad = 1.0`, raising `s_pat` from 0 to 1 lifts `{U, B}` wins from 0% to **87.5%** (`AND`) and **62.5%** (`MAJ`), with `U` inclusion equal to those values; under `XOR`, `{U, B}` stays at **0%** and `{A, X}` wins **100%** of states even at full patronage. The 4-node whole `{U, B, A, X}` never wins any state anywhere in the 75-cell main grid (0.0% in every rule).
- **`XOR` has the highest 4-node `Phi`, but no rule ever produces a 4-node complex (`H4` refuted).** Active-grid mean `mean_pos_phi_4`: `XOR 0.024993` > `MAJ 0.012614` > `AND 0.005167` bits, but the `{U, B, A, X}` any-win rate is 0.0% for all three rules, so `XOR` is not strictly higher on that metric.
- **Noise decays integration monotonically (`H5` supported).** All 6 noise curves fall at every step and reach 0 at `eps = 0.50`.

---

## 1. Controls (C1-C3)

| Control | Specification | Result | Exact measurement |
|---|---|---|---|
| **C1** | U-decoupled ad-tech control: `P(U' = 1) = 0.5`, `w_U = 0`, `s_pat = 0`, 5 `x_ad` x 3 rules = 15 cells (240 states) | **PASS** | `cm` row 0 and column 0 zero, `U` inclusion `0.0%`, no winning subset contains `U` |
| **C2** | Cyclic relabeling `perm = (1, 2, 3, 0)`, 3 rules x 3 points = 9 networks (144 pairs) | **PASS** | 21 untied positive pairs invariant, max diff `2.78e-16`; 0 tied positive pairs; 91/109 negative pairs break invariance, max diff `0.944638` bits |
| **C3** | High-noise collapse at `eps = 0.50`, 6 cells (96 states) | **PASS** | TPM identically 0.5, `cm` all zero, every subset `Phi = 0` |

---

## 2. Pre-Registered Hypothesis Verdicts (H1-H6)

### H1 - Full programmatic mediation locks ad-tech and expels the reader: **REFUTED (`R`)**
At `(x_ad = 1.0, s_pat = 0.0)`:

| Rule | `U` inclusion | `{A,X}` + `{B,A,X}` share of positive states | Positive states | Winners (any) |
|---|---|---|---|---|
| `AND` | 0.0% | 100.0% | 2 | `{B,X}` 1, `{A,X}` 1, `{B,A,X}` 1 (tied state) |
| `XOR` | 0.0% | 100.0% | 16 | `{A,X}` 16 |
| `MAJ` | 0.0% | 66.7% | 12 | `{B,X}` 4, `{A,X}` 4, `{B,A,X}` 4 |

Reader expulsion holds in all rules, but `MAJ` splits the ad-tech block between the publisher-exchange dyad `{B, X}` and the advertiser-side complexes, so the 75% criterion fails.

### H2 - Critical mediation threshold `x_ad*`: **SUPPORTED (`S`)**
`U` inclusion at `s_pat = 0` is non-increasing in `x_ad` in all 3 rules, and the smallest grid `x_ad` with `U` inclusion `<= 50%` is `x_ad* = 0.75` for `AND`, `XOR`, and `MAJ`. `XOR` loses the reader earliest and hardest (0% already at `x_ad = 0.75`).

### H3 - Patronage restores `{U, B}` disintermediation rather than 4-node integration: **REFUTED (`R`)**
At `x_ad = 1.0`, `s_pat = 0 -> 1`:

| Rule | `{U,B}` any-win `s_pat=0` | `{U,B}` any-win `s_pat=1` | `{U,B,A,X}` any-win `s_pat=1` | `U` inclusion `s_pat=1` | `{A,X}` any-win `s_pat=1` |
|---|---|---|---|---|---|
| `AND` | 0.0% | 87.5% | 0.0% | 87.5% | 12.5% |
| `XOR` | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% |
| `MAJ` | 0.0% | 62.5% | 0.0% | 62.5% | 37.5% |

`AND` and `MAJ` meet all three conditions; `XOR` fails because full patronage never brings `U` back. Where patronage works, it restores the `{U, B}` dyad, not the 4-node ecosystem. At partial mediation the `XOR` reader can return: at `(x_ad = 0.75, s_pat = 1.0)`, `{U, B}` wins 62.5% under `XOR`.

### H4 - `XOR` parity monetization dominance: **REFUTED (`R`)**
Active grid (`x_ad > 0`, 20 cells per rule): mean `mean_pos_phi_4` is `XOR 0.024993`, `MAJ 0.012614`, `AND 0.005167` bits, so `XOR` leads on 4-node `Phi`. But `{U, B, A, X}` any-win rate is `0.0%` for all three rules, so `XOR` does not strictly exceed the others on that metric.

### H5 - Noise decay: **SUPPORTED (`S`)**
Mean best-subset `Phi` over `eps = 0.01, 0.05, 0.15, 0.30, 0.50`:

| Rule, point | Sequence (bits) |
|---|---|
| `AND` (1.0, 0.0) | 0.239412, 0.200303, 0.122375, 0.034615, 0.0 |
| `AND` (1.0, 1.0) | 0.501884, 0.432374, 0.288714, 0.114244, 0.0 |
| `XOR` (1.0, 0.0) | 0.942400, 0.735937, 0.364317, 0.115235, 0.0 |
| `XOR` (1.0, 1.0) | 0.942400, 0.735937, 0.364317, 0.118071, 0.0 |
| `MAJ` (1.0, 0.0) | 0.609391, 0.490375, 0.285243, 0.109500, 0.0 |
| `MAJ` (1.0, 1.0) | 0.567662, 0.455974, 0.277058, 0.116483, 0.0 |

### H6 - PyPhi 4.0 upstream audit: **SUPPORTED (`S`)**
6 of 7 logged issues reproduced (details below).

---

## 3. PyPhi 4.0 Upstream Audit (standing rule)

Pinned `pyphi 1.2.1.dev1470+gb78d0e342`; no file in site-packages was modified. Full evidence in `results/pyphi_audit.json`.

| ID | Location | Finding | Reproduced |
|---|---|---|---|
| `PYPHI-ADPUB-01` | `pyphi/network.py:94-106` (`Network._build_cm`) | `cm=None` assumes all-to-all connectivity. Slowdown vs inferred `cm`: **15.55x** (U-decoupled `AND`), **22.66x** (`x_ad=0`, `XOR`), **27.54x** (full mediation `MAJ`); in the last case `cm=None` yields 1 negative `Phi_4` state (`-0.533459`) where the inferred `cm` gives 0. | Yes |
| `PYPHI-ADPUB-02` | `pyphi/new_big_phi/__init__.py:297-413` (`sia`, `shortcircuit_func=utils.is_falsy` at line 389) | **2,579 / 7,584** (34.01%) `sia` calls returned negative `Phi`, worst `-4.350728` bits; **91/109** negative relabeled pairs differ, max diff `0.944638` bits. | Yes |
| `PYPHI-ADPUB-03` | `pyphi/new_big_phi/__init__.py:578-582` (`maximal_complex`) | Of 96 probed states, **16** return `NullPhiStructure` without `.node_indices`; **7** states have tied top complexes silently resolved by `max()` (e.g. `AND`, `(1,1)`, state `(1,1,1,1)`: `{A,X}` and `{B,X}` tie at `1.671429`, `{A,X}` returned); 6 tied-max states in the main grid. | Yes |
| `PYPHI-ADPUB-04` | `pyphi/tpm.py:446-476` (`ExplicitTPM.infer_edge`) | Exact `!=` treats `x_ad = 1e-6` ghost edges as real: `cm` edges 2 -> 7, slowdown **29.82x** (`AND`), **65.30x** (`XOR`), **26.48x** (`MAJ`). | Yes |
| `PYPHI-ADPUB-05` | `pyphi/conf.py:722` (`PRECISION`, default 13) via `pyphi/utils.py:104-108` (`eq`); `PyPhiFloat` comparisons `pyphi/data_structures/pyphi_float.py` | `PRECISION=6` vs 13: at `x_ad = 1 - 1e-6`, max diff **1.024799** bits (`AND`), 0.540584 (`XOR`), 0.533459 (`MAJ`), with **11, 9, 12** positive/non-positive flips; at `x_ad = 1e-6`, 8, 4, 7 false-positive flips. | Yes |
| `PYPHI-ADPUB-06` | `pyphi/new_big_phi/__init__.py:32-61` (`system_intrinsic_information`) | Arbitrary system-state tie-break: no tied positive `Phi_4` pairs occurred in the C2 sample (0 tied positive pairs), so no break was observed here. | No |
| `PYPHI-ADPUB-07` | `pyphi/tpm.py:329-343` (`ExplicitTPM.conditionally_independent`) | `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2-D state-by-node TPM (`XOR`, `(0.5, 0.5)`). | Yes |

---

## 4. Reproduction

```
PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.algorithmic_ad_auction_publisher_n4.run_study --jobs 2
PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.algorithmic_ad_auction_publisher_n4.run_study --quick --jobs 2
```

Quick mode uses `x_ad, s_pat in {0, 1}` and `eps in {0.05, 0.50}`; it reports `H2: N` because the intermediate `x_ad` grid is omitted. Results: `results/grid_results.csv`, `results/summary.json`, `results/pyphi_audit.json`.

## 5. Caution

This is a minimal 4-node binary model with symmetric channel noise, not a calibrated ad-tech simulator. The conclusions are about which subsets form the maximal complex under these rules, not about revenue.
