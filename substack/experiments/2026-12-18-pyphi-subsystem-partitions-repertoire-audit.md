# Eleven Bugs Inside PyPhi 4.0's Core Integration Engine — and How Reversible Patches Fix Every One

When we run hundreds of Integrated Information Theory (IIT 4.0) experiments on organizational coordination using [PyPhi 4.0](https://github.com/wmayner/pyphi) (commit `b78d0e342`), we treat the software as a scientific instrument. Every experiment is also an audit of the instrument itself.

In our latest dedicated software-engineering audit ([`studies/pyphi_subsystem_partitions_repertoire_audit/`](../../studies/pyphi_subsystem_partitions_repertoire_audit/)), we inspected the core calculation modules — `new_big_phi/__init__.py`, `partition.py`, `subsystem.py`, `distribution.py`, `relations.py`, and the distance modules `metrics/distribution.py` and `metrics/ces.py` — pre-registered **11 defects** (`PYPHI-SPR-01` through `PYPHI-SPR-11`), and tested reversible in-memory patches for every single one without modifying a single byte of `site-packages/pyphi/` on disk.

## Headline Numbers

- **11 / 11** pre-registered defects reproduced across **48 / 48** deterministic baseline probes.
- **48 / 48** probes fixed by individual reversible patches, and **48 / 48** fixed when all 11 patches run together (`all_patches()`).
- **3 / 3 controls passed:** `0 / 77` PyPhi files modified on disk (SHA-256 `b64a37068ed114d0`), `0` teardown leaks after exiting every patch, and **42 / 42** exact IIT 4.0 `sia()` matches (`max |ΔΦ| = 0.000000` bits) on canonical non-buggy networks.

## The Five Most Consequential Bugs

### 1. Dead Code Disables Partition Filtering in `GENERAL` Mode (`PYPHI-SPR-01`)
Inside `new_big_phi.sia()` (`new_big_phi/__init__.py:350-352`), the code writes:
```python
if partitions is None:
    filter_func = None
    if partitions == "GENERAL":
```
Because `partitions` is already `None`, `partitions == "GENERAL"` is always `False`. The intended check was `if partition_scheme == "GENERAL":`. As a result, `sia(subsystem, partition_scheme="GENERAL")` never filters out non-disconnecting cuts. On `pyphi.examples.basic_network()`, baseline `sia()` short-circuits after evaluating just **3** cuts because cut #3 does not even disconnect the network; with the one-word fix, it properly evaluates all **55** disconnecting cuts.

### 2. `_cut_matrices(n, symmetric=True)` Produces Asymmetric Matrices (`PYPHI-SPR-06`)
In `partition.py:738-745`, generating bidirectional cuts copies the same flat array into `np.triu_indices(n, k=1)` and `np.tril_indices(n, k=-1)`. Because NumPy enumerates both triangles in row-major order rather than as transposes of each other, **32 of 63** matrices (`50.8%`) at `n = 4` and **992 of 1,023** (`97.0%`) at `n = 5` are asymmetric, silently corrupting `GENERAL_BIDIRECTIONAL` partitions. Writing `cm[rows, cols] = combination; cm[cols, rows] = combination` restores `0` asymmetric matrices across all sizes.

### 3. Why PyPhi 4.0 Produces Negative `sia.phi` and Node-Relabeling Flips (`PYPHI-SPR-02` & `PYPHI-SPR-03`)
Our audit traced two recurring experimental anomalies to a coupled mechanism:
- **Negative raw `sia.phi`:** `generalized_intrinsic_difference` returns negative values whenever a partition raises the forward probability of the specified state, and `evaluate_partition()` propagates them unclamped (`4/8` states on a 3-node noisy majority ring down to `-0.584115` bits; `6/16` on a 4-node mixed network down to `-0.995628` bits). Worse, `pointwise_mutual_information_vector()` calls `np.nan_to_num(np.log2(p / q), nan=0.0)` without `posinf=0.0, neginf=0.0`, turning zero probabilities into `±1.7976931348623157e+308`.
- **Node-relabeling asymmetries:** `Subsystem.intrinsic_information()` breaks state ties by returning `ties[0]` in little-endian index order. Relabeling the exact same physical network changes which tied state sits at index `0`, flipping `sia.phi` from `0.000000` to `0.175963` bits (or `0.449245` to `0.189181` bits). Meanwhile, `MapReduce(..., shortcircuit_func=utils.is_falsy)` stops at the first negative-`phi` cut in enumeration order, adding a second source of order dependence. Clamping negative partition `phi` to `0.0` and evaluating across tied `(cause, effect)` state specifications eliminates both causes (`diff = 0.000000` bits) while leaving all 42 canonical non-buggy IIT 4.0 test cases bit-for-bit identical.

### 4. Unconditionally Broken Functions: `distribution.unflatten()` and `metrics.ces.emd()` (`PYPHI-SPR-08` & `PYPHI-SPR-11`)
- `distribution.unflatten(repertoire, purview, N)` calls `repertoire_shape(purview, N)` with swapped arguments and a bare integer `N`, raising `TypeError: argument of type 'int' is not iterable` on every single call.
- `metrics.ces.emd(C1, C2)` calls `distribution.EMD.compute(concepts_only_in_C1, concepts_only_in_C2)` instead of `_emd(concepts_only_in_C1, concepts_only_in_C2)` — passing lists of `Concept` objects directly to `pyemd` with no distance matrix and leaving `_emd()` completely unreachable.

### 5. Wrong Shapes, Crashes, and Silent Wraps Across API Helpers (`PYPHI-SPR-04`, `05`, `07`, `09`, `10`)
- `maximal_complex()` defaults to `NullPhiStructure()` (which has no `.node_indices`) instead of `NullSystemIrreducibilityAnalysis()` and flips tied winners `['C', 'D'] ↔ ['A', 'B']` under node reversal.
- `SIA.to_json()` raises `KeyError: '_ties'` when `.ties` has not been accessed, and `repr(NullSystemIrreducibilityAnalysis(...))` crashes with `ValueError` whenever `system_state` is populated because it calls `columns.append(...)` instead of `columns.extend(...)`.
- `Subsystem.intrinsic_information()` forgets to forward `repertoire_distance` and `direction` in its non-GID branch, crashing `"IIT_4.0_SMALL_PHI"` and `"APMI"` calls.
- `psq2()` and `mp2q()` divide by `len(p)` instead of `p.size` (off by `2×` on 2D repertoires, and `mp2q([0, 1], [0, 1])` returns `NaN`), `intrinsic_difference()` returns `inf` when `q = 0` despite its own docstring, `_hamming_matrix(-1)` silently returns a `(512, 512)` 9-node matrix, and `RelationFace` misapplies `@total_ordering` to `__lt__` so `f1 < f2` compares `phi` while `f1 <= f2` checks set inclusion.

Every defect, reproduction probe, and exact `file:line` diff is archived in [`studies/pyphi_subsystem_partitions_repertoire_audit/FINDINGS.md`](../../studies/pyphi_subsystem_partitions_repertoire_audit/FINDINGS.md), ready for upstream PyPhi 4.0 PRs.
