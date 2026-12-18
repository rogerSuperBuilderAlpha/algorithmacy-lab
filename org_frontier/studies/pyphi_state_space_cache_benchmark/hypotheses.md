# Hypotheses — PyPhi 4.0 Hot-Path Performance, Precision Sensitivity & Upstream PR Benchmark Suite (`n = 3, 4, 5`)

**Study slug:** `pyphi_state_space_cache_benchmark`  
**Branch:** `study/dec17-pyphi-perf-profile`  
**Date:** 2026-12-17  
**Software:** PyPhi 4.0 pinned at `b78d0e342` (`/workspace/obgs-venv/bin/python`, Python 3.13, stub `graphillion` disclosed)

---

## Experimental Scope

We construct a reproducible benchmark and profiling suite of PyPhi 4.0 (`b78d0e342`) across **6 real organizational TPM regimes** for `n = 3, 4, 5`:

1. **`deterministic`** — strongly connected deterministic organizational forms (cyclic, threshold, and parity gates; `ε = 0`).
2. **`near_deterministic`** — same organizational forms perturbed by tiny execution noise `ε = 1e-4`.
3. **`stochastic_logistic`** — continuous logistic-threshold organizational TPMs (`β ∈ {1.5, 3.0}`, strictly positive support).
4. **`sparse_modular`** — weakly coupled, modular, and non-strongly-connected (disconnected / unidirectional) structures.
5. **`near_identity_sticky`** — high-inertia sticky organizational routines (`λ = 0.95` self-persistence + `0.05` peer coupling).
6. **`symmetric_tied`** — permutation-symmetric and self-dual forms (XOR, majority, ring symmetries) with dense `system_state` and MIP ties.

All experiments run without modifying any file in `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`. Upstream fixes and optimizations are evaluated strictly via standalone comparison wrappers and scoped runtime monkey-patches.

---

## Falsifiable Quantitative Hypotheses

### H1 — Call-Level Hot-Path Concentration across `n = 3, 4, 5`
Across strongly connected, non-short-circuited `pyphi.new_big_phi.sia()` evaluations (pooled across regimes), `evaluate_partition` (partition cut application, repertoire / forward-repertoire evaluation, and intrinsic difference) accounts for **≥ 65%** of total `sia()` wall time at `n = 4` and **≥ 80%** at `n = 5`, whereas `connectivity.is_strong` accounts for **< 5%**. Conversely, on non-strongly-connected `sparse_modular` subsystems, `connectivity.is_strong` short-circuits **100%** of calls in **< 0.5 ms** median wall time.

### H2 — `config.PRECISION` Sensitivity & Jump Discontinuities
Sweeping `pyphi.config.PRECISION ∈ {4, 6, 8, 12}` across all 6 regimes (`n = 3, 4`) produces a material `Φ` discrepancy (`|Φ(P) - Φ(12)| > 1e-3` bits) on **≥ 10%** of `near_deterministic` (`ε = 1e-4`) and `near_identity_sticky` (`λ = 0.95`) states, including at least one jump discontinuity **≥ 0.25 bits** driven by a partition-winner flip in `sia_minimization_key` (`pyphi/new_big_phi/__init__.py:291–295`). By contrast, `deterministic` (`ε = 0`) forms exhibit **0%** flips across all four `PRECISION` settings.

### H3 — Post-Check Ascending-TV Partition Pre-Ordering Speedup & Exactness
Applying ascending directional-cut total-variation (TV) partition pre-ordering strictly *after* `connectivity.is_strong()` and `_has_no_cause_or_effect()` achieves **≥ 1.5×** median wall-clock speedup on strongly connected `Φ ≤ 0` states at `n = 4` and **≥ 2.5×** at `n = 5`, while maintaining exact agreement (**`max_abs_diff = 0.0`**, within `1e-12`) on **100%** of strictly positive (`Φ > 0`) states.

### H4 — Subsystem & Repertoire Cache Retention across Repeated Evaluations
Disabling `config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA` and reusing `Subsystem` / repertoire caches across tied-`system_state` evaluations and repeated subset `sia` evaluations on the same `Network` yields **≥ 1.25×** wall-clock speedup on `symmetric_tied` and multi-tied-state forms (`n = 3, 4, 5`), with **`max_abs_diff = 0.0`** on **100%** of evaluated states.

### H5 — `StateUnreachableError` Pickling Defect & Minimal Fix
On unreachable states, stock PyPhi `StateUnreachableError` (`pyphi/exceptions.py:13–19`) corrupts its error message on **100%** of `pickle.loads(pickle.dumps(err))` and `multiprocessing` worker round-trips (double-wrapping `"The state The state ... cannot be reached..."`). Adding a 2-line `__reduce__` returning `(type(self), (self.state,))` restores exact `str(err)` and `err.state` fidelity on **100%** of round-trips.

### H6 — `VALIDATE_SUBSYSTEM_STATES = False` Silent Bypass Verification
Setting `pyphi.config.VALIDATE_SUBSYSTEM_STATES = False` still raises `StateUnreachableError` on **100%** of unreachable-state `Subsystem(net, state, nodes)` calls because `Subsystem.__init__` (`pyphi/subsystem.py:113`) unconditionally calls `_backward_tpm()` (`pyphi/tpm.py:697–699`). A guarded `_backward_tpm` fallback when validation is disabled eliminates the unexpected exception on **100%** of unreachable-state calls while preserving identical `cause_tpm` (`max_abs_diff = 0.0`) on **100%** of reachable states.

---

## Controls

- **C1 (Exactness & Null Control):** On canonical `n = 3` reference systems (independent 3-node null control with `Φ = 0` and strongly connected deterministic cyclic `COPY` / `XOR` controls with `Φ > 0`), every profiled and optimized wrapper matches stock PyPhi `sia.phi` to `max_abs_diff ≤ 1e-12` on `Φ > 0` states and produces `0` false positives on independent null controls.
- **C2 (Site-Packages Immutability Control):** SHA-256 digests of all inspected files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` are recorded before and after the run to verify zero files were mutated.
- **C3 (Negative-`Φ` Order-Dependence Diagnostic):** Partition-reordering comparisons explicitly separate `Φ > 0` exactness from `Φ ≤ 0` states, logging any order-dependent change in negative `sia.phi` caused by `shortcircuit_func=utils.is_falsy` (`pyphi/new_big_phi/__init__.py:386`).
