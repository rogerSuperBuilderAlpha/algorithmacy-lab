# Findings: Algorithmic Reputation & Rating-System Lock-In (n = 4)

**Study slug:** `reputation_scoring_feedback_n4`  
**Date:** 2026-12-17  
**Branch:** `study/dec17-reputation-lockin-n4`  
**Engine:** Exact IIT 4.0 via PyPhi (`b78d0e342`, default `pyphi.config.PRECISION = 13`, stub `graphillion` at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` — disclosed; `graphillion` is unused by exact `pyphi.new_big_phi.sia`).  
**Scope:** 153 exact `n = 4` networks × 16 states × 11 non-trivial subsets (`|S| ≥ 2`) = 26,928 subset evaluations, plus 216 near-identity `PRECISION`-sensitivity evaluations and a 7-decade ultra-small off-diagonal probe (`1 - λ ∈ [1e-8, 1e-2]`). Total runtime: **135.09s** (`--jobs 2`).

---

## 1. Executive Summary

We tested whether sticky algorithmic reputation (`λ → 1`) and heavy rating-gated matching (`w_R → 1`) cause a two-sided platform `(Worker W, Customer C, Platform Matcher P, Reputation Score R)` to collapse into a `C`-excluding "reputation lock-in" complex `{W, P, R}` under exact IIT 4.0.

**Three main empirical results:**

1. **One-sided rating does *not* expel the Customer — platform-curated shadow scoring does.**  
   In `one_sided` (`C` rates `W`, `P` gates `W` on `R`), Customer `C` remains inside the winning complex in **62.5%** of positive-`Φ` states across the high-gating, high-persistence regime (`w_R ∈ {0.75, 1.0}`, `λ ∈ {0.50, 0.75, 0.90}`) because `P → C → R → P` forms a clean 3-node feedback loop (`CPR` wins 6/10 positive states at `λ = 0.50, w_R = 1.0` and 3/5 at `λ = 0.75, 0.90`). By contrast, the moment the platform directly shapes the reputation score (`platform_curated`, `f_R = 0.5(W∧C) + 0.5(P∧W)`), **Customer `C` is expelled from 100% of positive-`Φ` states at `w_R = 1.0` across all 8 persistence levels (`λ = 0.0` to `0.9999`)**, even though `WCPR` remains strongly connected for all `λ < 1`. Only `platform_curated` activates the direct `{P, R}` dyad (`Φ(PR) = 0.3491` at `λ = 0, w_R = 1.0`; `0.1971` at `λ = 0.50, w_R = 1.0` vs. exact `0.0000` everywhere in `one_sided` and `mutual`).

2. **Mutual two-sided rating raises full-system `Φ(WCPR)` everywhere, yet still splits on asymmetric states.**  
   `mutual` beats `one_sided` on state-mean `Φ_4(WCPR)` in **6/6** high-gating cells and obeys exact `W ↔ C` permutation symmetry on all positive-`Φ` evaluations (`0` positive breaks). Yet on asymmetric states (`W ≠ C`), it undergoes state-level spontaneous symmetry breaking: `WPR`/`WR` wins uniquely when `W = 1, C = 0` (5 unique `WPR` states across the 6 cells) and `CPR`/`CR` wins uniquely when `W = 0, C = 1`, leaving full 4-node `WCPR` in `top_ties` in only **5.0%** of positive states (vs. **10.4%** in `one_sided`).

3. **Extreme stickiness (`λ → 1`) freezes integration strictly linearly in `1 - λ`, and exposes a 2.50× PyPhi `PRECISION` bug.**  
   Across all 9 `(architecture, w_R)` series, `Φ_4(WCPR)` and `Φ_4(WPR)` decay with exact rank correlation `ρ = 1.0000` in `1 - λ`, dropping below `0.0005` bits by `λ = 0.999` and below `0.00005` bits by `λ = 0.9999` (and scaling cleanly as `3.280258 × (1 - λ)` down to `1 - λ = 1e-8`). On `platform_curated, λ = 0.9999, w_R = 1.0, state = 1111`, setting `pyphi.config.PRECISION = 6` causes `sia_minimization_key` to mis-select a 3-part partition `{W, C, PR}` with **`Φ = 2.248e-05`** instead of the true 2-part MIP `{C, WPR}` at **`Φ = 8.993e-06`** (**2.50× jump / +150% error**).

---

## 2. Controls & Hypothesis Verdicts

### Controls (4/4 PASS)

| Control | Description | Scope | Result | Verdict |
|---|---|---|---:|---|
| **C1** | Ungated baseline (`w_R = 0.0`): `max Φ_4(S)` over all `S ∋ R` | 24 cells (384 states) | `0.000000` | **PASS** |
| **C2** | Decoupled autonomous `R` (`f_R = 0.5`, `w_R = 0.75`) | 9 cells (144 states) | `0.000000` | **PASS** |
| **C4** | Frozen reputation limit (`λ = 1.0`, `P(R'=1)=R`) | 6 cells (96 states) | `0.000000` | **PASS** |
| **C5** | Exact `W ↔ C` symmetry on positive `Φ_4 > 0` in `mutual` | 40 main cells | `0` breaks | **PASS** |

*(C3 memoryless baseline `λ = 0.0` is included across all 15 `(arch, w_R)` cells; C6 deterministic endpoint slice `ε = 0.0` across 18 cells feeds the PyPhi audit below.)*

### Pre-Registered Hypotheses (4 Supported, 2 Refuted Informatively)

| ID | Prediction | Exact Result | Verdict |
|---|---|---|---|
| **H1** | `one_sided` (`w_R ∈ {0.75, 1.0}, λ ∈ {0.50, 0.75, 0.90}`): `max(Φ(WPR), Φ(PR)) > Φ(WCPR)` in ≥5/6 cells & `C` excluded in ≥50% pos states | **1/6 cells** (`λ=0.50, w_R=1.0`: `WPR 0.4046 > WCPR 0.2703`); `C` excluded in **18/48 = 37.5%** pos states (`CPR` dominates 60% at `w_R=1`) | **REFUTED** |
| **H2** | `mutual` beats `one_sided` on mean `Φ(WCPR)` in ≥5/6 cells, 0% unique `WPR`, & higher `WCPR ∈ top_ties` fraction | Mean `Φ(WCPR)`: **6/6 cells**; but **5** unique `WPR` states (state-level `W≠C` symmetry breaking) & `WCPR ∈ top_ties` **5.0%** vs **10.4%** | **REFUTED** |
| **H3** | `platform_curated` beats `one_sided` on peak `C`-excluding `Φ` in ≥6/8 high-gating cells & equal/lower `w_R` threshold | **7/8 cells** (all except `λ=0.50, w_R=1.0`); equal threshold `w_R = 0.25` at `λ = 0.50`; **100% `C`-exclusion** at `w_R = 1.0` for all 8 `λ` | **SUPPORTED** |
| **H4** | Near-identity freeze: `Φ(WCPR), Φ(WPR) < 0.05` at `λ=0.999`, `< 0.005` at `λ=0.9999`, tail `ρ(1-λ, Φ(WCPR)) ≥ 0.95` | Max at `λ=0.999`: **`0.000434`**; max at `λ=0.9999`: **`0.000043`**; tail `ρ = 1.0000` on **9/9** series | **SUPPORTED** |
| **H5** | At `λ=0.50`: `w_R=0→0.50` activates `WCPR` in ≥2/3 archs; `w_R=0.50→1.0` drops `WCPR` by ≥30% in `one_sided` & `platform_curated` | Active **3/3** (`0.6781, 0.7020, 0.2813`); drop at `w_R=1.0`: **60.14%** (`one_sided`: `0.6781→0.2703`) & **75.17%** (`platform_curated`: `0.2813→0.0698`) | **SUPPORTED** |
| **H6** | PyPhi near-identity + `ε=0` audit finds ≥2 distinct upstream-reportable pathologies | **4/4 pathologies confirmed** (see Section 4 & `results/pyphi_audit.json`) | **SUPPORTED** |

---

## 3. Phase-Diagram Highlights (`ε = 0.05`, `results/cell_metrics.csv`)

### High-Gating Comparison at `λ = 0.50`

| Architecture | `w_R` | `max Φ(WCPR)` | `max Φ(WPR)` | `max Φ(PR)` | `C`-Excluded States | Dominant `top_ties` Winners |
|---|---:|---:|---:|---:|---:|---|
| `one_sided` | 0.50 | 0.6781 | 0.2225 | 0.0000 | 33% | `CP:6, WP:4, WCP:1, WCPR:1` |
| `one_sided` | 0.75 | 0.4379 | 0.1964 | 0.0000 | 42% | `CPR:6, WPR:3, WR:2, WCPR:1` |
| `one_sided` | 1.00 | 0.2703 | 0.4046 | 0.0000 | 30% | `CPR:6, WR:2, WPR:1, WCPR:1` |
| `mutual` | 0.50 | 0.7020 | 0.2203 | 0.0000 | 33% | `CP:4, WP:4, CP\|WP:2, WCP:1, WCPR:1` |
| `mutual` | 0.75 | 0.4439 | 0.1951 | 0.0000 | 33% | `CPR:3, WPR:3, CP\|WP:2, CR:1, WR:1, WCPR:1` |
| `mutual` | 1.00 | 0.2705 | 0.3952 | 0.0000 | 33% | `CR:1, WR:1, CR\|WR:1, CPR:1, WPR:1, WCR:1` |
| `platform_curated` | 0.50 | 0.2813 | 0.3368 | 0.0867 | 57% | `CP:5, WP:4, WPR:3, WR:1` |
| `platform_curated` | 0.75 | 0.1569 | 0.3074 | 0.1505 | 79% | `WR:5, WPR:4, CP:2, CPR:1, PR:1` |
| `platform_curated` | 1.00 | 0.0698 | 0.2172 | 0.1971 | **100%** | `WPR:5, WR:4, PR:3` |

### Near-Identity Tail (`w_R = 1.0`, `platform_curated` vs. `one_sided`)

| `λ` | `1 - λ` | `one_sided Φ(WCPR)` | `one_sided Φ(WPR)` | `platform_curated Φ(WCPR)` | `platform_curated Φ(WPR)` | `platform_curated C-excl` |
|---:|---:|---:|---:|---:|---:|---:|
| 0.90 | 1e-1 | 0.030312 | 0.019268 | 0.009700 | 0.028112 | **100%** |
| 0.99 | 1e-2 | 0.002731 | 0.001735 | 0.000906 | 0.002592 | **100%** |
| 0.999 | 1e-3 | 0.000270 | 0.000172 | 0.000090 | 0.000257 | **100%** |
| 0.9999 | 1e-4 | 0.000027 | 0.000017 | 0.000009 | 0.000026 | **100%** |

---

## 4. Mandatory PyPhi Upstream Issue Audit (`results/pyphi_audit.json`)

All four upstream issue candidates were reproduced on PyPhi `b78d0e342` with exact source file/line references:

1. **`PYPHI-REP-01` (High — NEW near-identity manifestation): `PRECISION`-dependent 2.50× `sia.phi` jump and 3-part vs. 2-part MIP flip on slowly-mixing (`λ → 1`) Markov chains.**
   - **Code:** `pyphi/new_big_phi/__init__.py:291–295` (`sia_minimization_key` rounds `normalized_phi` to `config.PRECISION`).
   - **Observation:** Across 216 near-identity evaluations (`λ ∈ {0.99, 0.999, 0.9999}`, `PRECISION ∈ {6, 9, 13}`), on `platform_curated, λ = 0.9999 (1 - λ = 1e-4), w_R = 1.0, state = (1, 1, 1, 1), subset = WCPR`:
     - `PRECISION = 6`: returns **`sia.phi = 2.248195e-05`** with 3-part partition `{W, C, PR}`.
     - `PRECISION = 9, 13`: returns **`sia.phi = 8.992610e-06`** with 2-part partition `{C, WPR}`.
     - Because `normalized_phi` scales as `O(1 - λ) ~ 1e-6`, fixed-decimal rounding at `PRECISION = 6` quantizes `normalized_phi` to a single significant digit and picks a 2.50× suboptimal partition. Relative (or floating-point-significant-digit) comparison in `sia_minimization_key` would prevent this failure on slowly-mixing chains.
   - **Positive finding:** At default `PRECISION = 13`, the ultra-small off-diagonal probe (`one_sided, w_R = 0.75, state = 1111`) remains numerically smooth down to `1 - λ = 1e-8` (`Φ(WCPR) = 3.280258e-09`, exact linear scaling).

2. **`PYPHI-REP-02` (High): Negative `sia.phi` short-circuiting breaks exact `W ↔ C` permutation symmetry in `mutual`.**
   - **Code:** `pyphi/new_big_phi/__init__.py:345–395`.
   - **Observation:** **6,526** negative `sia.phi` evaluations across **148/153** cells (min `-1.660964`). While `mutual` has **0** symmetry breaks on `Φ > 0`, it exhibits **158** `W ↔ C` mirror-state symmetry breaks on `Φ ≤ 0` (max spread **`1.357541` bits**).
   - **Minimal reproducer:** `mutual, λ = 0.0, w_R = 0.0, ε = 0.05`, `WCPR`: state `(0, 1, 0, 0)` returns `sia.phi = -0.276827`, while exact mirror state `(1, 0, 0, 0)` returns `0.000000`.

3. **`PYPHI-REP-03` (Medium): Silent tie-dropping in `maximal_complex()` & silent `NullPhiStructure` on unreachable states.**
   - **Code:** `pyphi/new_big_phi/__init__.py:604–640`.
   - **Observation:** **150** tied states silently dropped by `maximal_complex()`, **106** unreachable states silently returned as `NullPhiStructure(phi=0.0)` instead of raising `StateUnreachableError`, plus **9,601** cause-state and **3,986** effect-state ties inside `sia.system_state`.

4. **`PYPHI-REP-04` (Medium): `config.VALIDATE_SUBSYSTEM_STATES = False` bypassed by `_backward_tpm` & `StateUnreachableError` pickle message doubling.**
   - **Code:** `pyphi/subsystem.py:111–113`, `pyphi/tpm.py:697–699`, `pyphi/exceptions.py:13–19`.
   - **Observation:** Across the 18 `ε = 0.0` cells (**2,026** unreachable evaluations), setting `VALIDATE_SUBSYSTEM_STATES = False` on `one_sided, λ = 0.50, w_R = 1.0, state = (1, 0, 0, 0)` still raises `StateUnreachableError` inside `_backward_tpm`, and pickling `StateUnreachableError` double-wraps its message (`"The state The state (1, 0, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`).

---

## 5. Reproduction

```bash
# Fast CI verification (~9s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.reputation_scoring_feedback_n4.study --quick

# Full 153-cell sweep + PyPhi near-identity audit (~135s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.reputation_scoring_feedback_n4.study --jobs 2
```
