# Findings: PyPhi 4.0 Tie-Breaking, Permutation Invariance & Negative-Φ Canonical Fix Benchmark

- **Study:** `org_frontier/studies/pyphi_tie_breaking_canonical_fix/`
- **Branch:** `study/dec18-pyphi-canonical-fix`
- **Date:** 2026-12-18
- **Environment:** `/workspace/obgs-venv/bin/python`, PyPhi 4.0 pinned at `b78d0e342` (with stub `graphillion` disclosed; installed `site-packages/pyphi` was never mutated—all 4 PR designs were implemented strictly as standalone/wrapper functions in `canonical_fixes.py`).
- **Corpus:** 324 deterministic lab forms across 6 families (`n = 3, 4, 5`), 803 reachable full-system state evaluations, **299.99 s** total wall-clock time (`--jobs 2`).

---

## Executive Summary & Hypothesis Verdicts

**Controls (3 / 3 PASS):**
- **C1 (Positive-`Φ` exact identity for Design B1): PASS** — **198 / 198** positive-`Φ` states matched baseline `sia()` with **0** mismatches (`max |Δ| == 0.0`, identical partition).
- **C2 (Zero false negatives on genuine weak edges for Design D): PASS** — **40 / 40** genuine weak edges (`r ∈ {1e-6, 1e-4, 1e-3, 1e-2}`) recovered by `infer_cm(atol=1e-12)` with **0** false negatives.
- **C3 (Permutation isomorphism & determinism): PASS** — `max_tpm_iso_err == 0.0` across all 324 forms; **0 / 324** determinism mismatches.

**Pre-Registered Hypothesis Tally: 4 Supported (H1, H2, H5, H6), 2 Refuted (H3, H4)**

| Hypothesis | Target | Pre-Registered Bar | Observed Result | Verdict |
|---|---|---|---|---|
| **H1** | PR Design A (`maximal_complexes()`) | Baseline relabeling fail `≥ 15%`; fix `0.0%`; overhead `≤ 5%` | Baseline **70 / 289 (24.22%)** fail; fix **0 / 289 (0.00%)** (both set & canonical); overhead **`-1.94%`**; **149** `NullPhiStructure` hits eliminated | **Supported (S)** |
| **H2** | PR Design B1 (clamped early-exit) | Baseline neg-`Φ` perm fail `≥ 20%`; B1 `0.0%`; overhead within `±10%` | Baseline **121 / 211 (57.35%)** fail (up to **1.222136 bits**); B1 **0 / 211 (0.00%)**; overhead **`-5.04%`** | **Supported (S)** |
| **H3** | PR Design B2 (full minimization) | B2 neg-`Φ` perm fail `0.0%`; slowdown `≥ 2×` (`n=4`), `≥ 5×` (`n=5`) | Slowdown **4.65×** (`n=3`), **12.27×** (`n=4`), **29.05×** (`n=5`), **BUT B2 still failed on 3 / 211 (1.42%)** negative-`Φ` states due to upstream `system_state` ties | **Refuted (R)** |
| **H4** | PR Design C (`system_state` ties) | Ties `≥ 25%`; nonzero spread `≥ 2%` of ties; default perm fail `≥ 50%` | Ties **346 / 803 (43.09%)**; nonzero spread **3 / 346 (0.87%)** (all **3 / 3** flipped binary irreducibility, max spread **0.415037 bits**); default perm fail **0 / 3** on single random perm; all-ties overhead **1.50×** | **Refuted (R)** |
| **H5** | PR Design D (`infer_cm(atol=1e-12)` edges) | Spurious forms `≥ 30%` at `atol=0`; `≥ 99%` eliminated at `1e-12`; `0` FN | Baseline `atol=0` invented **513** spurious edges across **76 / 92 (82.61%)** absent-edge forms; `atol=1e-12` eliminated **513 / 513 (100.00%)** with **0** FN | **Supported (S)** |
| **H6** | PR Design D (downstream `sia()` speedup) | Median speedup `≥ 5×` vs all-ones CM, `≥ 2×` vs spurious-feedback `atol=0`; `0` `Φ>0` mismatch | Median speedup **45.07×** vs all-ones CM (`n = 83`) and **41.87×** vs spurious-feedback `atol=0` (`n = 46`); **0** `Φ > 0` mismatches | **Supported (S)** |

---

## Complete Before/After Benchmark Table (PR Designs A–D)

| PR Design | PyPhi Target | Primary Failure Metric (Before) | Primary Failure Metric (After) | Timing / Speedup Impact | Recommendation |
|---|---|---|---|---|---|
| **Design A** (`maximal_complexes()`) | `pyphi/new_big_phi/__init__.py:578-583` | **24.22%** forms fail relabeling (**70 / 289**); **149** `NullPhiStructure` returns | **0.00%** (**0 / 289**) for both tie-set & canonical tie-break; **0** `NullPhiStructure` | **`-1.94%`** wall-clock overhead (zero cost) | **Ship as default PR** |
| **Design B1** (clamped early-exit) | `pyphi/new_big_phi/__init__.py:345-405` | **57.35%** neg-`Φ` states fail relabeling (**121 / 211**, max **1.2221 bits**) | **0.00%** (**0 / 211**); **0 / 198** `Φ > 0` changes | **`-5.04%`** wall-clock overhead (~0% cost) | **Ship as default PR** |
| **Design B2** (full minimization) | `pyphi/new_big_phi/__init__.py:378-395` | **57.35%** neg-`Φ` states fail relabeling (**121 / 211**) | **1.42%** (**3 / 211**) still fail when `system_state` ties exist | **4.65×** (`n=3`), **12.27×** (`n=4`), **29.05×** (`n=5`) slower | **Opt-in diagnostic only** (`shortcircuit=False`) |
| **Design C** (`system_state` ties) | `pyphi/new_big_phi/__init__.py:35-65, 369-370` | **43.09%** states have ties (**346 / 803**); **3** flip irreducibility (max **0.4150 bits**) | Exposes full `cause.ties × effect.ties` & `min`/`max`/`all` modes | **1.50×** overall wall-clock cost when evaluating all ties | **Ship as opt-in API** (`system_state_ties='first'|'min'|'max'|'all'`) |
| **Design D** (`infer_cm(atol=1e-12)`) | `pyphi/tpm.py:470-489` | **82.61%** absent-edge forms have spurious edges (**513** total) | **0** spurious edges (**100.00%** eliminated), **0** false negatives | **45.07×** median `sia()` speedup vs all-ones CM; **41.87×** vs `atol=0` | **Ship as default PR** (`atol=1e-12`, `atol=0.0` legacy) |

---

## Key Scientific & Engineering Discoveries

### 1. Why H3 Was Refuted: Full Minimization Alone Does Not Guarantee Negative-`Φ` Invariance
We predicted that disabling short-circuiting (`shortcircuit_func=None`) would eliminate 100% of negative-`Φ` permutation failures at high CPU cost. The CPU penalty was even steeper than predicted (**12.27×** at `n = 4`, **29.05×** at `n = 5`), **and B2 still failed on 3 / 211 (1.42%) negative-`Φ` states**:
- `sym3_sym_bidir_ring_e05` (`n = 3`, `c_tied = 1`)
- `sym3_sym_bidir_ring_e15` (`n = 3`, `c_tied = 1`)
- `log4_m0_b15_15` (`n = 4`, `c_tied = 1`)

Every single one of those 3 forms had a tied `system_state` (`c_tied = 1`). Because `system_intrinsic_information()` picks `ties[0]` in node-index order, relabeling the nodes changed the chosen `(cause, effect)` target state *before* partition minimization even began. Thus, even full partition minimization cannot fix negative-`Φ` permutation sensitivity unless `system_state` ties are also resolved—whereas **Design B1 (clamping non-positive early-exit returns to `0.0`) achieves 0 / 211 (0.00%) failure at ~0% overhead**, making B1 the clear default fix.

### 2. Why H4 Was Refuted—and Why Design C Still Matters
Tied `(cause, effect)` system states are pervasive (**346 / 803 = 43.09%** of evaluated states), but nonzero `Φ` spread across ties was rare (**3 / 346 = 0.87%**, below our 2% threshold). Crucially, however, **100% (3 / 3) of the nonzero-spread tied states flipped binary irreducibility (`Φ > 0` vs `Φ = 0`)**:
- `sym4_quad_veto_mix_e00`: spread **0.415037 bits** (flips irreducibility)
- `sym4_quad_veto_mix_e05`: spread **0.342441 bits** (flips irreducibility)
- `sym4_quad_veto_mix_e15`: spread **0.250542 bits** (flips irreducibility)

Evaluating all ties costs only **1.50×** overall (and **0%** extra when `len(ties) == 1`), making an opt-in `system_state_ties` parameter a clean, low-risk upstream enhancement.

### 3. By-Family Breakdown Across the 324-Form Corpus

| Family | Forms | Design A Base Fail (`forms`) | Design B Neg-`Φ` Base Fail (`states`) | Design C Tied States (Nonzero Spread) | Design D Spurious Edges (`atol=0`) |
|---|---:|---:|---:|---:|---:|
| `symmetric_triads_quads` | 72 | 13 / 63 (20.6%) | 11 / 28 (39.3%) | 95 / 165 (3) | 0 |
| `stochastic_logistic` | 72 | 3 / 71 (4.2%) | 84 / 138 (60.9%) | 18 / 204 (0) | 0 |
| `weighted_quorums` | 48 | 10 / 32 (31.3%) | 0 / 1 (0.0%) | 58 / 104 (0) | 0 |
| `macro_timescale_pk` | 60 | 15 / 51 (29.4%) | 0 / 0 (—) | 87 / 150 (0) | 395 |
| `readonly_observer` | 40 | 0 / 40 (0.0%) | 4 / 4 (100.0%) | 88 / 100 (0) | 118 |
| `near_identity_chains` | 32 | 29 / 32 (90.6%) | 22 / 40 (55.0%) | 0 / 80 (0) | 0 |
| **Total** | **324** | **70 / 289 (24.22%)** | **121 / 211 (57.35%)** | **346 / 803 (3)** | **513** |

---

## Upstream PyPhi 4.0 PR Specifications & Additional Bug Logged

Full machine-readable PR specifications (exact file/line diff outlines, before/after metrics, and unit test outlines for `PYPHI-PR-A` through `PYPHI-PR-D`) are recorded in `results/pyphi_audit.json`.

### Additional Upstream PyPhi Bug Discovered During This Run
- **`PYPHI-ERG-01` (`pyphi/parallel/__init__.py:77`):** Explicitly passing `shortcircuit_func=None` to `MapReduce(...)` crashes with `TypeError: 'NoneType' object is not callable` inside `shortcircuit()` during sequential execution (`_run_sequential()`). Callers disabling short-circuiting must omit the argument or pass `lambda _: False`.

---

## Reproducibility

```bash
# Quick CI verification (~19s, 36 stratified forms)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python ci/reproduce.py pyphi-tie-breaking-canonical-fix-quick

# Full 324-form benchmark (~300s with --jobs 2)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m \
  org_frontier.studies.pyphi_tie_breaking_canonical_fix.study --jobs 2
```
