# Pre-registered Hypotheses — PyPhi 4.0 Parallel, Cache, Config, JSON, Validation, and Actual-Causation Audit

- **Study**: `org_frontier/studies/pyphi_parallel_cache_config_audit/`
- **Target**: PyPhi 4.0 (`feature/iit-4.0`, pinned commit `b78d0e342`) running under `/workspace/obgs-venv/bin/python` (Python 3.13)
- **Environment disclosures**:
  - `graphillion` is a minimal stub (`setset` raises `RuntimeError`); whole-system `sia`, `ces`, `AnalyticalRelations`, `conf`, `cache`, `jsonify`, `validate`, and `actual` do not depend on `graphillion`.
  - `ray` is not installed (`pyphi.deferred.ray.NO_RAY == True`); `tblib` is installed, so `pyphi.compute.parallel.MapReduce` (multiprocessing) is runnable with max 2 workers (`NUMBER_OF_CORES = 2`).
  - `site-packages/pyphi/` is **never modified on disk**; all patch prototypes are reversible in-memory monkeypatches verified by full SHA-256 manifests before and after execution.
- **Status**: Pre-registered prior to running any audit probes (Commit 1 on `study/dec18-pyphi-parallel-cache-audit`).

---

## Scope

Systematic, empirically grounded software-engineering audit of five PyPhi 4.0 subsystems plus reversible upstream PR patch prototypes:

1. `pyphi/parallel/` & `pyphi/compute/parallel.py` — Ray optional-dependency behavior, `MapReduce` sequential vs. 2-worker multiprocessing determinism, pickling/serialization of IIT-4.0 objects, and worker overhead on `n = 2..4`.
2. `pyphi/conf.py` — `config.override()` context manager & decorator state leaks, shallow snapshot mutation leaks, and spurious `on_change` warnings.
3. `pyphi/cache/` — `@cache()` mutable default dict collisions, `maxmem` `None`-caching miss bug, and stale `Subsystem` cache invalidation across config mutations (`PRECISION`, `REPERTOIRE_DISTANCE`, `PARTITION_TYPE`, `DISTINCTION_PHI_NORMALIZATION`).
4. `pyphi/jsonify.py` — `dumps`/`loads` round-trip fidelity across 8 core IIT-4.0 object types, `_loadable_models()` class-name collisions, and NumPy scalar coverage.
5. `pyphi/validate.py` — Edge cases in TPM, CM, state, and reachability validation (`NaN`, float tolerance, CM/TPM mismatches, non-binary inputs).
6. `pyphi/actual.py` — Actual-causation API compatibility on `feature/iit-4.0` (`Transition`, `find_actual_cause`, `find_actual_effect`, `directed_account`, `account`, `sia`) + reversible in-memory patch prototypes.

---

## Controls (`C1`–`C3`)

- **C1 (On-disk integrity)**: SHA-256 over every `.py` file under `site-packages/pyphi/` before and after the full audit (including patch prototypes) has `0` changed, added, or deleted files.
- **C2 (Sequential determinism)**: Two independent sequential runs of `new_big_phi.sia` and `new_big_phi.phi_structure` (with `RELATION_COMPUTATION="ANALYTICAL"`) on the canonical `n = 2..4` probe corpus produce `max_phi_drift == 0.0` and identical partitions and distinction counts.
- **C3 (Config baseline restoration)**: At audit completion, `pyphi.config.to_dict()` matches the initial baseline snapshot captured at startup (after any intentional leak probe explicitly restores the mutated dict).

---

## Pre-registered Falsifiable Hypotheses (`H1`–`H6`)

### H1 — Parallel Execution, Pickling, and Worker Overhead (`pyphi/parallel/` & `pyphi/compute/parallel.py`)
- **Prediction**:
  1. With `NO_RAY == True`, setting `config.PARALLEL = True` emits a `MissingOptionalDependenciesWarning` yet calling `new_big_phi.sia()` still raises `MissingOptionalDependenciesError`.
  2. Running `pyphi.compute.parallel.MapReduce` with `parallel=True` (`NUMBER_OF_CORES = 2`) vs. `parallel=False` on `n = 2..4` `sia` workloads produces bit-identical `sia.phi` values (`max_drift == 0.0`) on all picklable tasks, while incurring positive multiprocessing overhead (`t_parallel > t_sequential`) on `n <= 3`.
  3. Standard `pickle.dumps`/`pickle.loads` fails on `>= 2` core IIT-4.0 object types (among `Network`, `Subsystem`, `SystemIrreducibilityAnalysis`, `PhiStructure`, `CauseEffectStructure`, `RelationFace`, `Concept`, `RepertoireIrreducibilityAnalysis`).
- **Decision rule**: Supported (`S`) iff (1), (2), and (3) all hold; otherwise Refuted (`R`).

### H2 — `config.override()` State Leaks, Decorator Staleness, and Spurious Warnings (`pyphi/conf.py`)
- **Prediction**:
  1. Mutating a dict-valued config option in-place (e.g., `config.PARALLEL_CUT_EVALUATION["parallel"] = True` or `config.RAY_CONFIG["num_cpus"] = 2`) inside `with config.override(PROGRESS_BARS=False):` leaks permanently after exiting the block because `Config.snapshot()` uses a shallow `copy()`.
  2. Exiting `with config.override(PROGRESS_BARS=False):` emits a spurious `PyPhiWarning` about `DISTINCTION_PHI_NORMALIZATION` caching even though `DISTINCTION_PHI_NORMALIZATION` was never modified, because `_override.__exit__` unconditionally re-assigns every config option via `load_dict(self.initial_values)`.
  3. Using `@config.override(PRECISION=6)` as a function decorator captures `initial_values` in `__init__` (at decoration time) rather than `__enter__` (at call time), so mutating an unrelated option (e.g., `config.SHORTCIRCUIT_SIA = False`) between decoration and invocation is silently clobbered back to its decoration-time value when the decorated function returns.
- **Decision rule**: Supported (`S`) iff all three defects (1), (2), and (3) reproduce; otherwise Refuted (`R`).

### H3 — Cache Key Collisions, `None`-Caching Misses, and Stale Config Invalidation (`pyphi/cache/`)
- **Prediction**:
  1. Two distinct functions decorated with bare `@pyphi.cache.cache()` share the same mutable default dict `cache={}`, causing a call to the second function with an argument previously passed to the first to return the first function's cached value (silent cross-function corruption).
  2. Under `@pyphi.cache.cache(cache={}, maxmem=50)`, a function returning `None` records `hits == 0` on repeated identical calls because the `maxmem` branch checks `if result is not None:` instead of a unique sentinel.
  3. Mutating `config.REPERTOIRE_DISTANCE` or `config.DISTINCTION_PHI_NORMALIZATION` on an existing `Subsystem` without manually calling `subsystem.clear_caches()` returns stale cached `cause_repertoire`/`find_mice` outputs that differ from a freshly constructed `Subsystem` under the mutated config.
- **Decision rule**: Supported (`S`) iff all three defects (1), (2), and (3) reproduce; otherwise Refuted (`R`).

### H4 — `pyphi/jsonify.py` Round-Trip Fidelity and Schema Collisions
- **Prediction**:
  1. Across 8 core IIT-4.0 object classes (`Network`, `Subsystem`, `new_big_phi.SystemIrreducibilityAnalysis`, `PhiStructure`, `CauseEffectStructure`, `NullPhiStructure`, `Concept`, `RepertoireIrreducibilityAnalysis`), at least `4 / 8` fail `jsonify.dumps` → `jsonify.loads` round-trip fidelity (raising an exception or returning an unequal / wrong-class object).
  2. `jsonify._loadable_models()` suffers a `__name__` collision in which `pyphi.new_big_phi.SystemIrreducibilityAnalysis` overwrites `pyphi.models.SystemIrreducibilityAnalysis`.
  3. `jsonify.dumps()` fails with `TypeError` on NumPy scalar types outside `(np.int32, np.int64, np.float64)` (specifically `np.bool_`, `np.float32`, `np.int8`).
- **Decision rule**: Supported (`S`) iff (1) `>= 4/8` failures, (2) class collision, and (3) NumPy scalar failure all hold; otherwise Refuted (`R`).

### H5 — `pyphi/validate.py` Input Validation Edge Cases
- **Prediction**:
  1. `validate.network()` silently accepts a `Network` whose `cm` contradicts its `tpm` (both a false-zero `cm` omitting an active causal edge and a false-one `cm` declaring an absent edge).
  2. `validate.network()` / `ExplicitTPM.validate()` silently accepts an SBN TPM containing `np.nan` without raising `ValueError` (because `tpm < 0` and `tpm > 1` both evaluate to `False` for `NaN`).
  3. Additionally, we measure and log (without gating H5) exact behavior on `1.0 + 1e-15`, `-1e-15`, non-binary/3-state TPMs, `bool`/`float` state tuples, and `state_reachable` near-zero probabilities.
- **Decision rule**: Supported (`S`) iff both (1) CM/TPM mismatch acceptance and (2) `NaN` TPM silent acceptance reproduce; otherwise Refuted (`R`).

### H6 — `pyphi/actual.py` Compatibility on `feature/iit-4.0` & Reversible In-Memory Patches
- **Prediction**:
  1. On PyPhi 4.0 (`b78d0e342`), at least `1` core `pyphi.actual` entry point (among `Transition`, `find_actual_cause`, `find_actual_effect`, `directed_account`, `account`, `sia`) raises an unhandled exception on a valid canonical `n = 2..3` state transition due to IIT-3.0 → 4.0 API drift.
  2. At least `5` reversible in-memory patch prototypes (never writing to `site-packages/pyphi/`) eliminate their targeted defects across `conf.py`, `cache/__init__.py`, `jsonify.py`, `validate.py`, and `actual.py` while maintaining `C1 == PASS`.
- **Decision rule**: Supported (`S`) iff (1) `>= 1` `actual.py` entry-point failure AND (2) `>= 5` verified reversible patches with `C1 == PASS`; otherwise Refuted (`R`).
