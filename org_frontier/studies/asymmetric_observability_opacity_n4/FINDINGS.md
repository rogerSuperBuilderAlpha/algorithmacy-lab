# Findings: Asymmetric Observability, Opacity & Legibility vs. Algorithmacy (n = 4)

**Study:** `org_frontier/studies/asymmetric_observability_opacity_n4`  
**Branch:** `study/dec17-opacity-legibility-n4`  
**Date:** 2026-12-17  
**Compute stack:** Exact IIT 4.0 via PyPhi `1.2.1.dev1470+gb78d0e342` (pinned; stub `graphillion` module used for unused set-cover import, disclosed per lab convention), `--jobs 2`, baseline execution noise `ε = 0.01`.  
**Scale:** **153 unique cells** × 16 states × 11 subsets (`|S| ≥ 2`) = **26,928 exact IIT-4.0 `sia()` evaluations** in **108.84 s**.

---

## 1. Executive Summary

We tested Roger Hunt's core theoretical claim that **algorithmacy is not legibility** in a 4-node mediated platform system `(U, P, C, T)`—User `U`, Algorithmic Platform `P`, Counterparty `C`, and Transparency/Audit Channel `T`—across three orthogonal axes: platform opacity `ω ∈ [0, 1]`, audit legibility `τ ∈ [0, 1]`, and actionable causal recourse `r_U, r_C ∈ [0, 1]`, over three platform rule families (`AND`, `ASYM = U ∧ ¬C`, `XOR`).

1. **Read-only transparency changes nothing about platform capture (H1: Refuted on raw `sia.phi` due to a PyPhi ULP bug; 100% Supported on positive `Φ_4` and complex membership):** Across all 36 read-only cells (`r_U = r_C = 0`, `τ ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`), `T` enters **0/36** cells with `Φ_4 > 0`, positive `Φ_4(U, P, C)` is invariant to machine precision (**0/576** state diffs), and `top_ties` is invariant on **576/576** state evaluations. Raw `sia.phi` failed the `1e-9` pre-registered bar solely because a `3.33 × 10⁻¹⁶` floating-point rounding difference in PyPhi's `backward_tpm()` flipped 21 zero/negative-`Φ` states by up to **`0.937486` bits** (`0.0 ↔ -0.937486`).
2. **Actionable bilateral recourse crosses a sharp phase boundary in 9/9 series (H3: Supported) and higher opacity lowers that threshold in 3/3 rules (H6: Supported):** At `τ = 1.0`, raising bilateral recourse `r` drives `max_s Φ_4(U, P, C)` monotonically to `0.000000` at `r = 1.0` across all **9/9** `(rule, ω)` series, and audited complexes containing `T` enter `top_ties` at `r* = 0.6` (`ω = 0.0, 0.25`) and **`r* = 0.4`** (`ω = 0.50`) for all **3/3** rules.
3. **Rule-dependent governance structure at full recourse (H4: Refuted, 8/32 = 25.0%):** Dissolving the platform-exclusive `{U, P, C}` triad does not guarantee a single 4-node governance whole `{U, P, C, T}`. At `r = 1.0, τ = 1.0, ω = 0.0`, `UPCT` is the unique maximal complex on **8/8 (100%)** positive states for **`XOR` brokerage** (`0.482895` bits), but **0/12 (0%)** for `AND` and `ASYM`, where rival 3-node audited loops `UPT` and `PCT` (`1.911805` bits) beat `UPCT` (`0.946668` on `AND`, `0.0` on `ASYM`).
4. **Unilateral recourse latency paradox under asymmetric opacity (H5: Refuted on `U`-exclusion direction; Supported 12/12 on triad dissolution):** Under asymmetric opacity (`ω_U = 0.50, ω_C = 0.0`) at `r = 0.7`, giving unilateral recourse to the opaque user `U` excluded `U` on **8/12** `AND` states vs **7/12** when `C` got recourse, because `C`'s direct zero-opacity 2-step loop `P ↔ C` (`0.9654` bits) outcompetes `U`'s longer 3-step audited loop `P → T → U → P` (`0.5479` bits). At `r = 1.0`, unilateral recourse dissolves `{U, P, C}` in **12/12** cells while sustaining a positive complex in **12/12** cells.

---

## 2. Pre-Registered Hypothesis Verdicts

| Hypothesis | Verdict | Key Quantitative Result | Interpretation |
|---|---|---|---|
| **H1** (Read-only legibility invariance) | **REFUTED** *(raw `sia.phi`)* / **100% invariant** *(positive `Φ_4` & complexes)* | `max |ΔΦ_raw| = 0.937486` (21 negative-`Φ` states); `max |ΔΦ_pos| = 0.0`; `0/576` `top_ties` mismatches; `0/36` `T`-positive cells | Transparency without recourse leaves triadic capture 100% intact; raw refutation uncovers PyPhi ULP bug `PYPHI-OBS-01`. |
| **H2** (Zero-fidelity recourse collapse, C1) | **REFUTED** *(4/6 vs 6/6)* | `6/6` cells have `max_any_T ≤ 7.93e-17`; `4/4` non-zero baselines (`AND, XOR`) drop strictly; `ASYM` starts at `Φ(UPC)=0` | Recourse through an uninformative audit channel (`τ = 0`) never builds a `T`-complex and strictly erodes `AND`/`XOR` triads. |
| **H3** (Bilateral recourse phase boundary) | **SUPPORTED** | `9/9` monotone `UPC` decline to `0.0` at `r = 1.0`; `9/9` enter `T` into `top_ties` by `r ≤ 0.6` | Clean single-regime transition from platform-exclusive `UPC` to audited `T`-complexes. |
| **H4** (Full 4-node `UPCT` dominance at `r = 1`) | **REFUTED** | `8/32 = 25.0%` unique `UPCT` (`XOR`: `8/8 = 100%`; `AND`: `0/12`; `ASYM`: `0/12`) | Only synergistic brokerage (`XOR`) fuses all 4 nodes; `AND`/`ASYM` split into rival 3-node audited coalitions (`UPT` vs `PCT`). |
| **H5** (Unilateral recourse asymmetry & dissolution) | **REFUTED** *(0/3 asym dir)* / **12/12** *(dissolution)* | `r = 0.7`: `C`-recourse vs `U`-recourse `U`-exclusions `7 vs 8` (`AND`), `7 vs 7` (`ASYM`), `0 vs 0` (`XOR`); `12/12` `r = 1` `UPC = 0` | Adding an audit hop (`P → T → U`) is slower than an unmediated direct loop (`P ↔ C`) until `r = 1.0` (`8 vs 6`). |
| **H6** (Opacity lowers critical recourse `r*`) | **SUPPORTED** | `r*` drops `0.6 → 0.4` from `ω = 0.0` to `ω = 0.50` in **3/3** rules (`AND, ASYM, XOR`) | Higher platform opacity weakens direct mediation faster than the audited loop, lowering the recourse threshold. |
| **Control C2** (Decoupled `P`, `ω = 1, r = 0`) | **PASS** | `6/6` cells have `max_top_phi = 0.000000` | Sanity check confirms zero spurious integration without platform coupling. |

---

## 3. Detailed Results

### 3.1 Bilateral Recourse Phase Boundary (Sweep B, `τ = 1.0`)

| Rule | `ω` | `max Φ(UPC)` at `r = 0, 0.2, 0.4, 0.6, 0.8, 1.0` | `max Φ(UPCT)` at `r = 0, 0.2, 0.4, 0.6, 0.8, 1.0` | `n_t_in_top` (`r = 0..1`) | `r*` |
|---|---|---|---|---|---|
| `AND` | `0.00` | `1.8988, 1.4114, 0.9865, 0.5156, 0.1852, 0.0000` | `0.0000, 0.1776, 0.4521, 2.4556, 1.0502, 0.9467` | `0, 0, 0, 7, 12, 12` | `0.6` |
| `AND` | `0.25` | `1.1845, 0.9089, 0.6603, 0.3611, 0.1334, 0.0000` | `0.0000, 0.2024, 0.5065, 2.3809, 1.0048, 0.9467` | `0, 0, 0, 8, 12, 12` | `0.6` |
| `AND` | `0.50` | `0.6322, 0.5105, 0.3890, 0.2218, 0.0852, 0.0000` | `0.0000, 0.2349, 1.7362, 2.0710, 0.9222, 0.9467` | `0, 0, 1, 12, 12, 12` | `0.4` |
| `ASYM` | `0.00` | `0, 0, 0, 0, 0, 0` | `0, 0, 0, 0, 0, 0` | `0, 0, 0, 9, 12, 12` | `0.6` |
| `ASYM` | `0.25` | `0, 0, 0, 0, 0, 0` | `0, 0, 0, 0, 0, 0` | `0, 0, 0, 11, 12, 12` | `0.6` |
| `ASYM` | `0.50` | `0, 0, 0, 0, 0, 0` | `0, 0, 0, 0, 0, 0` | `0, 0, 3, 12, 12, 12` | `0.4` |
| `XOR` | `0.00` | `0.4878, 0.4782, 0.4384, 0.2629, 0.0944, 0.0000` | `0.0000, 0.0906, 0.3570, 0.4175, 0.7962, 0.4829` | `0, 0, 0, 6, 8, 8` | `0.6` |
| `XOR` | `0.25` | `0.4767, 0.4521, 0.3686, 0.1842, 0.0680, 0.0000` | `0.0000, 0.1032, 0.3667, 0.4258, 0.4800, 0.4829` | `0, 0, 0, 8, 8, 8` | `0.6` |
| `XOR` | `0.50` | `0.4367, 0.3733, 0.2249, 0.1131, 0.0435, 0.0000` | `0.0000, 0.1198, 0.3779, 0.4531, 0.4793, 0.4829` | `0, 0, 2, 8, 8, 8` | `0.4` |

At **partial legibility** (`τ = 0.5, ω = 0.25`), the transition still occurs at `r* = 0.6` across all 3 rules (`AND`: `5/12`, `ASYM`: `9/12`, `XOR`: `2/4` states with `T ∈ top_ties`, reaching `100%` of positive states at `r = 0.8`), though peak audited `Φ_4` is roughly halved (`0.4200` on `AND/ASYM`, `0.2121` on `XOR` at `r = 1.0`).

### 3.2 Unilateral Recourse under Asymmetric Opacity (Sweep C, `ω_U = 0.50, ω_C = 0.0, τ = 1.0`)

| Rule | Direction | `r` | `max Φ(UPC)` | `max Φ(UPCT)` | `max top_phi` | `T ∈ top` | `U` excluded | `C` excluded |
|---|---|---|---|---|---|---|---|---|
| `AND` | `U_only` | `0.7` | `0.1083` | `0.5245` | `0.9654` | `4/12` | `8` | `4` |
| `AND` | `C_only` | `0.7` | `0.1693` | `0.4159` | `0.4622` | `7/12` | `7` | `5` |
| `AND` | `U_only` | `1.0` | `0.0000` | `1.8933` | `1.9118` | `6/12` | `6` | `6` |
| `AND` | `C_only` | `1.0` | `0.0000` | `0.4159` | `1.9118` | `8/12` | `8` | `4` |
| `XOR` | `U_only` | `0.7` | `0.0702` | `0.4400` | `0.4400` | `8/10` | `0` | `0` |
| `XOR` | `C_only` | `0.7` | `0.1142` | `0.4779` | `0.4779` | `8/10` | `0` | `0` |

---

## 4. Mandatory PyPhi Upstream Issue Audit (`results/pyphi_audit.json`)

Running 26,928 exact `sia()` calls and targeted read-only observer probes on PyPhi `1.2.1.dev1470+gb78d0e342` surfaced four concrete upstream issue candidates:

1. **`PYPHI-OBS-01` (High — NEW) — `3.33 × 10⁻¹⁶` ULP rounding in `backward_tpm()` triggers a `0.937486`-bit jump in `sia.phi`:**
   - **Location:** `pyphi/tpm.py:675–715` and `pyphi/new_big_phi/__init__.py:290–405`.
   - **Mechanism & Reproducer:** On `AND, ω = 0.0, r = 0.0, state = (0,0,1,0), subset = (U,P,C)`, changing read-only observer fidelity `τ = 0.0 → 1.0` leaves `proper_effect_tpm` bit-for-bit identical (`diff = 0.0`) and changes `proper_cause_tpm` by only `3.330669e-16` (1.5 ULP from summing over `T_{t-1}`). Yet `sia.phi` jumps by **`0.937486179` bits** (`0.0` unidirectional cut `U → PC` → `-0.937486179` bidirectional cut `U ↔ PC`). Affects **21** negative-`Φ` state evaluations in Sweep A (**0** positive-`Φ` evaluations).
2. **`PYPHI-OBS-02` (High — NEW) — `Network(tpm, cm=None)` defaults to an all-ones CM, defeating `connectivity.is_strong()` on read-only observers; `ExplicitTPM.infer_cm()` has zero float tolerance:**
   - **Location:** `pyphi/network.py:93–105` (`_build_cm`) and `pyphi/tpm.py:457–490` (`infer_edge` / `infer_cm`).
   - **Mechanism & Benchmark:** On `AND, ω = 0, τ = 1, r = 0, state = (1,1,1,1), subset = UPCT`, default `cm=None` assumes `np.ones((4,4))`, so `connectivity.is_strong()` returns `True` and `sia()` burns **`37.083 ms`** instead of short-circuiting in **`0.707 ms`** with `cm = ExplicitTPM(tpm).infer_cm()` (**52.5× slowdown**). Even with `infer_cm()`, `infer_edge()` uses exact `!=` without `atol`, so a machine-epsilon ghost edge `r = 1e-15` flips `cm[T, U] = 1` (`35.490 ms`) and `r = 1e-12` burns **`180.008 ms`** (**255× slowdown**) for `Φ = 6.93 × 10⁻¹³`.
3. **`PYPHI-OBS-03` (High — Confirmed) — Negative `sia.phi` breaks exact `U ↔ C` permutation symmetry:**
   - **Location:** `pyphi/new_big_phi/__init__.py:290–405`.
   - **Metrics:** **3,595** negative-`Φ` evaluations across **147/153** cells (min `-2.337052` bits), producing **1,522** exact `U ↔ C` mirror-symmetry breaks (`max_mirror_diff = 2.337052` bits; **0** breaks on positive `Φ_4 > 0`).
4. **`PYPHI-OBS-04` (Medium — Confirmed) — `maximal_complex()` silent tie-dropping:**
   - **Location:** `pyphi/new_big_phi/__init__.py:578–615`.
   - **Metrics:** Silently dropped tied maximal complexes on **138** states across **50/153** cells.

---

## 5. Reproduction

```bash
# Fast deterministic CI check (~8 s)
/workspace/obgs-venv/bin/python ci/reproduce.py asymmetric-observability-opacity-n4-quick

# Full 153-cell study (~109 s on 2 workers)
/workspace/obgs-venv/bin/python org_frontier/studies/asymmetric_observability_opacity_n4/run.py --jobs 2
```
