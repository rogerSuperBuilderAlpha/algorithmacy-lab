# Inside PyPhi 4.0's Plumbing: Actual Causation Crashes, Config Leaks, Cache Collisions, and Six Tested Fixes

When you run thousands of Integrated Information Theory calculations in a row, the math is only half the story. The other half is the software plumbing around it: parallel execution, caching, configuration overrides, JSON serialization, input validation, and the actual-causation module.

We ran a dedicated software-engineering audit of those five subsystems in PyPhi 4.0 (`feature/iit-4.0`, pinned commit `b78d0e342`) without touching a single file in `site-packages/pyphi/` on disk (verified by SHA-256 across all 77 `.py` files before and after). Every hypothesis was pre-registered before running a single probe, and six minimal fixes were verified in memory.

## The Headline Bug: Actual Causation Crashes on Every Account Call

Across every canonical 2-node and 3-node network we tested (`n2_xor`, `n3_xor`, `n3_maj`), `pyphi.actual.directed_account()`, `pyphi.actual.account()`, and `pyphi.actual.sia()` crashed 100% of the time (12 of 12 calls) with:

```
IndexError: invalid index to scalar variable.
```

The root cause at `pyphi/actual.py:291` is a clean two-line mismatch from the IIT 3.0 → 4.0 transition: for an empty purview `()`, `Subsystem.repertoire()` now returns a 1-element array of shape `(1,)`, and `Transition.state_probability()` indexes it with an `N`-element tuple `(0, 0, 0)`. Returning `float(np.asarray(repertoire).item())` when the purview is empty (`PATCH-01`) immediately restores `directed_account`, `account`, and `sia` (`sia.alpha = 4.7040` on `n3_xor`).

## Three Bugs Inside `config.override()`

Researchers rely on `with config.override(...):` to isolate experiment settings. In `pyphi/conf.py`, we confirmed three distinct bugs:

1. **Silent dict leaks**: `Config.snapshot()` uses a shallow `copy()`, so mutating a dictionary option like `config.RAY_CONFIG` or `config.PARALLEL_CUT_EVALUATION` inside an `override()` block leaks out permanently after the block exits.
2. **Spurious warnings on every exit**: `_override.__exit__` calls `load_dict(self.initial_values)` across all ~60 options unconditionally, firing `on_change` callbacks for options you never touched—including a `PyPhiWarning` about `DISTINCTION_PHI_NORMALIZATION`.
3. **Decorator clobbering**: `@config.override(...)` snapshots the config at *decoration time* (`__init__`) instead of *call time* (`__enter__`). Any unrelated option changed between decorating a function and calling it gets silently reverted when the function returns.

Deep-copying in `snapshot()`, capturing in `__enter__()`, and skipping no-op writes in `Option.__set__()` (`PATCH-02`) fixes all three.

## Cache Collisions, `None` Misses, and Broken Distance Measures

In `pyphi/cache/__init__.py`:
- Bare `@pyphi.cache.cache()` uses a mutable default argument `cache={}`, so two completely different decorated functions share the same dictionary and return each other's cached values.
- Under `maxmem > 0`, the wrapper tests `if result is not None:` instead of a sentinel object, so functions returning `None` record `hits = 0, misses = 3` on repeated calls.

One pre-registered prediction was cleanly **refuted**: we expected `Subsystem` to return stale MICE values after config mutations, as `conf.py`'s warning claims. In fact, IIT 4.0's `Subsystem` no longer has a `_mice_cache` attribute—meaning the warning is outdated. While probing config mutations, we also uncovered that setting `config.REPERTOIRE_DISTANCE = "KLD"` crashes `find_mice()` with `TypeError` because `pyphi/metrics/distribution.py:731-739` never falls back to a 2-argument `func(r1, r2)` call (`PATCH-06` fixes this).

## Serialization, Validation, and Parallel Execution

- **Validation (`pyphi/validate.py`, `pyphi/tpm.py`)**: `pyphi.Network()` silently accepts `np.nan` inside a transition probability matrix (because `nan < 0` and `nan > 1` are both `False`) and silently accepts connectivity matrices that contradict the TPM. Rejecting non-finite values in `ExplicitTPM.validate()` (`PATCH-05`) closes the `NaN` hole.
- **JSON serialization (`pyphi/jsonify.py`)**: `_loadable_models()` keys by `cls.__name__`, so `new_big_phi.SystemIrreducibilityAnalysis` silently overwrites `models.SystemIrreducibilityAnalysis`. `NullPhiStructure` crashes with `KeyError: '_ties'`, `PhiStructure` crashes on `AnalyticalRelations`, and `np.bool_`, `np.float32`, and `np.int8` all raise `TypeError`.
- **Parallel execution (`pyphi/parallel/`, `pyphi/compute/parallel.py`)**: With Ray absent (`NO_RAY == True`), setting `config.PARALLEL = True` warns yet silently runs `sia()` sequentially. Meanwhile, legacy 2-worker multiprocessing `MapReduce` is bit-exact (`max_phi_diff = 0.0`) on `n = 2..4`, with `8.77×` (`n=2`), `5.30×` (`n=3`), and `1.44×` (`n=4`) worker overhead.

All 6 reversible patches passed with zero on-disk changes, and the full audit harness, CSV matrices, and ranked upstream PR table live in [`org_frontier/studies/pyphi_parallel_cache_config_audit/`](../../org_frontier/studies/pyphi_parallel_cache_config_audit/).
