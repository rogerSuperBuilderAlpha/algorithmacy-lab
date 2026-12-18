# Findings: Algorithmic Price Collusion & Tacit Coordination (n = 4)

- **Study:** `algorithmic_collusion_pricing_n4`
- **Date:** 2026-12-18
- **Branch:** `study/dec18-algo-collusion-n4`
- **Engine:** Exact IIT 4.0 via PyPhi 4.0 (commit `b78d0e342`, `PRECISION = 13`, stub `graphillion` module—not used by exact IIT 4.0 `sia()`)
- **Scale:** **196 systems** × 16 states × 11 non-trivial subsets (`|S| >= 2`) = **34,496 exact `sia` calls** in **241.2s** (`--jobs 2`).

## Executive Summary

All six pre-registered hypotheses (**H1–H6: REFUTED**) were overturned by a single, unified structural mechanism—**spoke-capture and hub-dilution**—plus a **Critical PyPhi 4.0 upstream bug** caught by Control **C2**:

1. **Symmetric shared-hub pricing (`Shared_Hub_RealPage`) splits into firm–algorithm dyads rather than a tight 3-node cartel—yet still excludes Consumer `D` 100% at full compliance.** At `c = 1.0, ε = 0.05`, `Bilateral_TitForTat` (`F1 ↔ F2`) reaches `1.864816` bits on 16 / 16 states, whereas `Shared_Hub_RealPage`'s 3-node `{F1, F2, A}` triad reaches only `0.078230` bits (`e = 0.0`) to `0.108167` bits (`e = 1.0`)—`0.042×` of bilateral tit-for-tat—and wins **0 / 12** positive states. Instead, the winning maximal complexes are the two separate firm–algorithm spokes **`{F1, A}` and `{F2, A}`** (`0.2668`–`0.2731` bits), because identical hub-following makes `F1` and `F2` redundant copies of `A`. Crucially, Consumer `D` is excluded on **100% of positive states (`d_in_ties = 0.0000`) across all 11 elasticity levels `e ∈ [0, 1]` and all 4 noise levels `ε ∈ [0.02, 0.30]`** once compliance reaches `c = 1.0`.
2. **Consumer pushback `e` DOES work at partial compliance (`c = 0.25–0.50`), but collapses once firms fully delegate to the hub (`c = 1.0`).** At `c = 0.50`, raising consumer elasticity `e` from `0.0` to `1.0` lifts Consumer `D` inclusion in maximal complexes from `0.00` to `0.88` (crossing 50% at `e* = 0.75`). At `c = 1.0`, `D` inclusion drops to `0.00` everywhere and the 4-node market `{F1, F2, A, D}` has `Φ_4 = 0.000000` for every `e ∈ [0, 1]`.
3. **Asymmetric adoption (`F1 → F2 → A → F1`) forms a 2.18× stronger `{F1, F2, A}` cartel triad than symmetric shared-hub adoption.** Across `c >= 0.50, ε = 0.05`, `Asymmetric_Adoption` averages `0.273765` bits on `{F1, F2, A}` vs `0.125691` bits for `Shared_Hub_RealPage` (`2.178×`), reaching `0.3481` bits at `c = 1.0` and winning **6 / 12 (50.0%)** positive states as the unique maximal complex across every `e ∈ [0, 1]`. A directed firm-follower cycle resists partitioning far better than symmetric hub spokes.
4. **Banning a shared vendor while allowing independent price-scraping algorithms (`Two_Independent_Algos`) yields HIGHER peak 4-node integration (`1.666193` bits).** Across the 12 matched `(c, e)` cells (`c >= 0.50, e <= 0.50`), `Two_Independent_Algos`'s 4-node loop `{F1, F2, A1, A2}` beats `Shared_Hub_RealPage`'s `{F1, F2, A}` on **11 / 12** cells (reaching `1.666193` bits at `c = 1.0, e = 0.0`, **21.3×** higher than the shared hub's `0.078230` bits), even though individual firm–algorithm dyads `{F1, A1}` and `{F2, A2}` still win **87.5%** (14 / 16) of states at `c = 1.0, e = 0.50`.
5. **Control C2 exposed a Critical PyPhi 4.0 symmetry-breaking bug (`PYPHI-COL-06`):** On `Two_Independent_Algos (c = 0.0, e = 1.0, ε = 0.05)`, swapping symmetric firms `(F1, A1) <-> (F2, A2)` leaves the TPM bit-for-bit identical (`max_tpm_sym_err = 0.0`), yet PyPhi flips `sia(sub=(0,1)).phi` from **`+0.408019` (irreducible)** on state `(1,0,0,0)` to **`-0.413267` (reducible, clamped `0.0`)** on the exact symmetry-equivalent state `(0,1,0,0)`.

## Controls Summary

| Control | Status | Key Diagnostics |
| :--- | :--- | :--- |
| **C1** (`Independent` baseline & decoupled hub) | **PASS** | `Independent (e=0.0)` max `Φ_4 = 0.000000`; all subsets containing `A` across all `Independent` cells have max `Φ_4 = 0.000000`. |
| **C2** (Exact `F1 <-> F2` symmetry on positive `Φ_4`) | **FAIL (PyPhi bug `PYPHI-COL-06`)** | Checked 30 symmetric cells; `max_tpm_sym_err = 0.0` (exact TPM symmetry), yet `max_pos_phi_diff = 0.408019` bits on `Two_Independent_Algos (c=0, e=1)` due to PyPhi's arbitrary first-tied `system_state` pick. All other 29 cells had `max_pos_phi_diff <= 1.33e-15`. |
| **C3** (TPM validity & conditional independence) | **PASS** | All probabilities in `[0.02, 0.98]`; state-by-state row-sum max error `2.22e-16`. |

## Pre-Registered Hypothesis Verdicts

| ID | Verdict | Pre-Registered Bar | Observed Result |
| :--- | :--- | :--- | :--- |
| **H1** | **REFUTED** | `Shared_Hub` `{F1,F2,A}` `>= 1.25×` `Bilateral_TFT` `{F1,F2}` at `c=1, e∈{0,0.25}` AND `>=50%` unique cartel states at `e=0`. | `Shared_Hub` `0.078230` (`e=0`) and `0.102652` (`e=0.25`) vs `Bilateral_TFT` `1.864816` (**`0.042×`** and **`0.055×`**); `{F1,F2,A}` unique on **0.0%** of states (`{F1,A}` / `{F2,A}` win instead; `D` still excluded `0.0%`). |
| **H2** | **REFUTED** | Monotonic decline (`ρ <= -0.75`) of `{F1,F2,A}` share across `e ∈ [0,1]` at `c=1` AND `e* ∈ (0,1]` where `D >= 50%`. | At `c=1.0`, `{F1,F2,A}` share is `0.0%` and `D` inclusion is **`0.0%`** for all 11 `e` values (`ρ = 0.0`, `e* = None`); `{F1,F2,A}` `max Φ_4` rises slightly from `0.078230` to `0.108167`. (Consumer pushback `e* = 0.75` only appears at partial compliance `c = 0.50`.) |
| **H3** | **REFUTED** | Monotonic rise (`ρ >= 0.90`) of `{F1,F2,A}` `max Φ_4` with `c` at `e=0.50` AND `>=50%` dominance at `c >= 0.75`. | Non-monotonic hump (`ρ = -0.0286`): `0.0000 → 0.2075 (c=0.25) → 0.2193 (c=0.50) → 0.1114 (c=0.75) → 0.0858 (c=0.90) → 0.1061 (c=1.0)`; never reaches `50%` dominance (peaks at `12.5%` at `c = 0.25`). |
| **H4** | **REFUTED** | `Asymmetric_Adoption` mean `{F1,F2,A}` `<= 0.85×` `Shared_Hub` for `c >= 0.50` AND breaks at lower `e*`. | **Reversed by `2.18×`:** `Asymmetric_Adoption` averages `0.273765` vs `0.125691` (`2.178×`), reaches `0.3481` at `c=1.0`, and holds **50.0% (6 / 12)** unique `{F1,F2,A}` dominance across all `e ∈ [0, 1]` (`e*_asym = None`). |
| **H5** | **REFUTED** | `Two_Independent_Algos` 4-node `max Φ_4` lower than `Shared_Hub` `{F1,F2,A}` in `>= 9/12` cells AND subcores beat 4-node on `>= 50%` at `c=1, e=0.5`. | Subcore condition held (**87.5%**, 14 / 16 states won by `{F1,A1}`/`{F2,A2}`), but 4-node `max Φ_4` was lower in only **1 / 12** cells (`c=0.5, e=0.0`: `0.4661` vs `0.4943`) and **higher in 11 / 12** (up to `1.6662` vs `0.0782` at `c=1, e=0`). |
| **H6** | **REFUTED** | Raising `ε: 0.02 → 0.30` at `c=1, e=0.50` drops `D` inclusion by `>= 10 pp` while keeping `{F1,F2,A} > 0.50`. | `D` inclusion is already `0.0%` at `ε = 0.02` (drop = `0.0 pp`), and `{F1,F2,A}` decays gently from `0.108741` (`ε=0.02`) to `0.088352` (`ε=0.30`, below `0.50`). |

## Key Phase Tables (`ε = 0.05`)

### 1. Regime Comparison at Full Compliance (`c = 1.0`, except `Independent` `c = 0.0`)

| Regime | `e = 0.00` Peak Subset (`max Φ_4`) | `e = 0.50` Peak Subset (`max Φ_4`) | `e = 1.00` Peak Subset (`max Φ_4`) | Consumer `D` Inclusion (`e = 0 → 1`) |
| :--- | :--- | :--- | :--- | :--- |
| `Independent` (`c=0`) | None (`0.0000`) | `F1+D`, `F2+D` (`0.1802`) | `F1+D`, `F2+D` (`0.3088`) | `0% → 100%` |
| `Bilateral_TitForTat` | `F1+F2` (`1.8648`) | `F1+F2` (`1.8648`) | `F1+F2` (`1.8648`) | `0% → 0%` |
| `Shared_Hub_RealPage` | `F1+A`, `F2+A` (`0.2668`); `F1+F2+A` (`0.0782`) | `F1+A`, `F2+A` (`0.2721`); `F1+F2+A` (`0.1061`) | `F1+A`, `F2+A` (`0.2731`); `F1+F2+A` (`0.1082`) | `0% → 0%` |
| `Asymmetric_Adoption` | `F1+A` (`0.4102`); `F1+F2+A` (`0.3481`, 6/12 wins) | `F1+A` (`0.3818`); `F1+F2+A` (`0.3481`, 6/12 wins) | `F1+A` (`0.3499`); `F1+F2+A` (`0.3481`, 6/12 wins) | `0% → 16.7%` |
| `Two_Independent_Algos` | `F1+F2+A1+A2` (`1.6662`); `F1+A1` (`0.8276`) | `F1+F2+A1+A2` (`1.0404`); `F1+A1` (`0.5444`) | `F1+F2+A1+A2` (`0.5118`); `F1+A1` (`0.4102`) | N/A (mean-field `D`) |

### 2. Compliance × Elasticity Phase Map for `Shared_Hub_RealPage` (`D` Inclusion Rate & `{F1,F2,A}` `max Φ_4`)

| Compliance `c` | `e = 0.00` | `e = 0.25` | `e = 0.50` | `e = 0.75` | `e = 1.00` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `0.00` | `D=0%`, `3A=0.000` | `D=100%`, `3A=0.000` | `D=100%`, `3A=0.000` | `D=100%`, `3A=0.000` | `D=100%`, `3A=0.000` |
| `0.25` | `D=0%`, `3A=0.210` | `D=69%`, `3A=0.209` | `D=88%`, `3A=0.207` | `D=100%`, `3A=0.205` | `D=100%`, `3A=0.205` |
| `0.50` | `D=0%`, `3A=0.494` | `D=20%`, `3A=0.242` | `D=25%`, `3A=0.219` | `D=50%`, `3A=0.179` | `D=88%`, `3A=0.084` |
| `0.75` | `D=0%`, `3A=0.137` | `D=20%`, `3A=0.127` | `D=25%`, `3A=0.111` | `D=50%`, `3A=0.086` | `D=25%`, `3A=0.057` |
| `0.90` | `D=0%`, `3A=0.096` | `D=20%`, `3A=0.088` | `D=20%`, `3A=0.086` | `D=14%`, `3A=0.087` | `D=14%`, `3A=0.088` |
| `1.00` | `D=0%`, `3A=0.078` | `D=0%`, `3A=0.103` | `D=0%`, `3A=0.106` | `D=0%`, `3A=0.107` | `D=0%`, `3A=0.108` |

## Mandatory PyPhi 4.0 Upstream Issue Audit (`results/pyphi_audit.json`)

Six concrete upstream PyPhi 4.0 issues were logged with exact file/line references and minimal standalone reproducers:

1. **`PYPHI-COL-06` (Critical) — `pyphi/new_big_phi/__init__.py:369-370`:** On `Two_Independent_Algos (c = 0.0, e = 1.0, ε = 0.05)`, `sia()` breaks exact `(F1, A1) <-> (F2, A2)` symmetry on **positive `Φ_4`** by **`0.408019` bits** (`+0.408019` on state `(1,0,0,0)` vs `-0.413267` on swapped state `(0,1,0,0)`, raw diff `0.821285` bits), flipping binary irreducibility because `system_intrinsic_information()` silently picks the first tied `system_state = ((1,0), (1,0))` in both orientations.
2. **`PYPHI-COL-01` (High) — `pyphi/tpm.py:470-488`:** `ExplicitTPM.infer_edge()` / `infer_cm()` uses exact floating-point `!=`. After a lossless `state_by_node -> state_by_state -> state_by_node` round-trip (max float error `2.22e-16`), `infer_cm()` invented **1,000 spurious edges** across **175 / 196 (89.3%)** cells (e.g., turning `Independent (e=0.25)` into a falsely coupled duopoly with 4 spurious edges).
3. **`PYPHI-COL-02` (High) — `pyphi/new_big_phi/__init__.py:345-395`:** **3,934 / 34,496 (11.40%)** exact `sia` calls across **156 / 196** cells returned negative `sia.phi` (worst `-1.021136` bits on `Independent (e=0.5, ε=0.02)` subset `F1+F2+D`), breaking exact `F1 <-> F2` symmetry **210 times** across 30 symmetric cells (worst `0.925953` bits on `Shared_Hub_RealPage (c=1, e=1)` state `(1,0,1,0)` vs `(0,1,1,0)`).
4. **`PYPHI-COL-05` (High) — `pyphi/tpm.py:329-341`:** `ExplicitTPM(tpm_16x4).conditionally_independent()` crashes with `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on valid 2D state-by-node TPMs.
5. **`PYPHI-COL-03` (Medium) — `pyphi/new_big_phi/__init__.py:578-582`:** `maximal_complex()` silently drops tied complexes on **601 / 606** tied positive states and breaks `F1 <-> F2` relabeling equivariance on **152 states** across 30 symmetric cells.
6. **`PYPHI-COL-04` (Medium) — `pyphi/network.py:70,93-105`:** `Network(tpm, cm=None)` builds an all-ones CM, defeating `connectivity.is_strong()` on markets with decoupled hub `A` or inelastic `D` for a **13.7× to 25.5× slowdown** (`8.7–12.0 ms` vs `164.4–221.8 ms` per 16-state sweep).

## Artifacts & Reproduction

- Code: `org_frontier/studies/algorithmic_collusion_pricing_n4/model.py`, `study.py`
- Results: `results/summary.json`, `results/cells.csv`, `results/pyphi_audit.json`
- Fast CI check: `python ci/reproduce.py algorithmic-collusion-pricing-n4-quick`
