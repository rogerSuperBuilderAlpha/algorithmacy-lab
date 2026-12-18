# Pre-Registered Hypotheses: End-to-End Upstream PyPhi 4.0 PR Validation Suite

**Study key:** `pyphi_upstream_pr_suite_validation`  
**Branch:** `study/dec18-pyphi-pr-suite` (off `contrib`)  
**Date:** 2026-12-18  
**Environment:** `/workspace/obgs-venv/bin/python` (Python 3.13, PyPhi 4.0 commit `b78d0e342`, max `--jobs 2`, stub `graphillion` disclosed)  
**Immutability Constraint:** `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` is **never** modified on disk. All candidate upstream PR patches are implemented strictly as reversible in-memory context-managed monkey-patches inside `study.py`, verified by pre/post SHA-256 hashing of every `.py` file in site-packages `pyphi/`.

---

## 1. Motivation & Scope

Waves 5–6 of `algorithmacy-lab` uncovered a cluster of concrete, empirically reproduced performance bottlenecks, correctness bugs, and symmetry failures in PyPhi 4.0 (`b78d0e342`). Before opening upstream issues and pull requests against `wmayner/pyphi`, we validate the six highest-value upstream PRs **individually** and as a **combined stack** across a diverse corpus of real lab TPMs (`n = 3, 4, 5`), measuring exact numerical equivalence, bug-elimination rates, interaction safety, and multiplicative wall-clock speedup.

### Candidate Upstream PRs Under Validation

1. **PR-1 (`apply_cut` hoist):** `pyphi/new_big_phi/__init__.py:199-250` — hoist `subsystem.apply_cut(partition)` out of the per-direction (`CAUSE`/`EFFECT`) loop in `evaluate_partition()` and pass `cut_subsystem` into `integration_value()`.
2. **PR-2 (`StateUnreachableError.__reduce__`):** `pyphi/exceptions.py:13-19` — implement `__reduce__` returning `(type(self), (self.state,))` so pickling and `multiprocessing.Pool` do not double-format the error message or corrupt `.state`.
3. **PR-3 (`VALIDATE_SUBSYSTEM_STATES = False` guard):** `pyphi/subsystem.py:110-113` and `pyphi/tpm.py:697-699` — guard zero-normalization in `backward_tpm()` when `VALIDATE_SUBSYSTEM_STATES` is disabled so constructing a `Subsystem` on an unreachable state does not crash inside `_backward_tpm`.
4. **PR-4 (`infer_cm(atol=1e-12)`):** `pyphi/tpm.py:446-488` — add tolerance parameter `atol=1e-12` (via `not np.isclose(..., atol=atol, rtol=0.0)`) to `infer_edge` / `infer_cm` so floating-point roundoff in Markov powers `P^k` and conditioned TPMs does not inject spurious connectivity edges.
5. **PR-5 (Clamped early-exit `SHORTCIRCUIT_SIA` + canonical `maximal_complexes()`):** `pyphi/new_big_phi/__init__.py:345-413, 578-583` — clamp short-circuited `phi <= 0` SIA results to exact `0.0` (eliminating partition-order-dependent negative `sia.phi`) and provide canonical tie-preserving `maximal_complexes()` (eliminating silent tie drops and `NullPhiStructure` returns).
6. **PR-6 (Critical Bug Bundle):**
   - **`PYPHI-COL-06`** (`pyphi/new_big_phi/__init__.py:369-370`): evaluate all tied `system_state` `(cause, effect)` pairs and canonically select the maximizing `Φ_4` specification to eliminate positive-`Φ` symmetry breaks under exact node relabeling.
   - **`PYPHI-SHOCK-03`** (`pyphi/new_big_phi/__init__.py:291-295, 345-395`): validate `PRECISION = 9` / `12` against default `PRECISION = 6` on near-outage `q = 0.9999` TPMs where `PRECISION = 6` produces false-positive `Φ_4 > 0`.
   - **`PYPHI-ERG-01`** (`pyphi/parallel/__init__.py:68-80`): guard `shortcircuit_func is None` in `shortcircuit()` so `MapReduce(..., shortcircuit_func=None)` does not raise `TypeError` in sequential mode.

---

## 2. Benchmark Corpus (`n = 3, 4, 5`)

- **C-OUTAGE (`n = 4`):** Near-outage `Mediated_Star` and `Peer_Backup_Ring` at `q = 0.9999` (`shock P`, `freeze0` / `noise`) reproducing `PYPHI-SHOCK-03`.
- **C-SYM-ALGO (`n = 4`):** Exact-symmetry `Two_Independent_Algos` (`c = 0, e = 1`, `(F1, A1) ↔ (F2, A2)`) reproducing `PYPHI-COL-06`.
- **C-MACRO-PK (`n = 3, 4`):** Macro-timescale Markov powers `P^2, P^3` of sparse/modular networks with floating-point roundoff for `infer_cm` validation.
- **C-STICKY (`n = 3, 4`):** Near-identity sticky self-loop + weak cross-coupling networks.
- **C-SPARSE-MOD (`n = 3, 4, 5`):** Sparse modular, mediated triad/quad/pentad (`XOR`, `AND`, `COPY_MAJ`), plus planted weak-edge ladder `ε ∈ {1e-2, 1e-4, 1e-6, 1e-9, 1e-12, 1e-15}`.
- **C-UNREACH (`n = 3, 4`):** Deterministic `AND`/`OR`/`COPY` networks with guaranteed unreachable states for PR-2 and PR-3.

---

## 3. Pre-Registered Quantitative Hypotheses

- **H1 (PR-1 — `apply_cut` hoist):** Hoisting `subsystem.apply_cut(partition)` out of the per-direction loop achieves median wall-clock speedup **`>= 1.25×`** on `n = 4, 5` `sia()` calls with **`max_abs_diff == 0.0`** across **100%** of tested states (including `Φ <= 0`).
- **H2 (PR-2 — `StateUnreachableError.__reduce__`):** Adding `__reduce__` reduces pickle and `multiprocessing.Pool(2)` message-corruption rate from **`100%`** (`>= 20/20`) to **`0.0%`** (`0/20`), preserving exact `.state` and `str(err)`.
- **H3 (PR-3 — `VALIDATE_SUBSYSTEM_STATES = False` guard):** Guarding `backward_tpm` zero-normalization reduces unreachable-state `Subsystem` construction crashes under `VALIDATE_SUBSYSTEM_STATES = False` from **`100%`** to **`0.0%`**, with **`max_abs_diff == 0.0`** across **100%** of reachable states.
- **H4 (PR-4 — `infer_cm(atol=1e-12)`):** Eliminates **`100%`** of floating-point spurious edges on `C-MACRO-PK` and `C-SPARSE-MOD`, incurs **`0`** false negatives on planted weak edges down to **`1e-6`**, achieves **`>= 5.0×`** median `sia()` speedup on sparse/decoupled `n = 4, 5` forms vs `atol = 0` / all-ones CM, and produces **`0`** `Φ > 0` mismatches (`max_abs_diff == 0.0`).
- **H5 (PR-5 — Clamped early-exit + canonical `maximal_complexes()`):** Reduces `maximal_complexes` relabeling failures to **`0.0%`** (and `NullPhiStructure` hits to **`0`**), reduces negative-`Φ` relabeling failures to **`0.0%`**, produces **`0`** `Φ > 0` changes, and adds **`<= 5.0%`** median runtime overhead.
- **H6 (PR-6 — Critical Bug Bundle):**
  - `PYPHI-COL-06`: Canonical all-ties `system_state` selection reduces positive-`Φ` symmetry breaks on `Two_Independent_Algos` from **`> 0`** to **`0.0%`** (`max_sym_err == 0.0`).
  - `PYPHI-SHOCK-03`: Raising `PRECISION` from `6` to `9` (and `12`) eliminates **`100%`** of false-positive `Φ_4 > 0` artifacts at `q = 0.9999`.
  - `PYPHI-ERG-01`: Guarding `shortcircuit_func is None` reduces `MapReduce(..., shortcircuit_func=None)` sequential `TypeError` rate from **`100%`** to **`0.0%`**.
- **H7 (Combined Stack PR-1..PR-6):** Activating all six PRs simultaneously produces **`0`** interaction errors, preserves `Φ > 0` with **`max_abs_diff == 0.0`** on all non-tied positive states (while restoring exact positive-`Φ` symmetry on tied states), achieves **`0.0%`** relabeling/pickle/crash failures across the suite, and delivers **`>= 1.50×`** combined wall-clock speedup over baseline across the full timing corpus (and **`>= 10.0×`** on sparse/macro-timescale forms).

---

## 4. Pre-Registered Controls

- **C1 (Site-packages SHA-256 immutability):** Every `.py` file under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` has identical SHA-256 before and after execution (`0` modified, `0` added, `0` removed).
- **C2 (Patch reversibility):** Exiting the in-memory patch context restores every monkey-patched attribute/function to its exact original Python object (`is`).
- **C3 (Baseline bug reproduction):** Every targeted bug (PR-2..PR-6) is positively reproduced under unpatched baseline in the same run before evaluating the patched fix.
- **C4 (Null/disconnected control):** Disconnected networks return `Φ == 0.0` under baseline, every individual PR, and the combined stack.
- **C5 (Determinism control):** Repeated combined-stack evaluations yield bit-identical `Φ` (`max_abs_diff == 0.0`).
