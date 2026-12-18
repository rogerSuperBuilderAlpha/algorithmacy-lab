# Findings — PyPhi 4.0 Hot-Path Performance, Precision Sensitivity & Upstream PR Benchmark Suite (`n = 3, 4, 5`)

**Study:** `org_frontier/studies/pyphi_state_space_cache_benchmark`  
**Branch:** `study/dec17-pyphi-perf-profile`  
**Date:** 2026-12-17  
**Runtime:** 132.75 s (`--mode full`, Python 3.13, `/workspace/obgs-venv/bin/python`, sequential `parallel=False`)  
**Software & Disclosures:** PyPhi 4.0 pinned at `b78d0e342`. The environment uses a stub `graphillion` package (disclosed here; it does not affect IIT 4.0 `sia()` or `SET_UNI/BI` partitions). Zero files in `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` were modified (Control C2: 77/77 `.py` files verified unchanged by SHA-256).

---

## Executive Summary & Hypothesis Verdicts

We profiled and benchmarked PyPhi 4.0 (`b78d0e342`) across **6 real organizational TPM regimes** (`deterministic`, `near_deterministic` `ε = 1e-4`, `stochastic_logistic`, `sparse_modular`, `near_identity_sticky` `λ = 0.95`, and `symmetric_tied`) for `n = 3, 4, 5` (231 instrumented `sia()` calls, 573 `PRECISION` sweep evaluations, 203 TV pre-ordering comparisons, 38 `apply_cut`-hoisting comparisons, 35 cache-retention workloads, 20 pickling/multiprocessing tests, and 40 `VALIDATE_SUBSYSTEM_STATES` tests).

**Headline discovery:** Call-level profiling revealed that **`subsystem.apply_cut(partition)` alone consumes 59.6% (`n = 3`), 65.5% (`n = 4`), and 67.3% (`n = 5`)** of total `sia()` wall time—and PyPhi calls it **twice redundantly** for every partition (once for `Direction.CAUSE` and once for `Direction.EFFECT` inside `integration_value()`, `pyphi/new_big_phi/__init__.py:196–247`). Hoisting `apply_cut(partition)` out of the per-direction loop delivers an immediate **1.37× overall median speedup** (**1.32×** at `n = 3`, **1.41×** at `n = 4`, **1.18×** at `n = 5`) with **`max_abs_diff = 0.00e+00`** across 100% of states (including `Φ ≤ 0`).

| Hypothesis | Verdict | Key Measured Result |
|---|---|---|
| **H1** Hot-path concentration | **SUPPORTED** | Full-loop `evaluate_partition` = **86.71%** (`n = 3`), **93.15%** (`n = 4`, ≥ 65%), **95.21%** (`n = 5`, ≥ 80%); `is_strong` = 0.16% (`n = 4`), 0.02% (`n = 5`), and short-circuits **30/30 (100%)** non-SC `sparse_modular` calls in **0.163 ms** median (< 0.5 ms). |
| **H2** `PRECISION` sensitivity | **REFUTED** | 0/68 (0.0%) `near_deterministic` + `near_identity_sticky` states crossed `> 1e-3` bits (max `8.295e-5` bits on `neardet_and_or_med_n3`, state `110`), though **6/44 (13.6%)** `near_deterministic` (4 partition flips) and **4/24 (16.7%)** `near_identity_sticky` states changed by `> 1e-9`, vs **0/123 (0.0%)** across the other 4 regimes. |
| **H3** Ascending-TV pre-ordering | **REFUTED** | Exact on `Φ > 0` (**`max_abs_diff = 0.00e+00`** across 62/62 states), but eager Python TV scoring over all `|P|` partitions slowed median SC `Φ ≤ 0` states to **0.70×** (`n = 3`), **0.96×** (`n = 4`), and **0.43×** (`n = 5`) because negative-`Φ` short-circuiting already exits in ~1–4 partitions. |
| **H4** Cache retention (`CLEAR_SUBSYSTEM_CACHES`) | **REFUTED** | Retaining parent `Subsystem` caches gave only **1.02×** median speedup on tied-`system_state` enumeration (25 cases, max 1.43×) and **1.10×** on repeated subset reuse (10 cases), `max_abs_diff = 0.00e+00`. Parent-cache retention misses the 60%–67% `apply_cut` bottleneck because each `cut_subsystem` starts with fresh empty caches. |
| **H5** `StateUnreachableError` pickling | **SUPPORTED** | Stock PyPhi corrupted **20/20 (100%)** `pickle.loads(pickle.dumps(err))` and **20/20 (100%)** `multiprocessing.Pool(2)` round-trips; 2-line `__reduce__` fix reduced corruption to **0/20 (0%)** on both. |
| **H6** `VALIDATE_SUBSYSTEM_STATES = False` bypass | **SUPPORTED** | Stock PyPhi still raised `StateUnreachableError` on **20/20 (100%)** unreachable states via `_backward_tpm` (`subsystem.py:113` → `tpm.py:697–699`); guarded fallback raised **0/20 (0%)** while matching `cause_tpm` to **`0.00e+00`** on **20/20 (100%)** reachable states. |

**Controls:**
- **C1 (Exactness & Null Control): PASS** — `0/8` false positives on independent 3-node null control; `max_abs_diff = 0.00e+00` on canonical deterministic `Φ > 0` controls across stock, profiled, and TV-preordered wrappers.
- **C2 (Site-Packages Immutability): PASS** — 77/77 `.py` files under `pyphi/` verified identical before and after the run.
- **C3 (Negative-`Φ` Order-Dependence Diagnostic):** Partition reordering changed returned negative `sia.phi` on **50/64 (78.1%)** of `Φ < 0` states (max discrepancy **3.428924 bits**) due to `shortcircuit_func=utils.is_falsy` (`pyphi/new_big_phi/__init__.py:386`).

---

## Experiment 1 — Call-Level Hot-Path Profile (`n = 3, 4, 5`)

Weighted phase shares across strongly connected, non-short-circuited `sia()` calls (full partition loop, from `results/hot_path_profile.csv`):

| System size | Full-loop calls | Median wall time | `evaluate_partition` | `apply_cut` (inside eval) | `repertoire` (inside eval) | `intrinsic_diff` (inside eval) | `system_state` | `partition_registry` | `is_strong` | MIP & cache |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `n = 3` (22 cuts) | 50 | 25.75 ms | **86.71%** | **59.55%** | 16.97% | 8.73% | 7.68% | 4.35% | 1.09% | 0.08% |
| `n = 4` (150 cuts) | 18 | 203.06 ms | **93.15%** | **65.46%** | 18.32% | 8.13% | 3.33% | 3.30% | 0.16% | 0.06% |
| `n = 5` (1,061 cuts) | 8 | 1,694.81 ms | **95.21%** | **67.29%** | 19.53% | 7.29% | 1.76% | 2.95% | 0.02% | 0.05% |

**Per-regime summary (231 total calls):**
- `deterministic` (37 calls: 23 full, 14 partition-short-circuited): median 26.71 ms; full-loop median `apply_cut` = 60.1%.
- `near_deterministic` (51 calls: 26 full, 21 partition-short-circuited): median 25.37 ms; full-loop median `apply_cut` = 59.5%.
- `stochastic_logistic` (30 calls: 3 full, 27 partition-short-circuited): median 16.95 ms; full-loop median `apply_cut` = 61.4%.
- `sparse_modular` (45 calls: 5 full, 30 `NO_STRONG_CONNECTIVITY` short-circuits, 10 partition-short-circuited): median 0.17 ms (0.163 ms on the 30 non-SC calls); full-loop median `apply_cut` = 65.5%.
- `near_identity_sticky` (30 calls: 5 full, 25 partition-short-circuited): median 15.58 ms; full-loop median `apply_cut` = 59.7%.
- `symmetric_tied` (38 calls: 14 full, 16 partition-short-circuited): median 16.28 ms; full-loop median `apply_cut` = 60.7%.

**`cProfile` top internal functions (stochastic logistic `n = 3, 4, 5`):** `pyphi/utils.py:np_hash`, `<frozen _collections_abc>:__eq__` / `__iter__` (driven by `FrozenMap` comparisons during `Subsystem` / `Node` construction inside `apply_cut`), `pyphi/tpm.py:ExplicitTPM.__init__`, and `pyphi/tpm.py:marginalize_out`.

---

## Experiment 2 — `config.PRECISION` Sensitivity Sweep (`PRECISION ∈ {4, 6, 8, 12}`)

Across 573 evaluations (191 states × 3 lower precision levels vs baseline `PRECISION = 12`, `results/precision_sweep.csv`):

| Regime | States | `> 1e-3` flips | `> 1e-9` changes | Partition flips | Tie-count changes | Max `|ΔΦ|` (bits) |
|---|---:|---:|---:|---:|---:|---:|
| `deterministic` | 31 | 0 (0.0%) | 0 | 0 | 0 | 0.000000 |
| `near_deterministic` | 44 | 0 (0.0%) | **6 (13.6%)** | **4 (9.1%)** | 0 | `8.295e-5` (`neardet_and_or_med_n3`, `110`, `P = 4`) |
| `near_identity_sticky` | 24 | 0 (0.0%) | **4 (16.7%)** | 0 | 0 | `7.480e-5` (`sticky_hub_n4`, `0010`, `P = 4`) |
| `sparse_modular` | 36 | 0 (0.0%) | 0 | 0 | 0 | 0.000000 |
| `stochastic_logistic` | 24 | 0 (0.0%) | 0 | 0 | 0 | 0.000000 |
| `symmetric_tied` | 32 | 0 (0.0%) | 0 | 0 | 0 | 0.000000 |

**Interpretation of H2 refutation:** `PRECISION` instability is not diffuse across generic TPMs—it is strictly localized to near-deterministic (`ε ≤ 1e-4`) and near-identity sticky (`λ = 0.95`) regimes where competing cuts' `normalized_phi` values approach `10^-PRECISION`. On these full-system forms, flips stayed at `O(10^-5)` bits; large `~1.0`-bit jumps occur specifically when a unidirectional cut and bidirectional cut with different `normalization_factor` values collide within `10^-PRECISION` (as on 2-node subsets of `code=307` at `ε = 1e-6`).

---

## Experiment 3 — Upstream Fix & Optimization Benchmarks

1. **Hoisting `subsystem.apply_cut(partition)` out of the per-direction loop (Exp 3e, new discovery):**
   - Across 38 SC states (`n = 3, 4, 5`): **1.37× overall median speedup** (`n = 3`: **1.32×**, `n = 4`: **1.41×**, `n = 5`: **1.18×**), with **`max_abs_diff = 0.00e+00`** on **100%** of states (including `Φ ≤ 0`).
2. **Post-check ascending-TV partition pre-ordering (Exp 3a):**
   - Exactness on `Φ > 0`: **`max_abs_diff = 0.00e+00`** across all 62/62 `Φ > 0` states (`n = 3, 4, 5`), with neutral `0.99×–1.00×` wall time.
   - On SC `Φ ≤ 0` states: median speedup **0.70×** (`n = 3`), **0.96×** (`n = 4`), **0.43×** (`n = 5`) because eager Python TV scoring over all 1,061 `n = 5` cuts costs more than evaluating the ~1–4 partitions that already short-circuit via negative `Φ`. This demonstrates that any upstream TV pre-ordering must be lazy or vectorized (e.g., scoring only low-cardinality unidirectional cuts first).
3. **`StateUnreachableError` `__reduce__` fix (Exp 3b):**
   - Stock PyPhi: **20/20 (100%)** corrupted under both `pickle.loads(pickle.dumps(err))` and `multiprocessing.Pool(2)` (e.g. `"The state The state (1, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`).
   - 2-line `__reduce__` returning `(type(self), (self.state,))`: **0/20 (0%)** corrupted on both.
4. **`config.VALIDATE_SUBSYSTEM_STATES = False` bypass (Exp 3c):**
   - Stock PyPhi: **20/20 (100%)** unreachable states still raised `StateUnreachableError` via `_backward_tpm`.
   - Guarded fallback: **0/20 (0%)** exceptions on unreachable states, and **`max_abs_diff = 0.00e+00`** on `cause_tpm` across **20/20 (100%)** reachable states.
5. **Subsystem cache retention (`CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = False`, Exp 3d):**
   - Tied `system_state` enumeration (25 cases on `symmetric_tied`): median **1.02×** (mean 1.03×, max 1.43×), `max_abs_diff = 0.00e+00`.
   - Repeated subset reuse (10 cases on `n = 3, 4`): median **1.10×** (mean 1.11×), `max_abs_diff = 0.00e+00`.
   - Explains H4 refutation: because `apply_cut()` constructs fresh `cut_subsystem` objects on every partition, parent-subsystem cache retention alone cannot bypass the 60%–67% `apply_cut` cost.
6. **Additional verified upstream defects:**
   - **Dead code at `pyphi/new_big_phi/__init__.py:350–352`**: `if partitions is None: filter_func = None; if partitions == "GENERAL":` can never execute (`partitions` is `None`; intended `partition_scheme == "GENERAL"`).
   - **`maximal_complex()` (`pyphi/new_big_phi/__init__.py:579–583`)**: returns `NullPhiStructure` (`has_node_indices = False`) on null networks and silently drops tied maximal complexes (1 dropped tie on symmetric 2-dyad network).

---

## Ranked PR-Ready Upstream PyPhi Impact Table

Full machine-readable table in `results/pyphi_audit.json`. All file paths are relative to `/workspace/obgs-venv/lib/python3.13/site-packages/`.

| Rank | PR ID | Category | File & Lines | Measured Impact | Risk / Backward Compatibility |
|---:|---|---|---|---|---|
| 1 | `PYPHI-PR-01` | Performance | `pyphi/new_big_phi/__init__.py:196–247` | Hoisting redundant 2× `apply_cut(partition)` out of per-direction loop yields **1.37× median speedup** (`1.41×` at `n = 4`, `max_abs_diff = 0.0`, 38 cases). | **Zero** — pure refactor; identical `cut_subsystem` for CAUSE & EFFECT. |
| 2 | `PYPHI-PR-02` | Correctness | `pyphi/new_big_phi/__init__.py:291–295, 398–406` | `PRECISION ∈ {4,6,8,12}` flips 13.6% of `near_deterministic` (4 partition flips) & 16.7% of `near_identity_sticky` states (and 1.0-bit jumps on uni/bi cut collisions). | **Medium** — touches MIP tie-breaking; add explicit tolerance option. |
| 3 | `PYPHI-PR-03` | Performance | `pyphi/new_big_phi/__init__.py:345–395` | Post-check ascending-TV pre-ordering is exact (`0.0` diff on 62/62 `Φ > 0` states), but eager Python scoring slows SC `Φ ≤ 0` (`0.43×` at `n = 5`); requires lazy/vectorized scoring. | **Low** on `Φ > 0` if lazy/vectorized; pair with PR-07 for `Φ < 0`. |
| 4 | `PYPHI-PR-04` | Performance | `pyphi/new_big_phi/__init__.py:410–411` | Retaining parent caches gives **1.02×–1.10×** (`max 1.43×`, `0.0` diff); should be paired with caching `cut_subsystem` across tied `system_state` calls. | **Low** — opt-in `clear_caches=False` parameter preserves default RAM. |
| 5 | `PYPHI-PR-05` | Bug | `pyphi/exceptions.py:13–19` | Fixes **20/20 (100%)** `StateUnreachableError` message corruption under `pickle` and `multiprocessing.Pool(2)` → **0/20 (0%)**. | **Zero** — 2-line `__reduce__` fix. |
| 6 | `PYPHI-PR-06` | Bug | `pyphi/subsystem.py:111–113`, `pyphi/tpm.py:697–699` | Fixes **20/20 (100%)** silent bypass of `VALIDATE_SUBSYSTEM_STATES = False` in `_backward_tpm` → **0/20 (0%)**, `0.0` diff on 20/20 reachable states. | **Low** — only triggers when validation is disabled and `normalization == 0`. |
| 7 | `PYPHI-PR-07` | Correctness | `pyphi/new_big_phi/__init__.py:386` | Partition reordering changes negative `sia.phi` on **50/64 (78.1%)** of `Φ < 0` states (up to **3.4289 bits**) via `shortcircuit_func=utils.is_falsy`. | **Low-Medium** — clamp negative `phi` to 0 before short-circuiting. |
| 8 | `PYPHI-PR-08` | Bug | `pyphi/new_big_phi/__init__.py:350–352` | Dead code `if partitions == "GENERAL":` inside `if partitions is None:` block prevents `is_disconnecting_partition` filter from ever running. | **Low** — 1-token typo fix (`partitions` → `partition_scheme`). |
| 9 | `PYPHI-PR-09` | Ergonomics | `pyphi/new_big_phi/__init__.py:579–583` | `maximal_complex()` returns `NullPhiStructure` (no `.node_indices`) on null networks and silently drops tied maximal complexes. | **Low** — return `NullSystemIrreducibilityAnalysis()` + additive tie API. |

---

## Reproduction

```bash
# Full benchmark (~133s)
/workspace/obgs-venv/bin/python org_frontier/studies/pyphi_state_space_cache_benchmark/run_benchmark.py --mode full

# Fast CI verification (~10s, does not overwrite results/)
/workspace/obgs-venv/bin/python ci/reproduce.py pyphi-state-space-cache-benchmark
```
