# Findings — PyPhi 4.0 Parallel, Cache, Config, JSON, Validation, and Actual-Causation Audit

- **Study**: `org_frontier/studies/pyphi_parallel_cache_config_audit/`
- **Target**: PyPhi 4.0 (`feature/iit-4.0`, commit `b78d0e342`), Python 3.13 (`/workspace/obgs-venv/bin/python`)
- **Disclosures**: `graphillion` is a minimal stub (`setset` raises `RuntimeError`; unused by these subsystems); `ray` is not installed (`NO_RAY == True`); `site-packages/pyphi/` was never modified on disk (`C1 == PASS`, 77 `.py` files SHA-256 identical).
- **Runtime**: Full audit `43.75 s` (`--quick` verified under `ci/reproduce.py`).

---

## Executive Summary & Verdict Tally

- **Controls**:
  - `C1` (on-disk SHA-256 integrity across 77 `.py` files): **PASS** (`0` changed files)
  - `C2` (sequential determinism across 4 canonical `n = 2..4` systems): **PASS** (`max_phi_drift = 0.0`, identical partitions & distinction counts)
  - `C3` (baseline config restored): **PASS** (`0` diff keys)
- **Hypotheses (`tally: H1 R, H2 S, H3 R, H4 R, H5 S, H6 S`)**:
  - **H1 (`R`)**: Multiprocessing `MapReduce` (`NUMBER_OF_CORES=2`) is bit-exact (`max_phi_diff = 0.0`) with `8.77×` (`n=2`), `5.30×` (`n=3`), and `1.44×` (`n=4`) overhead, and `2/9` core objects fail `pickle` (`PhiStructure` silently breaks `==`; `RelationFace` raises `ValueError: phi keyword argument is required`). However, setting `config.PARALLEL = True` with `NO_RAY == True` emits `MissingOptionalDependenciesWarning` yet **silently stays sequential** in `new_big_phi.sia()` (`sia_err = False`), refuting part (1) of H1. Calling `pyphi.parallel.MapReduce(..., parallel=True)` directly does raise `MissingOptionalDependenciesError`.
  - **H2 (`S`)**: All three `config.override()` defects reproduced: (1) shallow `Config.snapshot()` leaks dict mutations (`RAY_CONFIG`, `PARALLEL_CUT_EVALUATION`) permanently after exit; (2) exiting `with config.override(PROGRESS_BARS=False):` emits a spurious `PyPhiWarning` about `DISTINCTION_PHI_NORMALIZATION`; (3) `@config.override(...)` captures `initial_values` at decoration time and silently clobbers unrelated options mutated before invocation.
  - **H3 (`R`)**: Bare `@pyphi.cache.cache()` suffers silent cross-function corruption via mutable default `cache={}`, and `maxmem > 0` never caches `None` (`hits=0, misses=3`). However, IIT 4.0 `Subsystem` no longer has a `_mice_cache` attribute, so `find_mice()` is not stale across config mutations—refuting part (3) while revealing that `on_change_distinction_phi_normalization` warns about a removed cache and that `REPERTOIRE_DISTANCE="KLD"` crashes `repertoire_distance()` with `TypeError`.
  - **H4 (`R`)**: `jsonify._loadable_models()` collides `new_big_phi.SystemIrreducibilityAnalysis` over `models.SystemIrreducibilityAnalysis`, and all 3 NumPy scalars (`np.bool_`, `np.float32`, `np.int8`) fail `jsonify.dumps()` with `TypeError`. Only `2/8` core objects failed round-trip (`PhiStructure` → `TypeError`, `NullPhiStructure` → `KeyError: '_ties'`), below our pre-registered `>= 4/8` threshold, though `new_big_phi.SystemIrreducibilityAnalysis`, `CauseEffectStructure`, `Concept`, and `RIA` emitted 4–11 tie-loss `PyPhiWarning`s each.
  - **H5 (`S`)**: `validate.network()` silently accepts both false-zero and false-one contradictory `cm`/`tpm` pairs and silently accepts `np.nan` in SBN TPMs (while rejecting `np.inf`, `1.0 + 1e-15`, and `-1e-15` with `ValueError`). `validate.node_states()` also accepts `(0.0, 1.0, True)`, and `VALIDATE_SUBSYSTEM_STATES = False` still raises `StateUnreachableError`.
  - **H6 (`S`)**: `4/6` `pyphi.actual` entry points (`directed_account(CAUSE)`, `directed_account(EFFECT)`, `account`, `sia`) crash 100% of the time (`12/12` calls across `n2_xor`, `n3_xor`, `n3_maj`) with `IndexError: invalid index to scalar variable.` at `pyphi/actual.py:291`. All `6/6` reversible in-memory patch prototypes passed with `C1 == PASS`.

---

## Detailed Probe Results

### 1. Parallel Execution & Pickling (`results/parallel_benchmark.csv`, `results/jsonify_pickle_matrix.csv`)

| `n` | States | Workers | `t_seq` (s) | `t_par` (s) | Overhead | `max_phi_diff` | Partitions equal |
|---:|---:|---:|---:|---:|---:|---:|:---:|
| 2 | 4 | 2 | 0.0686 | 0.6016 | 8.766× | 0.0 | True |
| 3 | 8 | 2 | 0.2552 | 1.3522 | 5.298× | 0.0 | True |
| 4 | 8 | 2 | 1.4185 | 2.0451 | 1.442× | 0.0 | True |

- **Pickle**: `7/9` objects round-tripped with `eq == True` (`Subsystem` serialized to `55,935` bytes including its repertoire caches). `PhiStructure` unpickled without error (`5,370` bytes) but failed `ps == ps2` (`False`, via `AnalyticalRelations`); `RelationFace` failed `pickle.loads` with `ValueError: phi keyword argument is required`.

### 2. `config.override()` (`pyphi/conf.py:177, 276, 307-320`)
- In-place mutations to `config.RAY_CONFIG` and `config.PARALLEL_CUT_EVALUATION` leaked permanently after exiting `with config.override(PROGRESS_BARS=False):`.
- Exiting `with config.override(PROGRESS_BARS=False):` emitted 1 spurious `PyPhiWarning` about `DISTINCTION_PHI_NORMALIZATION`.
- Invoking a function decorated with `@config.override(PRECISION=6)` after flipping `config.SHORTCIRCUIT_SIA` silently reverted `SHORTCIRCUIT_SIA` to its decoration-time value.

### 3. Cache & Config Mutations (`pyphi/cache/__init__.py:21, 61-74`)
- Bare `@pyphi.cache.cache()` returned `('A', 99)` from `fn_b(99)` (mutable default `cache={}`).
- `@pyphi.cache.cache(cache={}, maxmem=50)` returned `CacheInfo(hits=0, misses=3, currsize=1)` on a function returning `None`.
- `Subsystem` has no `_mice_cache` in IIT 4.0 (`subsystem_has_mice_cache = False`); mutating `DISTINCTION_PHI_NORMALIZATION`, `PARTITION_TYPE`, and `PRECISION` produced `0.0` stale drift, whereas setting `REPERTOIRE_DISTANCE = "KLD"` crashed with `TypeError: kld() got an unexpected keyword argument 'direction'` (`pyphi/metrics/distribution.py:731-739`) and `"IIT_4.0_SMALL_PHI"` crashed with `IndexError`.

### 4. `jsonify` Round-Trip Matrix (`results/jsonify_pickle_matrix.csv`)
- **Failed (`2/8`)**: `PhiStructure` (`TypeError: 'AnalyticalRelations' object is not iterable`), `NullPhiStructure` (`KeyError: '_ties'`).
- **Succeeded with tie-loss warnings**: `new_big_phi.SystemIrreducibilityAnalysis` (11 warnings), `CauseEffectStructure` (8), `Concept` (8), `RepertoireIrreducibilityAnalysis` (4).
- **Schema collision**: `jsonify._loadable_models()["SystemIrreducibilityAnalysis"]` is `pyphi.new_big_phi.SystemIrreducibilityAnalysis`, silently overwriting `pyphi.models.SystemIrreducibilityAnalysis`.
- **NumPy scalars**: `np.bool_`, `np.float32`, `np.int8` all raised `TypeError` in `jsonify.dumps()`.

### 5. `validate.py` Matrix (`results/validate_matrix.csv`)
- **Silently accepted**: `false_zero_cm`, `false_one_cm`, `nan_tpm`, `float_bool_state` (`(0.0, 1.0, True)`).
- **Rejected**: `inf_tpm`, `hi_1e-15_tpm` (`1.0 + 1e-15`), `lo_-1e-15_tpm` (`-1e-15`), `nonbinary_3state_tpm`, and `unreachable_with_flag_false` (`StateUnreachableError` even with `VALIDATE_SUBSYSTEM_STATES = False`).

### 6. `actual.py` & Ranked Upstream PR Candidates (`results/pyphi_audit.json`)

| Rank | ID | Severity | Location | Summary | Patch Verified |
|---:|---|---|---|---|---|
| 1 | `PYPHI-PCCA-01` | Critical | `pyphi/actual.py:291` | `directed_account`, `account`, `sia` crash (`12/12`) with `IndexError` on shape-`(1,)` empty-purview repertoire | `PATCH-01` **PASS** (`sia.alpha = 4.7040`) |
| 2 | `PYPHI-PCCA-02` | High | `pyphi/conf.py:177,276,307-320` | `config.override()` leaks dict mutations, emits spurious `PyPhiWarning`, clobbers options as decorator | `PATCH-02` **PASS** |
| 3 | `PYPHI-PCCA-03` | High | `pyphi/cache/__init__.py:21,61-74` | `@cache()` mutable default `cache={}` collides across functions; `maxmem` never caches `None` | `PATCH-03` **PASS** |
| 4 | `PYPHI-PCCA-04` | High | `pyphi/jsonify.py:55-97,139-143` | `jsonify` crashes on `PhiStructure`, `NullPhiStructure`, `np.bool_`/`float32`/`int8`; class-name collision | `PATCH-04` **PASS** |
| 5 | `PYPHI-PCCA-05` | High | `pyphi/tpm.py` & `pyphi/validate.py:77` | `validate.network()` silently accepts `NaN` TPMs and contradictory `cm`/`tpm` | `PATCH-05` **PASS** |
| 6 | `PYPHI-PCCA-06` | Medium | `pyphi/metrics/distribution.py:731-739` | `repertoire_distance()` crashes with `TypeError` on 2-arg measures like `KLD` | `PATCH-06` **PASS** (`phi = 0.7136`) |
| 7 | `PYPHI-PCCA-07` | Medium | `pyphi/conf.py` & `pyphi/parallel/__init__.py` | `config.PARALLEL=True` with `NO_RAY` warns yet silently runs sequentially; `PhiStructure` pickle breaks `==` | Logged |
