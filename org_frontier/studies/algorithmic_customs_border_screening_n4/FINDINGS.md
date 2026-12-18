# Findings: Automated Customs & Trade-Compliance Risk-Scoring Triad (n = 4)

- **Study slug**: `algorithmic_customs_border_screening_n4`
- **Branch**: `study/dec18-customs-screening-n4`
- **Date**: 2026-12-18
- **Engine**: Exact IIT 4.0 via PyPhi pinned at `b78d0e342` (`/workspace/obgs-venv/bin/python`, `--jobs 2`, unused `graphillion` stub disclosed)
- **PyPhi integrity**: Verified intact before and after run (`77` `.py` files, SHA-256 `cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`)

## 1. Executive Summary

We ran **102 systems** and **18,107 exact `pyphi.new_big_phi.sia` calls** (wall time `144.99 s`) modeling a 4-node customs border-screening architecture: Importer/Broker (`X`), Human Customs Officer (`O`), Automated Risk-Scoring Engine (`R`), and Post-Clearance Audit Authority (`A`). All three controls passed (`C1 PASS`, `C2 PASS`, `C3 PASS`). Five of six pre-registered hypotheses were supported (`H2, H3, H4, H5, H6`) and one was informatively refuted (`H1`).

| Hypothesis | Verdict | Key Empirical Evidence |
| :--- | :---: | :--- |
| **H1** (Auto-hold expels `O` & `{X,R,A}` wins `>=50%`) | **REFUTED** | `O` inclusion is `0.0%` in all 3 rules at `(d=1, i=0)`, but `{X,R,A}` unique wins are only `2/14` (`14.3%`) in `AND`, `0/16` (`0.0%`) in `XOR`, and `2/16` (`12.5%`) in `MAJ` — dyads (led by `{X,A}`) dominate instead. |
| **H2** (Officer feedback restores `O` `>=50%` without unifying 4-node `<50%`) | **SUPPORTED** | At `(d=1, i=1)`, `O` inclusion jumps to `83.3%` (`AND`), `100.0%` (`XOR`), `75.0%` (`MAJ`), while pooled unique `{X,O,R,A}` wins are `17/44` (`38.64%`): `16/16` (`XOR`), `1/12` (`AND`), `0/16` (`MAJ`). |
| **H3** (Rule ordering `XOR > AND > MAJ` on mean clamped `Phi_4`) | **SUPPORTED** | 75-cell main-grid mean clamped `Phi_4`: `XOR = 0.334036` > `AND = 0.066034` > `MAJ = 0.015007` bits. |
| **H4** (Monotonic noise decay at `d=0.5, i=0.5`) | **SUPPORTED** | Strictly decreasing from `eps=0.01` to `0.50` in all 3 rules, collapsing to `0.000000` at `eps=0.50`. |
| **H5** (Audit `A` retained more than Broker `X` under high delegation `d in {0.75, 1.0}`) | **SUPPORTED** | `A > X` in `2/3` rules: `XOR` (`91.25%` vs `81.88%`) and `MAJ` (`68.75%` vs `56.25%`); reversed in `AND` (`67.22%` vs `74.15%`). |
| **H6** (`>=5` reproduced PyPhi 4.0 upstream issues) | **SUPPORTED** | **7 of 9** audited PyPhi 4.0 issues reproduced and logged in `results/pyphi_audit.json` with exact `file:line` locations. |

## 2. Scale & Controls

- **Scale**: `75` main-grid cells (`5 x 5 x 3` at `eps = 0.05`) + `12` extra noise-sweep cells + `12` deterministic anchors (`eps = 0.0`) + `3` C1 decoupled-`X` cells = `102` systems, plus `1,056` C2 relabeling `sia` calls = `18,107` exact `sia` calls total.
- **C1 (`X` decoupled)**: **PASS** — `X` inclusion is `0.0%` and max clamped `Phi_4 == 0.0` across all 3 rules (`AND`, `XOR`, `MAJ`).
- **C2 (Cyclic node relabeling `(X,O,R,A) -> (O,R,A,X)` at `d=0.50, i=0.50, eps=0.05`)**: **PASS** — checked `46` positive states; max `|Phi_max - Phi_max_perm| = 4.44e-16`, max `|Phi_4 - Phi_4_perm| = 2.06e-16`, and `0` `maximal_complex()` label flips.
- **C3 (`eps = 0.50` collapse)**: **PASS** — max `|Phi| = 0.00e+00` across all 3 rules, 16 states, and 11 subsets.

## 3. Core Empirical Results

### 3.1 Automation Expulsion Without Triad Formation (`d = 1.0, i = 0.0, eps = 0.05`)
Delegating auto-holds completely to `R` while suppressing officer inspection feedback (`i = 0`) turns the human officer `O` into a pure downstream sink (`0.0%` inclusion in `AND`, `XOR`, `MAJ`; `Phi_4 = 0.0`). Contrary to our pre-registered expectation in `H1`, the remaining automated compliance triad `{X, R, A}` rarely holds together as a single irreducible unit:
- **`AND`**: `{X, R, A}` wins `2/14` positive states (`14.3%`); `{X, A}` is the top unique winner (`mean Phi_max = 0.823614` bits).
- **`XOR`**: `{X, R, A}` wins `0/16` positive states (`0.0%`); `{X, A}` captures `16/16` states (`incl_X = 1.0, incl_A = 1.0, incl_R = 0.0, mean Phi_max = 1.402154` bits). At the deterministic anchor `eps = 0.0`, all `8` reachable positive states tie across the symmetric pairs of `{X, R, A}`.
- **`MAJ`**: `{X, R, A}` wins `2/16` positive states (`12.5%`); `{X, A}` is the top unique winner (`mean Phi_max = 0.411288` bits).

### 3.2 Officer Discretionary Feedback Splits Rules: Full Unification vs. Risk-Engine Bypass (`d = 1.0, i = 1.0, eps = 0.05`)
Restoring full officer discretionary inspection feedback (`i = 1.0`) under full auto-hold delegation (`d = 1.0`) brings the human officer `O` back into the winning complex across every rule, but produces a sharp bifurcation by decision rule:
- **`XOR` (parity / contradiction-sensitive screening)**: Unifies the entire 4-node customs system on `16/16` states (`100.0%` unique `{X, O, R, A}` wins, `mean Phi_4 = 2.262697` bits; `3.000000` bits at `eps = 0.0`).
- **`AND` (strict consensus screening)**: `O` inclusion reaches `83.3%` (`10/12`), but unique `{X, O, R, A}` wins are only `1/12` (`8.3%`, `mean Phi_4 = 0.229232` bits). The top unique winner is `{X, O, A}`, and risk-engine `R` inclusion falls to `41.7%`.
- **`MAJ` (majority voting)**: `O` inclusion reaches `75.0%` (`12/16`), yet unique `{X, O, R, A}` wins are `0/16` (`0.0%`, `mean Phi_4 = 0.017284` bits). The top unique winner is again `{X, O, A}` (winning `10/16` states at `eps = 0.0`), squeezing the automated risk engine `R` down to `37.5%` inclusion.

### 3.3 Main-Grid Totals (`75` cells, `eps = 0.05`) and Noise Sweep (`d = 0.50, i = 0.50`)
Across the 25 main-grid cells per rule:
- **`XOR`**: `mean Phi_4 = 0.334036` bits; `127/392` unique 4-node wins; mean node inclusions `X=77.75%, O=56.00%, R=70.75%, A=84.50%`.
- **`AND`**: `mean Phi_4 = 0.066034` bits; `9/333` unique 4-node wins; mean node inclusions `X=69.00%, O=38.75%, R=52.59%, A=61.34%`.
- **`MAJ`**: `mean Phi_4 = 0.015007` bits; `6/400` unique 4-node wins; mean node inclusions `X=49.50%, O=31.50%, R=68.00%, A=72.50%`.

Noise sweep at `(d = 0.50, i = 0.50)` (mean clamped `Phi_4` in bits):
| `eps` | `AND` | `XOR` | `MAJ` |
| :---: | :---: | :---: | :---: |
| `0.01` | `0.068662` | `0.138246` | `0.017607` |
| `0.05` | `0.060510` | `0.119905` | `0.015907` |
| `0.15` | `0.033632` | `0.076499` | `0.011515` |
| `0.30` | `0.010722` | `0.026939` | `0.005157` |
| `0.50` | `0.000000` | `0.000000` | `0.000000` |

## 4. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

Seven of nine audited upstream PyPhi 4.0 issues reproduced empirically on our customs-screening networks:
1. **`PYPHI-CUST-01` (medium, `pyphi/new_big_phi/__init__.py:297-413`)**: `2,206` negative raw `sia.phi` values returned across the 75-cell main sweep (minimum `-1.557156` bits on `AND (d=0, i=1, eps=0.05), state=[0,1,1,1], {X,O,R,A}`).
2. **`PYPHI-CUST-02` (medium, `pyphi/network.py:58-75`)**: Passing `cm=None` defaults to a complete 16-edge CM vs our 7-edge sparse CM at `(1,0)`, causing a `35.87x` slowdown (`0.08463 s` vs `0.00236 s`).
3. **`PYPHI-CUST-03` (medium, `pyphi/tpm.py:478-488`)**: Adding a `1e-6` ghost perturbation on decoupled `O -> X` triggers `infer_cm()` edge insertion and a `293.81x` `sia()` slowdown (`0.69318 s` vs `0.00236 s`, `6.18e-7` bit drift).
4. **`PYPHI-CUST-04` (high, `pyphi/convert.py:218-391`)**: `sbn2sbs -> sbs2sbn` round-trip floating-point drift (`2.22e-16`) causes `ExplicitTPM.infer_cm()` to alter **all `75/75` main-grid networks**, injecting **`383` false edges**.
5. **`PYPHI-CUST-05` (medium, `pyphi/tpm.py:329-347`)**: `ExplicitTPM(tpm_16x4).conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`.
6. **`PYPHI-CUST-08` (high, `pyphi/models/cuts.py:196-224`)**: `SystemPartition` ignores `direction` in `__eq__`/`__hash__` (`len({sp_cause, sp_effect}) == 1`), and `Cut.from_json()` leaves JSON `list`s instead of `tuple`s, breaking `==`.
7. **`PYPHI-CUST-09` (low, `pyphi/exceptions.py:13-19`)**: `StateUnreachableError` duplicates its message text when pickled across `ProcessPoolExecutor` workers (observed live on deterministic anchors).

Two checks did not reproduce on this model family (informative negatives): `PYPHI-CUST-06` (`PRECISION=6` vs `13` had `0.0` max diff on 12 asymmetric states) and `PYPHI-CUST-07` (`maximal_complex()` had `0` singleton wins on `MAJ (0.5, 0.5)` and `0` C2 relabeling flips across `46` positive states).
