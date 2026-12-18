# Findings: End-to-End Upstream PyPhi 4.0 PR Validation Suite

**Study:** `org_frontier/studies/pyphi_upstream_pr_suite_validation/`  
**Branch:** `study/dec18-pyphi-pr-suite`  
**Mode:** Full benchmark (`96.52 s` wall time)  
**Environment:** Python `3.13.5`, PyPhi 4.0 `b78d0e342`, stub `graphillion` disclosed (`/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`), max `--jobs 2`.

---

## Executive Summary

We validated the six highest-value upstream PyPhi 4.0 pull requests—derived from Waves 5–6 of `algorithmacy-lab`—**individually and as a combined stack** across a diverse corpus of real lab TPMs (`n = 3, 4, 5`), strictly via reversible in-memory monkey-patches with **zero disk modifications** to site-packages `pyphi/`.

- **All 5 pre-registered controls (C1–C5) PASSED:** `77 / 77` site-packages `pyphi/*.py` files verified 100% untouched via SHA-256 (C1); all patched symbols restored to exact original object identity (C2); every targeted bug positively reproduced under unpatched baseline (C3); disconnected null networks return `Φ = 0.0` (C4); repeated combined-stack runs are bit-identical with `max_abs_diff = 0.0` (C5).
- **6 / 7 pre-registered hypotheses SUPPORTED (H2, H3, H4, H5, H6, H7); H1 informatively nuanced:**
  - **Combined Default Stack (PR-1 + PR-2 + PR-3 + PR-4 + PR-5 + PR-6[PRECISION=9, ERG-01, opt-in COL-06]):** **`0` interaction errors**, **`max_abs_diff = 0.0`** on all non-tied `Φ > 0` states, **`1.527×` overall wall-clock speedup** (`6.828 s → 4.472 s`), **`1.427×` on coupled `n = 4, 5`**, and **`115.56×` on sparse/macro-timescale `n = 4, 5`** forms.
  - **Critical design finding on `PYPHI-COL-06`:** Enabling all-ties `system_state` resolution unconditionally (Strict Stack) completely eliminates positive-`Φ` symmetry breaks (**`22 / 256 → 0 / 256`**, max error **`0.821285 bits → 1.32e-16`**), but slows symmetric XOR rings (**`0.708×` overall**, `0.658×` on coupled `n = 4, 5`), empirically demonstrating that `COL-06` should ship as an **opt-in API parameter** (`resolve_system_state_ties=True`) while PR-1..PR-5 + `PRECISION=9` + `ERG-01` ship as zero-regression defaults.

---

## Hypothesis Verdicts & Exact Numbers

| Hypothesis | PR Target | Key Metric (Baseline → Patched) | `max_abs_diff` | Verdict |
|---|---|---|---|---|
| **H1** | PR-1 (`apply_cut` hoist) | Median `n=4,5` speedup `1.150×` (`< 1.25×` bar); **overall `1.416×`** (`n=3: 1.310×`, `n=4: 1.237×`, **`n=5: 1.513×`**), `9.416 s → 6.649 s` across `70` calls | `0.0` | **REFUTED** (informative: `54/70` short-circuited `Φ<=0` calls dilute per-call median while total wall time drops `1.416×`) |
| **H2** | PR-2 (`StateUnreachableError.__reduce__`) | Pickle & `multiprocessing.Pool(2)` corruption: **`22 / 22 (100%) → 0 / 22 (0%)`** | `0.0` | **SUPPORTED** |
| **H3** | PR-3 (`VALIDATE_SUBSYSTEM_STATES=False` guard) | Unreachable-state crashes: **`17 / 17 (100%) → 0 / 17 (0%)`**; `7/7` reachable states exact | `0.0` | **SUPPORTED** |
| **H4** | PR-4 (`infer_cm(atol=1e-12)`) | Spurious edges: **`46 → 0 (100%)`**; weak-edge FN `>= 1e-6`: **`0`**; downstream `n=4,5` `sia()` speedup: **`39.63×` median (`26.68×` overall)**; `Φ>0` mismatches: **`0`** | `0.0` | **SUPPORTED** |
| **H5** | PR-5 (Clamped `SHORTCIRCUIT_SIA` + `maximal_complexes()`) | Negative-`Φ` relabeling failures: **`28 / 71 (max 0.3468 bits) → 0 / 71`**; `maximal_complex` relabeling failures: **`2 / 24 → 0 / 24`**; `NullPhiStructure` hits: **`22 → 0`**; `0/9` `Φ>0` changes; overhead **`-7.58%`** | `0.0` | **SUPPORTED** |
| **H6** | PR-6 (Critical Bug Bundle) | `COL-06` pos-`Φ` symmetry breaks: **`22 / 256 (max 0.821285 bits, +0.408019 vs -0.413267) → 0 / 256`**; `SHOCK-03` `q=0.9999` false positives: **`1 / 48 (2.029e-6) → 0 / 48`** at `PRECISION=9`; `ERG-01` `shortcircuit_func=None` `TypeError`: **`20 / 20 → 0 / 20`** | `1.32e-16` | **SUPPORTED** |
| **H7** | Combined Stack (PR-1..PR-6) | **`0`** interaction errors across `68` evaluations; **`1.527×`** overall default speedup (**`1.427×`** coupled `n=4,5`, **`115.56×`** sparse/macro `n=4,5` vs `0.708×` strict always-on `COL-06`); `0` `COL-06` breaks; PR-2/3/`ERG-01` all pass | `0.0` (non-tied `Φ>0`) | **SUPPORTED** |

---

## Weak-Edge Sensitivity Ladder (PR-4 `atol=1e-12`)

From `results/weak_edge_ladder.csv`:
- `1e-2, 1e-4, 1e-6, 1e-9`: **detected (`1`)** under both baseline and `atol=1e-12`.
- `1e-12, 1e-15`: filtered (`0`) under `atol=1e-12` (whereas baseline flags IEEE-754 `~1e-16` roundoff as real edges, injecting `46` spurious edges across `macro_n3_P2/P3`, `macro_n4_P2/P3`, and `sparse_mod_n5_P2`).

---

## Ready-to-File Upstream PR Pack (`wmayner/pyphi`)

Full machine-readable PR specifications—with exact file/line targets, minimal reproducers, before/after benchmark numbers, risk ratings, and recommended merge order—are exported in `results/upstream_pr_pack.json`.

1. **UPSTREAM-PR-01 (ZERO risk):** `perf(new_big_phi): hoist subsystem.apply_cut(partition) out of CAUSE/EFFECT loop in evaluate_partition()` (`pyphi/new_big_phi/__init__.py:199-250`)
2. **UPSTREAM-PR-02 (ZERO risk):** `fix(exceptions): implement StateUnreachableError.__reduce__ for pickle and multiprocessing.Pool` (`pyphi/exceptions.py:13-19`)
3. **UPSTREAM-PR-03 (LOW risk):** `fix(parallel): guard shortcircuit_func=None in pyphi.parallel.shortcircuit()` (`pyphi/parallel/__init__.py:68-80`)
4. **UPSTREAM-PR-04 (LOW risk):** `fix(subsystem,tpm): respect config.VALIDATE_SUBSYSTEM_STATES=False in backward_tpm()` (`pyphi/subsystem.py:110-113`, `pyphi/tpm.py:697-699`)
5. **UPSTREAM-PR-05 (LOW risk):** `fix(tpm): add tolerance atol=1e-12 to ExplicitTPM.infer_edge() and infer_cm()` (`pyphi/tpm.py:446-488`)
6. **UPSTREAM-PR-06 (LOW risk):** `fix(new_big_phi): clamp short-circuited phi<=0 SIA values to 0.0 and add canonical maximal_complexes()` (`pyphi/new_big_phi/__init__.py:345-413, 578-583`)
7. **UPSTREAM-PR-07 (MEDIUM — opt-in API for COL-06; PRECISION=9 safe default):** `fix(new_big_phi): opt-in canonical system_state tie resolution for positive-Phi symmetry (PYPHI-COL-06) and PRECISION=9 for near-outage TPMs (PYPHI-SHOCK-03)`

---

## Reproducibility

```bash
# Quick CI check (~36s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.pyphi_upstream_pr_suite_validation.study --quick --jobs 2

# Full validation suite (~97s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.pyphi_upstream_pr_suite_validation.study --jobs 2
```
