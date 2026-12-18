# Findings: Regulatory Capture & Compliance Theater (n = 4)

**Study ID:** `regulatory_sandbox_compliance_trap_n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via PyPhi 4.0 (`1.2.1.dev1470+gb78d0e342`; `graphillion` stub disclosed; `SHORTCIRCUIT_SIA = True`, `PARALLEL = False` inside workers, `--jobs 2`).  
**Scope:** 208 unique `n = 4` networks (`R, P, W, C`), 36,608 exact `sia()` evaluations (16 global states × 11 candidate subsets of size `>= 2`), completed in **252.55s** with `0` unreachable states.  
**Pre-registration:** `hypotheses.md` was committed and pushed (`ea8cd12b`) before any experiment code was executed.

---

## 1. Executive Summary

We tested four institutional architectures for regulating an algorithmic platform `P` mediating between a worker `W` and a customer `C`:
1. **`ExPost_Transparency`** (`P -> R` reporting only; no binding `R -> P` sanction),
2. **`Bilateral_Rulemaking`** (`R <-> P` binding enforcement; no direct `W, C -> R` channel),
3. **`Whistleblower_Oversight`** (`R <-> P` binding enforcement plus direct `W, C -> R` grievance channel),
4. **`Revolving_Door_Capture`** (`R <-> P` binding enforcement where `P` shapes `R`'s decision rule with weight `k in [0, 1]`).

**All 4 controls (C1–C4) passed.** Of the 6 pre-registered hypotheses, **1 was supported (H5)** and **5 were informatively refuted (H1, H2, H3, H4, H6)**, revealing four sharper structural laws of algorithmic regulation:

1. **Compliance theater excludes the regulator 100%, yet passive audit logs still reshape the market's cause structure (H1):** Across all 27 `(rule, r)` cells of `ExPost_Transparency`, Regulator `R` achieves **0.0%** inclusion in maximal complexes (`max_r_incl = 0.0`). Yet `mean_max_phi` is **not** invariant to reporting weight `r`: in `XOR`, raising `P -> R` reporting from `r = 0.0` to `1.0` lifts `mean_max_phi` by **+0.7134 bits** (`0.6888 -> 1.4022`) and shifts the winning complex from **100% `{P, W, C}`** to **100% `{W, C}`**. Because IIT 4.0 conditions background nodes `(R, P)` on their current state when evaluating `{W, C}`, a passive ex-post log `P -> R` retrodictively disambiguates `P(t-1)` from `R(t)` (`ii_c` of `{W, C}` jumps `0.0000 -> 1.4022`) while `{P, W, C}` stays exactly invariant (`1.377551`).
2. **Bilateral rulemaking without whistleblowers locks into `{R, P}` capture only at strong enforcement, whereas whistleblowers flip `r = 1.0` from 100% capture to 100% 4-node accountability (H2, H3):** At `r >= 0.75` pooled across rules, `Bilateral_Rulemaking` hits `36.11%` `{R, P}` wins (`WC` joint inclusion `57.83%`), below the 50% pooled bar because `AND`/`XOR` stay market-dominated at `r = 0.75`. At full binding enforcement (`r = 1.0`), however, `Bilateral_Rulemaking` collapses into `{R, P}` capture on **100.0%** of `XOR`, **62.5%** of `MAJ`, and **50.0%** of `AND` states (**70.8%** pooled; `whole_phi = 0.0000`). Adding `W, C -> R` (`Whistleblower_Oversight`) boosts `mean_whole_phi` on **9 / 9 (100%)** cells at `r >= 0.75` (**12.05×** in `XOR` at `r = 0.75`: `0.3775` vs `0.0313`) and flips `XOR` at `r = 1.0` from **100.0% `{R, P}` capture** to **100.0% 4-node `{R, P, W, C}` accountability** (`whole_phi = 1.5085` bits, `R_incl = 100%`, `WC_incl = 100%`).
3. **Revolving-door capture destroys 4-node accountability and locks all three rules into 100% `{R, P}` capture at `(r = 1, k = 1)`, with a non-monotonic bump at `k = 0.25` (H4):** At `r = 1.0` in `XOR`, increasing capture `k` drops `{R, P, W, C}` wins monotonically from **100.0% (`k = 0`) -> 50.0% (`k = 0.25`) -> 0.0% (`k >= 0.50`)**, and at `(r = 1.0, k = 1.0)` all three rules lock **100.0%** into the captured `{R, P}` dyad (`whole_phi = 0.0000`, `WC_incl = 0.0%`). At `r = 0.75`, however, `XOR` exhibits a non-monotonic peak at `k = 0.25` (`win_RPWC = 37.5%`, `mean_whole_phi = 0.4170` vs `0.3775` at `k = 0`) before collapsing at `k >= 0.50`, while `AND` and `MAJ` jump to **87.5%** `{R, P}` capture at `k = 0.75`.
4. **Nonlinear `XOR` dominates monotone `AND`/`MAJ` by 7.2×–13.4×, and noise decays monotonically in 12 / 12 series (H5, H6):** Across `Whistleblower_Oversight` (`r in (0, 1)`), `XOR` reaches `0.218518` bits vs `AND = 0.030329` (**+0.188189 bits**, **7.20×**) and `MAJ = 0.016301` (**+0.202217 bits**, **13.41×**). Channel noise `eps: 0.02 -> 0.35` decays `mean_max_phi` strictly monotonically in **12 / 12 (100%)** series, with drops of **69.33%–98.07%** (missing the 75% floor only on three `MAJ` series: `69.33%`, `71.53%`, `73.00%`).

---

## 2. Controls (C1–C4)

| Control | Criterion | Observed | Status |
|---|---|---|---|
| **C1** Zero-sanction sink exclusion | `r_incl == 0.0` across all 48 zero-sanction cells (`ExPost_Transparency` all `r` + `r = 0` in other 3 archs) | `max_r_incl = 0.0` (48/48 cells) | **PASS** |
| **C2** Exact `W <-> C` permutation symmetry (`Phi > 0`) | `0` breaks on positive-`Phi` states (`<= 1e-9`) | `0` breaks on `Phi > 0` (`max_diff = 0.0`); `80` breaks on `Phi <= 0` (logged in `PYPHI-RC-02`) | **PASS** |
| **C3** Boundary identity `Capture(r, k=0) == Whistleblower(r)` | `max_tpm_diff == 0.0` and `max_phi_diff <= 1e-12` across all 15 `(rule, r)` pairs | `max_tpm_diff = 0.0`, `max_phi_diff = 0.0` | **PASS** |
| **C4** Null boundary `eps = 0.50` | `mean_max_phi <= 1e-12` across all 4 architectures | `max_phi = 0.0` (4/4 cells) | **PASS** |

---

## 3. Pre-Registered Hypothesis Verdicts (H1–H6)

| Hypothesis | Pre-Registered Bar | Observed | Verdict |
|---|---|---|---|
| **H1** Ex-post transparency exclusion & `r`-invariance | `R_incl == 0.0%` AND `max_dev(mean_max_phi) <= 1e-9` across `r` | `R_incl = 0.0%` (27/27 cells), BUT `max_dev = 0.713378` bits (background retrodiction of `P(t-1)` via `R(t)`) | **REFUTED** (exclusion confirmed; invariance falsified) |
| **H2** Bilateral rulemaking capture dyad (`r >= 0.75`) | Pooled `win_RP >= 50.0%` AND `WC_incl < 50.0%` | Pooled `win_RP = 36.11%`, `WC_incl = 57.83%` (at `r = 1.0` alone: `win_RP = 70.83%`, `XOR = 100.0%`) | **REFUTED** (capture threshold lies above `r = 0.75` for `AND`/`XOR`) |
| **H3** Whistleblower oversight restores 4-node accountability | `win_RPWC` lift `>= +20 pp` at `r in {0.50, 0.75}` AND higher `mean_whole_phi` on `>= 75%` of `(rule, r > 0)` | Lift `= 0.0 pp` at `r in {0.50, 0.75}`; higher `mean_whole_phi` on **13/24 (54.17%)** overall, **9/9 (100%)** at `r >= 0.75`; **+100 pp** `RPWC` flip in `XOR` at `r = 1.0` | **REFUTED** (requires `r = 1.0` + `XOR` to overtake dyads) |
| **H4** Revolving-door capture threshold (`r = 0.75`) | Monotonic `win_RPWC` decay in `k` AND `k* <= 0.50` | Non-monotonic `XOR` bump at `k = 0.25` (`0.0% -> 12.5% -> 0.0%` pooled); `k* = 0.0` (`win_RP > win_RPWC` throughout); at `r = 1.0, k = 1.0`, **100%** `{R, P}` capture in all 3 rules | **REFUTED** (non-monotonic `k = 0.25` bump) |
| **H5** Rule asymmetry (`XOR` vs `AND`/`MAJ` in Whistleblower) | `XOR` beats both `AND` and `MAJ` by `>= +0.10` bits on interior `r in (0, 1)` | `XOR = 0.218518` vs `AND = 0.030329` (`+0.188189`, **7.20×**) and `MAJ = 0.016301` (`+0.202217`, **13.41×**) | **SUPPORTED** |
| **H6** Noise attenuation (`eps: 0.02 -> 0.35`) | Monotonic in `>= 10/12` series AND `>= 75%` drop in every series | Monotonic in **12/12 (100%)** series; `min_drop = 69.33%` (`ExPost + MAJ`; 9/12 series `>= 77%`, `XOR` up to `98.07%`) | **REFUTED** (monotonicity 12/12; `MAJ` drops 69.3%–73.0%) |

---

## 4. Key Quantitative Tables

### 4.1 `Bilateral_Rulemaking` vs `Whistleblower_Oversight` (`eps = 0.05`)

| Rule | `r` | Bilateral `whole` | Bilateral `win_RP` | Bilateral `win_RPWC` | Whistleblower `whole` | Whistleblower `win_RP` | Whistleblower `win_RPWC` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `AND` | 0.50 | 0.0199 | 0.00 | 0.00 | 0.0241 | 0.07 | 0.00 |
| `AND` | 0.75 | 0.0144 | 0.00 | 0.00 | 0.0613 | 0.17 | 0.00 |
| `AND` | 1.00 | 0.0000 | 0.50 | 0.00 | 0.0642 | 0.20 | 0.00 |
| `MAJ` | 0.50 | 0.0190 | 0.50 | 0.00 | 0.0159 | 0.50 | 0.00 |
| `MAJ` | 0.75 | 0.0088 | 0.50 | 0.00 | 0.0258 | 0.50 | 0.00 |
| `MAJ` | 1.00 | 0.0000 | 0.63 | 0.00 | 0.0197 | 0.50 | 0.00 |
| `XOR` | 0.50 | 0.0582 | 0.00 | 0.00 | 0.0582 | 0.00 | 0.00 |
| `XOR` | 0.75 | 0.0313 | 0.00 | 0.00 | 0.3775 | 0.00 | 0.00 |
| `XOR` | 1.00 | 0.0000 | **1.00** | 0.00 | **1.5085** | 0.00 | **1.00** |

### 4.2 `Revolving_Door_Capture` at `r = 1.0` (`eps = 0.05`)

| Rule | `k = 0.00` (`whole` / `RPWC` / `RP`) | `k = 0.25` | `k = 0.50` | `k = 0.75` | `k = 1.00` |
|---|---|---|---|---|---|
| `AND` | 0.064 / 0.00 / 0.20 | 0.056 / 0.00 / 0.50 | 0.032 / 0.00 / 0.56 | 0.014 / 0.00 / 0.69 | 0.000 / 0.00 / **1.00** |
| `MAJ` | 0.020 / 0.00 / 0.50 | 0.014 / 0.00 / 0.50 | 0.009 / 0.00 / 0.63 | 0.004 / 0.00 / 0.88 | 0.000 / 0.00 / **1.00** |
| `XOR` | **1.508** / **1.00** / 0.00 | 0.424 / 0.50 / 0.00 | 0.159 / 0.00 / 0.00 | 0.074 / 0.00 / 0.00 | 0.000 / 0.00 / **1.00** |

---

## 5. Mandatory PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

| Issue ID | File & Lines | Finding |
|---|---|---|
| **`PYPHI-RC-01`** | `pyphi/new_big_phi/__init__.py:297-413` | **5,454 / 36,608 (14.90%)** `sia()` calls returned negative `sia.phi < -1e-12`; worst **`-2.208091` bits** (`Revolving_Door_Capture`, `AND`, `r=0.5, k=0.5, eps=0.02`, state `(0,1,1,1)`, `RPWC`). |
| **`PYPHI-RC-02`** | `pyphi/new_big_phi/__init__.py:369-405` | **80** exact `W <-> C` permutation symmetry breaks on `Phi <= 0` (worst **`0.784873` bits**: `0.0` vs `-0.784873` on `Bilateral_Rulemaking`, `AND`, `r=1.0`, `RP`, states `(1,0,1,0)` vs `(1,0,0,1)`); **0** breaks on `Phi > 0`. |
| **`PYPHI-RC-03`** | `pyphi/new_big_phi/__init__.py:369-370` | **3,895 / 36,608 (10.64%)** calls had `system_state` ties; in targeted audit of 110 tied subsystems, **4 / 110 (3.64%)** diverged across tied `(cause, effect)` pairs (max spread **`0.451025` bits**, `0` binary irreducibility flips). |
| **`PYPHI-RC-04`** | `pyphi/new_big_phi/__init__.py:578-582` | `maximal_complex()` silently dropped exact `{PW, PC}` ties on **3 / 3 (100%)** tied states and flipped the returned winner (`CP -> PW`) on **3 / 3 (100%)** under `W <-> C` node relabeling. |
| **`PYPHI-RC-05`** | `pyphi/network.py:58-75` | Default `cm = None` (all-ones CM) caused **1.60×–2.40×** wall-time slowdown on `ExPost_Transparency` sink graphs (`AND`: `2.40×`, `XOR`: `2.34×`, `MAJ`: `1.60×`). |
| **`PYPHI-RC-06`** | `pyphi/tpm.py:478-488` | Clean negative control: `ExplicitTPM.infer_cm()` produced **0** spurious edges and **0** missed edges across all 208 networks (linear blends of binary/half values with `0.125` grid avoided ULP drift). |

---

## 6. Artifacts & Reproducibility

- Script: `org_frontier/studies/regulatory_sandbox_compliance_trap_n4/run.py`
- Quick CI verification (~38s): `python org_frontier/studies/regulatory_sandbox_compliance_trap_n4/run.py --quick`
- Results: `results/summary.json`, `results/pyphi_audit.json`, `results/main_enforcement_sweep.csv`, `results/capture_grid.csv`, `results/noise_sweep.csv`
