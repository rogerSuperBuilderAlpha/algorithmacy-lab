# SIA Precision Discontinuity Map (PyPhi 4.0) — Findings

**Study:** `org_frontier/studies/sia_precision_discontinuity_map/`  
**Follow-up to:** `org_frontier/studies/iit3_vs_iit4_stochastic_mc/` (PR #1574)  
**Environment:** PyPhi `1.2.1.dev1470+gb78d0e342` (Python 3.13, `/workspace/obgs-venv/bin/python`, one-file `graphillion` stub disclosed)  
**Runtime:** `602.73 s` total (`325.59 s` Panel A + `266.85 s` Panel B, `--jobs 2`)

## Executive Summary

Sweeping `pyphi.config.PRECISION ∈ {4, 6, 8, 10, 12, 15}` and infinitesimal uniform execution noise `ε ∈ {0.0, 1e-9, 1e-6, 1e-4, 1e-2}` across **all 112 three-node Boolean wiring orbits (4,096 forms)** and **40 stratified four-node networks** reveals that PyPhi 4.0's `sia_minimization_key = (sia.normalized_phi, -sia.phi)` (`pyphi/new_big_phi/__init__.py:291-295`) induces `PRECISION`-dependent jump discontinuities (`> 0.05` bits) on **71 / 112 three-node orbits (2,936 / 4,096 forms = 71.7%)** and **21 / 40 four-node forms (52.5%)**, flipping maximal-complex identity or cardinality on **28 / 112 three-node orbits (1,248 / 4,096 forms = 30.5%)**.

Every single one of the **214 unique 3-node jumping `(orbit, state, subsystem)` triples (214/214 = 100.0%)** arises from a bidirectional vs unidirectional cut tying at `normalized_phi = 1.0` at `ε = 0`, splitting cleanly with **zero exceptions** into two exact power-law scaling classes: **70 / 214 (32.7%) quadratic `O(ε²)`** (`β ∈ [1.8, 2.2]`) and **144 / 214 (67.3%) linear `O(ε)`** (`β ∈ [0.8, 1.2]`). In `n = 4`, the bug extends beyond 2-node dyads: **4 `random_sc_3in` forms** exhibit 3-node (`sub_size = 3`) jumps, including a `PRECISION`-induced sign flip into negative `Φ` (`0.0 → -0.053655`) driven by `shortcircuit_func=utils.is_falsy`.

A clean two-pass, `config.PRECISION`-decoupled MIP selector (`select_mip_sia(tol=1e-12)` with `shortcircuit_func=lambda _: False`, exported in `results/upstream_patch_preview.diff`) eliminates **100%** of `PRECISION`-dependent jumps (**0 / 112** 3-node orbits, **0 / 40** `n = 4` forms), preserves positive interior controls to **`0.00e+00`** bits, and eliminates **739 / 739** reversed-partition-order mismatches (`660` in 3-node + `79` in `n = 4`).

## Hypothesis & Control Verdicts

| ID | Pre-registered claim | Empirical result | Verdict |
|---|---|---|---|
| **H1** | ≥ 7 orbits (including all 7 PR #1574 tied-MC orbits) and ≥ 15% (≥ 615/4,096) of 3-node forms jump `> 0.05` bits across `PRECISION` | **71 / 112 orbits** (**2,936 / 4,096 forms = 71.7%**, 484 jump events; all 7 tied-MC orbits jump) | **SUPPORTED** |
| **H2** | ≥ 7 orbits (≥ 240 forms) flip MC at `ε ∈ {1e-9, 1e-6, 1e-4}`, AND all 7 PR #1574 tied-MC orbits flip `P=6` non-strict → `P=12` strict-whole at `ε = 1e-6` | **28 / 112 orbits (1,248 forms = 30.5%)** flip MC at infinitesimal `ε`, but at `ε = 1e-6` only **2 / 7** tied-MC orbits (`53, 99`) flip `P=6 → P=12` strict-whole (`59, 86` flip MC identity without strict-whole; `103, 107, 108` are already strict-whole at `P=6`) | **REFUTED** (on strict 7/7 sub-clause; prevalence 5.2× higher than 240) |
| **H3** | ≥ 90% of 3-node jumping triples are bi/uni `normalized_phi = 1.0` ties with quadratic `O(ε²)` slope `β ∈ [1.8, 2.2]` | **214 / 214 (100.0%)** are bi/uni `norm_phi = 1.0` ties, but they split cleanly into **70 / 214 (32.7%) quadratic `O(ε²)`** (anchor `code=307`: `β = 1.9967`) and **144 / 214 (67.3%) linear `O(ε)`** (`β ∈ [0.8, 1.2]`) | **REFUTED** (bimodal `O(ε)` / `O(ε²)` law discovered) |
| **H4** | ≥ 25% (≥ 10/40) of `n = 4` forms jump, AND ≥ 1 form jumps `> 1.05` bits or on a 3-/4-node subsystem | **21 / 40 forms (52.5%)** jump across all 4 families; **4 `random_sc_3in` forms** (`n4_rand3in_04, 06, 09, 10`) jump on 3-node subsystems (`sub_size = 3`) | **SUPPORTED** |
| **H5** | At `ε = 0.0`, `PRECISION` produces 0 jumps `> 0.05` bits across all 112 3-node orbits and 40 `n = 4` forms | **0 / 112** 3-node orbits and **0 / 40** `n = 4` forms jump at `ε = 0.0` | **SUPPORTED** |
| **H6** | Two-pass `select_mip_sia(tol=1e-12)` reduces jumps to 0/112 and 0/40, preserves positive interior controls (`< 1e-9`), and eliminates partition-order mismatches | **0 / 112** 3-node jumps, **0 / 40** `n = 4` jumps, positive interior max diff = **`0.00e+00`**, order mismatches reduced from **739 → 0**, live patched spread = **`0.0`** | **SUPPORTED** |
| **C1** | Anchor `code=307, ε=1e-6, state=(0,0,1), sub=(0,2)`: `P=6 → 1.999993`, `P=12 → 0.999997` | Exact match: `P ∈ {4,6,8,10} → 1.999993115`, `P ∈ {12,15} → 0.999996557` (spread `0.999996557` bits) | **PASS** |
| **C2** | Deterministic `ε = 0.0, P = 12` baseline matches PR #1571 / PR #1574 on 10 anchor orbits | 10 / 10 anchor orbits match `whole_max_phi` (`< 1e-6`) and `mc_strict_whole` identically | **PASS** |
| **C3** | Interior controls: Orbit `106` (`code=869`) and Orbit `40` (`code=278`) show 0 jumps | Orbit `106` has **0 jumps**; Orbit `40` unexpectedly jumps by `1.0` bit on its 2-node sub-dyad `(0,1)` at `state=(1,1,0), ε=1e-9` with linear slope `β = 0.9972` | **PARTIAL FAIL** (unexpected linear-scaling sub-dyad discovery) |

## Detailed Empirical Results

### 1. Panel A — Complete 3-Node Census (112 Orbits = 4,096 Forms)
- **Jump prevalence:** **71 / 112 orbits** (**2,936 / 4,096 forms = 71.7%**) exhibit at least one `PRECISION`-dependent `sia.phi` jump `> 0.05` bits across `ε ∈ {1e-9, 1e-6, 1e-4, 1e-2}`.
- **Jump event breakdown (484 total events):**
  - By subsystem size: **484 / 484 (100%)** on 2-node sub-dyads (`sub_size = 2`).
  - By noise level: `ε = 0.0`: **0**; `ε = 1e-9`: **144**; `ε = 1e-6`: **214**; `ε = 1e-4`: **110**; `ε = 1e-2`: **16**.
  - Maximum jump magnitude: **1.000000 bits**.
- **Maximal-complex flips:** **28 / 112 orbits (1,248 / 4,096 forms = 30.5%)** change maximal-complex winner set or cardinality across `PRECISION ∈ {4, 6, 8, 10, 12, 15}` at infinitesimal noise `ε ∈ {1e-9, 1e-6, 1e-4}`.
- **PR #1574 tied-MC orbits at `ε = 1e-6`:**
  - `53 (307, size=24)` and `99 (460, size=24)`: flip from `P=6` non-strict (`sizes=[2]`) to `P=12` strict 3-node (`sizes=[3]`).
  - `59 (313, size=48)` and `86 (364, size=48)`: flip MC winner identity across `PRECISION` at `ε ∈ {1e-6, 1e-4, 1e-2}` while another 2-node dyad retains peak `Φ`.
  - `103 (854, size=48)`, `107 (870, size=24)`, and `108 (873, size=24)`: jump on 2-node sub-dyads, while their 3-node triad already wins strictly at `P=6` at `ε = 1e-6`.

### 2. Mechanism & Scaling Law (H3)
Across all **214 unique jumping `(orbit, state, subsystem)` triples** in 3-node networks (166 reachable at `ε = 0.0`, 48 reachable only at `ε > 0.0`):
- **214 / 214 (100.0%)** involve a bidirectional 2-edge cut (`norm = 0.5, phi ≈ 2.0`) and a unidirectional 1-edge cut (`norm = 1.0, phi ≈ 1.0`) tying at `normalized_phi = 1.0` in the `ε → 0` limit.
- **Exact dichotomous power-law separation** `|Δ normalized_phi(ε)| ~ C · ε^β`:
  - **Quadratic `O(ε²)` regime — 70 / 214 triples (32.7%):** `β ∈ [1.8, 2.2]`. Anchor `code=307, state=(0,0,1), sub=(0,2)`: `Δ(1e-6) = 1.4425e-12`, `Δ(1e-4) = 1.4423e-8`, `Δ(1e-2) = 1.3990e-4`, `β = 1.9967`. Jump threshold falls at `PRECISION ≈ 2 · (-log10 ε)` (hence between `P=10` and `P=12` at `ε = 1e-6`).
  - **Linear `O(ε)` regime — 144 / 214 triples (67.3%):** `β ∈ [0.8, 1.2]`. Example: Orbit `40` (`code=278, state=(1,1,0), sub=(0,1)`), `β = 0.9972`. Jump threshold falls at `PRECISION ≈ -log10 ε` (hence already between `P=8` and `P=10` at `ε = 1e-9`!).
  - **0 / 214 triples** fall outside `[0.8, 1.2] ∪ [1.8, 2.2]`.

### 3. Panel B — Stratified `n = 4` Networks (40 Forms)
- **Overall prevalence:** **21 / 40 forms (52.5%)** jump across all four families:
  - `coupled_dyads_rings`: **3 / 10** (`n4_coupled_copy_dyads_or`, `n4_dyad_plus_chain`, `n4_bidir_pair_bridge`)
  - `hub_quorum_threshold`: **6 / 10** (`n4_hub_and_copy`, `n4_hub_or_copy`, `n4_hub_w211_q2`, `n4_hub_w211_q3`, `n4_hub_and_xor_mix`, `n4_two_hub_quorum`)
  - `random_sc_2in`: **5 / 10** (`n4_rand2in_01, 06, 08, 09, 10`)
  - `random_sc_3in`: **7 / 10** (`n4_rand3in_02, 04, 06, 07, 08, 09, 10`)
- **Beyond-dyad (`sub_size = 3`) jumps (4 forms, all `random_sc_3in`):**
  - `n4_rand3in_04` (`sub=(1,2,3), state=1000, ε=1e-6`): `0.830072` (`P=4..10`) → `0.415036` (`P=12..15`), spread `0.415036` bits.
  - `n4_rand3in_06` (`sub=(0,1,3), state=1000, ε=1e-9`): `0.830075` (`P=4..8`) → `0.415037` (`P=10..15`), spread `0.415038` bits.
  - `n4_rand3in_09` (`sub=(0,1,3), state=1010, ε=1e-9`): `0.415037` (`P=4..8`) → `0.207519` (`P=10..15`), spread `0.207519` bits.
  - `n4_rand3in_10` (`sub=(1,2,3), state=1000, ε=1e-9`): `0.0` (`P=4..8`) → `-0.053655` (`P=10..15`), a `PRECISION`-induced **sign flip into negative `Φ`** caused by `shortcircuit_func=utils.is_falsy`.

### 4. Panel C — Tolerance-Aware Patch Verification
Testing `select_mip_sia(tol=1e-12)` + `shortcircuit_func=lambda _: False` (`results/upstream_patch_preview.diff`):
- **Jump elimination:** `71 / 112 → 0 / 112` 3-node orbits; `21 / 40 → 0 / 40` `n = 4` forms.
- **Interior control preservation:** Max difference vs unpatched `P=12` on all non-jumping positive-`Φ` cases is **`0.00e+00`** in both 3-node and `n = 4`.
- **Partition-order invariance:** Reversed partition iteration mismatches drop from **739** (`660` in 3-node + `79` in `n = 4`) to **0**.
- **Live end-to-end verification:** Across 15 jumping orbits, live `new_big_phi.sia` matches single-pass replay within `3.91e-10` bits and exhibits `0.0` spread across `PRECISION ∈ {4..15}` when monkeypatched.
- **Tolerance sensitivity on anchor `code=307`:** `tol ∈ {0.0, 1e-15, 1e-12}` all preserve `phi = 2.0` at `ε = 0.0`, resolve cleanly to `0.999997` at `ε = 1e-6`, and exhibit `0.0` spread across all `PRECISION`. Setting `tol = 1e-9` keeps `1.999993` at `ε = 1e-6` and transitions between `ε = 1e-6` and `1e-4`, still with `0.0` spread across `PRECISION`.

## PyPhi 4.0 Upstream Issue Audit (`results/pyphi_audit.json`)

1. **`PYPHI4-PREC-1` (High — numerical discontinuity & `PRECISION` sensitivity):** `pyphi/new_big_phi/__init__.py:291-295, 397-408`. `sia_minimization_key = (sia.normalized_phi, -sia.phi)` couples MIP selection to `config.PRECISION` via `PyPhiFloat.__eq__`, causing 1.0-bit jumps on 71.7% of 3-node forms and 52.5% of `n = 4` forms. **Fix:** `results/upstream_patch_preview.diff`; **Reproducer:** `results/test_sia_precision_reproducer.py`.
2. **`PYPHI4-PREC-2` (Medium — non-transitive comparison & unary type stripping):** `pyphi/data_structures/pyphi_float.py:13-30` & `pyphi/new_big_phi/__init__.py:295, 397-408`. Single-pass min over `PyPhiFloat` tuples is non-transitive (order-dependent), and unary `-sia.phi` returns a plain `float`. **Empirical impact:** 739 reversed-order mismatches across Panels A & B (0 after two-pass `select_mip_sia`).
3. **`PYPHI4-PREC-3` (Medium — `shortcircuit_func=utils.is_falsy` `PRECISION` coupling & negative-`Φ` order dependence):** `pyphi/new_big_phi/__init__.py:390`. Short-circuiting via `utils.is_falsy` invokes `utils.is_positive(sia.phi)` (which depends on `config.PRECISION`) and stops at the first `phi <= 0` partition, directly producing both the `n4_rand3in_10` sign flip (`0.0 → -0.053655`) and the 739 partition-order mismatches.
4. **`PYPHI4-PREC-4` (Medium — `config.override` performance bottleneck):** `pyphi/conf.py:295-330`. 100 empty `with pyphi.config.override(PRECISION=6): pass` calls take **8.69 s** (~87 ms/call), `> 1,000,000×` slower than direct `config.PRECISION` assignment (20,000 assignments in `0.000 s`).
