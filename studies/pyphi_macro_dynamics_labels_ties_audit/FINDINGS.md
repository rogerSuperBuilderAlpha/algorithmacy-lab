# Findings: Dedicated PyPhi 4.0 Upstream Audit (`macro.py`, `dynamics.py`, `compositional_state.py`, `labels.py`, `resolve_ties.py`, `registry.py`, `examples.py`, `network_generator/`, `data_structures/`)

- **Study directory:** `studies/pyphi_macro_dynamics_labels_ties_audit/`
- **Target PyPhi build:** PyPhi 4.0 (commit `b78d0e342`), Python 3.13.5, NumPy 2.5.5, pandas 3.1.2
- **Reproduce command:** `PYPHI_WELCOME_OFF=yes python studies/pyphi_macro_dynamics_labels_ties_audit/audit.py`
- **Runtime:** ~1.3 s (deterministic, single-process, zero disk mutations)

---

## Executive Summary

All **11/11** pre-registered PyPhi 4.0 defects (`PYPHI-MDLT-01` through `PYPHI-MDLT-11`) reproduced empirically across **76/76** baseline probes on unmodified PyPhi 4.0 (`b78d0e342`). Every defect was resolved cleanly by its individual reversible in-memory context-manager patch (**76/76** passed) and simultaneously under `all_patches()` (**76/76** passed, zero cross-patch regressions). All three pre-registered controls passed (**C1:** `0/77` `site-packages/pyphi/**/*.py` files modified on disk; **C2:** `0/39` descriptor/registry teardown mismatches and `76/76` post-teardown baseline reproduction; **C3:** `49/49` reachable states across 9 canonical 2-node and 3-node networks with `max |ΔΦ| = 0.000000` bits and `49/49` identical minimum information partition cuts). All six hypotheses (**H1–H6**) are **SUPPORTED**.

| Hypothesis | Verdict | Empirical Result |
|---|---|---|
| **H1** (Baseline reproduction) | **SUPPORTED** | `76/76` probes reproduced across `11/11` defects |
| **H2** (Individual patches) | **SUPPORTED** | `76/76` probes passed under `patch_mdlt_01`..`patch_mdlt_11` |
| **H3** (Combined `all_patches()`) | **SUPPORTED** | `76/76` probes passed simultaneously with `0` regressions |
| **H4** (C1 Disk immutability) | **SUPPORTED** | `0/77` `site-packages/pyphi/**/*.py` SHA-256 hashes changed |
| **H5** (C2 Reversible teardown) | **SUPPORTED** | `0/39` target identity mismatches; `76/76` post-teardown baseline reproduction |
| **H6** (C3 IIT 4.0 `sia()` invariance) | **SUPPORTED** | `49/49` reachable states across 9 networks, `max |ΔΦ| = 0.000000` bits, `49/49` identical cuts |

---

## Per-Defect Empirical Matrix

| Defect ID | Module & Lines | Baseline Repro | Individual Patch | `all_patches()` | Teardown Mismatches |
|---|---|---:|---:|---:|---:|
| `PYPHI-MDLT-01` | `pyphi/macro.py:101, 118-122, 753-759, 966-980` | 9/9 | 9/9 | 9/9 | 0 |
| `PYPHI-MDLT-02` | `pyphi/dynamics.py:46-77, 80-84` | 7/7 | 7/7 | 7/7 | 0 |
| `PYPHI-MDLT-03` | `pyphi/compositional_state.py:36-43, 73-77, 102-106, 191-193, 216-222, 293` | 8/8 | 8/8 | 8/8 | 0 |
| `PYPHI-MDLT-04` | `pyphi/labels.py:91-135` | 9/9 | 9/9 | 9/9 | 0 |
| `PYPHI-MDLT-05` | `pyphi/resolve_ties.py:35-48, 87-98` | 7/7 | 7/7 | 7/7 | 0 |
| `PYPHI-MDLT-06` | `pyphi/network_generator/__init__.py:29-55, 58-81` | 7/7 | 7/7 | 7/7 | 0 |
| `PYPHI-MDLT-07` | `pyphi/network_generator/unit_functions.py:44-68`; `utils.py:31-46` | 5/5 | 5/5 | 5/5 | 0 |
| `PYPHI-MDLT-08` | `pyphi/examples.py:66-143` | 4/4 | 4/4 | 4/4 | 0 |
| `PYPHI-MDLT-09` | `pyphi/data_structures/hashable_ordered_set.py:15-41` | 5/5 | 5/5 | 5/5 | 0 |
| `PYPHI-MDLT-10` | `pyphi/data_structures/pyphi_float.py:8-34` | 9/9 | 9/9 | 9/9 | 0 |
| `PYPHI-MDLT-11` | `pyphi/data_structures/array_like.py:56-82`; `deepchainmap.py:10-36` | 6/6 | 6/6 | 6/6 | 0 |
| **Total** | **11 defects across 12 source files** | **76/76** | **76/76** | **76/76** | **0/39** |

---

## Ranked Upstream PyPhi 4.0 PR Candidates

### 1. Critical — `pyphi/compositional_state.py` (`PYPHI-MDLT-03`)
- **Lines:** `36-43, 73-77, 102-106, 191-193, 216-222, 293`
- **Root cause:** `CompositionalState()` omits `self.node_labels = None`; `mechanisms()` calls `set.union()` with 0 arguments on empty states; `_mechanism_has_conflicts(self, mechanism)` never checks `mechanism`, falsely flagging every mechanism as conflicted whenever any purview has a conflict; `resolve_conflicts()` sorts by stale `self.number_of_conflicts` instead of `resolved.number_of_conflicts` (deleting unconflicted mechanisms); `conflicts_with()` raises `KeyError` when a purview exists in only one direction; and `nonconflicting_consistent_ces_set([])` raises `IndexError`.
- **Minimal reproducer:**
  ```python
  from pyphi.compositional_state import CompositionalState
  cs = CompositionalState()
  repr(cs)          # AttributeError: 'CompositionalState' object has no attribute 'node_labels'
  cs.mechanisms()   # TypeError: descriptor 'union' of 'set' object needs an argument
  ```

### 2. Critical — `pyphi/network_generator/__init__.py` (`PYPHI-MDLT-06`)
- **Lines:** `29-55, 58-81`
- **Root cause:** `build_tpm()` checks `isinstance(unit_functions, Iterable)` without excluding `str`, splitting string names such as `"ising"` or `"or"` into single characters and crashing with `ValueError` (or `KeyError: 'i'` when `N == 5`). Both `build_tpm()` and `build_network()` also call `.ndim`, `.shape`, and `.astype(int)` directly on `weights: ArrayLike` without `np.asarray(weights)`, crashing on Python lists-of-lists, and `build_network()` slices `string.ascii_uppercase[:N]` which breaks for `N > 26`.
- **Minimal reproducer:**
  ```python
  import numpy as np
  from pyphi.network_generator import build_tpm
  build_tpm("ising", np.array([[0.0, 1.0], [1.0, 0.0]]))
  # ValueError: Number of unit functions must match number of nodes in weight matrix
  ```

### 3. Critical — `pyphi/macro.py` (`PYPHI-MDLT-01`)
- **Lines:** `101, 118-122, 753-759, 966-980`
- **Root cause:** `all_macro_systems()` calls `utils.powerset(network.node_indices)` without `nonempty=True`, immediately crashing on `system=()` inside `SystemAttrs.node_labels` (`IndexError`), and crashes with `AssertionError` when `time_scales=[2]` and `do_blackbox=False`. `_partitions_list(N)` omits `N >= 0`, so `_partitions_list(-1)` silently returns the 9-node partition list (`_partition_lists[-1]`). `run_tpm()` passes `steps - 1` to `np.linalg.matrix_power` without checking `steps >= 1`, causing `LinAlgError: Singular matrix` on deterministic TPMs when `steps <= 0`.
- **Minimal reproducer:**
  ```python
  from pyphi import examples, macro
  list(macro.all_macro_systems(examples.basic_network(), (1, 0, 0)))
  # IndexError: list index out of range
  macro._partitions_list(-1)  # silently returns 9-node partition list!
  ```

### 4. High — `pyphi/labels.py` (`PYPHI-MDLT-04`)
- **Lines:** `91-135`
- **Root cause:** `NodeLabels.coerce_to_labels(None)` returns `self.node_indices` (integers) instead of `self.labels`, crashing `label_string(None, state)` with `AttributeError: 'int' object has no attribute 'upper'`. `coerce_to_labels()` checks `(int, np.int64)` instead of `(int, np.integer)` (missing `np.int32`, `np.uint8`, etc.), and both `coerce_to_indices()` and `coerce_to_labels()` exhaust single-pass generators during `all(...)`, silently returning `()`.
- **Minimal reproducer:**
  ```python
  from pyphi.labels import NodeLabels
  nl = NodeLabels(("A", "B", "C"), (0, 1, 2))
  nl.label_string(None, (1, 0, 1))             # AttributeError: 'int' object has no attribute 'upper'
  nl.coerce_to_indices(x for x in ("A", "C"))  # returns () instead of (0, 2)
  ```

### 5. High — `pyphi/data_structures/pyphi_float.py` & `pyphi/resolve_ties.py` (`PYPHI-MDLT-10`, `PYPHI-MDLT-05`)
- **Lines:** `pyphi_float.py:8-34`; `resolve_ties.py:35-48, 87-98`
- **Root cause:** `PyPhiFloat` rich comparisons pass non-real objects (`None`, `str`) into `math.isclose` → `TypeError`; `PyPhiFloat` omits `__neg__`/`__pos__`/`__abs__`, so `NEGATIVE_PHI` and `NEGATIVE_NORMALIZED_PHI` in `resolve_ties.py` silently strip `PyPhiFloat` into a raw `float` and disable `config.PRECISION` tie tolerance; `PyPhiFloat.__hash__` (`round(self, config.PRECISION)`) breaks `a == b => hash(a) == hash(b)` across rounding midpoints (at default `config.PRECISION = 13`, `1.0 + 0.49e-13 == 1.0 + 0.51e-13` is `True` yet hashes differ); and `resolve_ties.resolve()` crashes with `NotImplementedError` on `strategy=["NONE"]`.
- **Minimal reproducer:**
  ```python
  from pyphi.conf import config
  from pyphi.data_structures import PyPhiFloat
  PyPhiFloat(1.0) == None  # TypeError: must be real number, not NoneType
  eps = 10.0 ** (-config.PRECISION)
  a, b = PyPhiFloat(1.0 + 0.49 * eps), PyPhiFloat(1.0 + 0.51 * eps)
  assert a == b and hash(a) != hash(b)  # hash-equality contract violated!
  ```

### 6. High — `pyphi/dynamics.py` (`PYPHI-MDLT-02`)
- **Lines:** `46-77, 80-84`
- **Root cause:** `simulate()` on a `pandas.DataFrame` TPM with `initial_state=None` crashes at L62 (`tpm.number_of_units` → `AttributeError`); `simulate_one_timestep_from_pandas_state_by_state()` ignores its `rng` parameter and calls unseeded `Series.sample()`; and `simulate()` subscripts `clamp` directly, crashing on generator/iterator `clamp` inputs (`TypeError`) and `timesteps=0` / `clamp=[]` (`IndexError`).
- **Minimal reproducer:**
  ```python
  import numpy as np, pandas as pd
  from pyphi import dynamics
  idx = pd.MultiIndex.from_tuples([(0, 0), (1, 0), (0, 1), (1, 1)])
  df = pd.DataFrame(np.full((4, 4), 0.25), index=idx, columns=idx)
  dynamics.simulate(df, initial_state=None, timesteps=5, rng=np.random.default_rng(7))
  # AttributeError: 'DataFrame' object has no attribute 'number_of_units'
  ```

### 7. High — `pyphi/data_structures/hashable_ordered_set.py` (`PYPHI-MDLT-09`)
- **Lines:** `15-41`
- **Root cause:** `HashableOrderedSet.__eq__()` compares only `hash(self) == hash(other)`, causing false equality with any object sharing the same hash and returning `False` for `HashableOrderedSet([1, 3, 2]) == [1, 3, 2]` (contradicting its own docstring at L26–28).
- **Minimal reproducer:**
  ```python
  from pyphi.data_structures import HashableOrderedSet
  oset = HashableOrderedSet([1, 3, 2])
  assert (oset == [1, 3, 2]) is False  # docstring claims True
  ```

### 8. High — `pyphi/data_structures/array_like.py` & `deepchainmap.py` (`PYPHI-MDLT-11`)
- **Lines:** `array_like.py:56-82`; `deepchainmap.py:10-36`
- **Root cause:** `ArrayLike.__array_function__()` does not unwrap `ArrayLike` elements inside sequence arguments, breaking `np.concatenate([a, b])` and `np.stack([a, b])` even though both are in `_TYPE_CLOSED_FUNCTIONS`. `ArrayLike.__array__(self, dtype=None)` omits `copy=None`, failing direct NumPy 2.0 protocol calls `obj.__array__(copy=True)` with `TypeError` (note: top-level `np.array(tpm, copy=True)` falls back gracefully on NumPy 2.5.5 without raising, whereas direct `__array__(copy=...)` raises). `DeepChainMap._depth_first_update()` and `__getitem__()` crash with `TypeError` when a higher-priority mapping overrides a lower-priority scalar with a nested `Mapping`.

### 9. High — `pyphi/network_generator/unit_functions.py` & `utils.py` (`PYPHI-MDLT-07`)
- **Lines:** `unit_functions.py:44-68`; `utils.py:31-46`
- **Root cause:** `boolean_function()` crashes on its own default `on_inputs=()` (`ValueError` at L60 and `TypeError: object of type 'int' has no len()` at L65), and `to_topological_ordering()` executes `raise NotImplemented(...)` instead of `raise NotImplementedError(...)` (`TypeError: 'NotImplementedType' object is not callable`).

### 10. Medium — `pyphi/examples.py` (`PYPHI-MDLT-08`)
- **Lines:** `66-143`
- **Root cause:** `examples.basic_network(cm=False)` has inverted `cm` logic: `if cm is False:` installs the explicit 3×3 connectivity matrix, while `else: cm = None` discards both `cm=True` and any custom user-supplied connectivity matrix.

---

## Methodological Disclosures

1. **Unused `graphillion` stub:** The box virtual environment contains a minimal stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` whose `setset` raises `RuntimeError` because `graphillion` could not be compiled on this host. Neither the audited modules nor whole-system IIT 4.0 `sia()` invoke `graphillion.setset`, so this stub had zero effect on any probe, patch, or control.
2. **`pyphi/registry.py`:** Inspected read-only (lines 1–53). No crash or contract-violating defect was found; silent overwrite on duplicate registration is standard registry behavior, so no patch was registered.
3. **NumPy 2.5.5 `__array__(copy=...)` note:** On NumPy 2.5.5, `np.array(explicit_tpm, copy=True)` succeeds via NumPy's internal fallback, whereas direct NumPy 2.0 protocol invocation `explicit_tpm.__array__(copy=True)` raises `TypeError`. Both behaviors are reported transparently.
