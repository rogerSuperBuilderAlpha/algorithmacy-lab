# Auditing PyPhi 4.0's Models, Metrics, Serialization, and Compute Layer: 11 Reproducible Bugs and Zero-Drift Patches

Every experiment in `algorithmacy-lab` rests on PyPhi 4.0 (pinned commit `b78d0e342`). After auditing PyPhi's core graph, partition, and subsystem modules, we ran a dedicated software-engineering audit over five hitherto-unaudited layers: `pyphi/distribution.py`, `pyphi/metrics/` (`distribution.py` and `ces.py`), `pyphi/models/` (`cmp.py`, `cuts.py`, `subsystem.py`, `mechanism.py`, `fmt.py`), `pyphi/jsonify.py`, and `pyphi/compute/` (`network.py` and `subsystem.py`).

Study & full reproducibility harness: [`studies/pyphi_models_metrics_distance_serialization_audit/`](../../studies/pyphi_models_metrics_distance_serialization_audit/)

## What We Found

Across **114 structured probes** (`94` defect probes + `20` baseline controls) and **49 exact IIT 4.0 `sia()` calls** (`24` canonical 2-node and 3-node states), we reproduced **11/11 distinct upstream PyPhi 4.0 bugs** (3 Critical, 6 High, 2 Medium) and verified **11/11 reversible in-memory patch prototypes** (`PATCH-01`–`PATCH-11`) without modifying a single byte of `site-packages/pyphi/` on disk (`77/77` `pyphi/**/*.py` SHA-256 digests unchanged).

### The 3 Critical Bugs
1. **Serial `pyphi.compute.sia()` and `major_complex()` always fail without `pyphi[parallel]` (`pyphi/compute/subsystem.py:200, 205, 313, 360, 435`)**: `_ces()` and `_sia_map_reduce()` pass `{"parallel": config.PARALLEL_CUT_EVALUATION}` to `MapReduce`. Because `PARALLEL_CUT_EVALUATION` is now a non-empty `dict` (`{"parallel": False, ...}`), Python treats it as truthy, forcing parallel execution even when `PARALLEL = False`. Meanwhile `SYSTEM_CUTS = "CONCEPT_STYLE"` crashes on unexpected kwargs.
2. **`pyphi/metrics/ces.py` EMD is triply broken (`lines 95-101, 184-188, 209`)**: `ces.emd()` calls `distribution.EMD.compute(concepts_only_in_C1, concepts_only_in_C2)` instead of `_emd(...)`; `emd_concept_distance()` calls removed `Concept.expand_cause_repertoire()`/`expand_effect_repertoire()` methods; and `_emd()` assigns negative probability mass to `d2[-1]` whenever `sum(C2.phis) > sum(C1.phis)`.
3. **`distribution.unflatten()` crashes on 100% of calls (`pyphi/distribution.py:165`)**: It passes swapped arguments `(purview, N)` to `repertoire_shape(all_node_indices, purview)`, raising `TypeError: argument of type 'int' is not iterable`. In the same file, `distribution.independent()` uses exact `np.array_equal`, returning `False` on 3 of 6 exact floating-point outer products and crashing on 0-d arrays.

### High & Medium Findings Worth Upstream PRs
- **Metrics (`pyphi/metrics/distribution.py`)**: `pointwise_mutual_information_vector()` and `APMI` turn `±inf` into `±1.797e+308` via `np.nan_to_num(..., nan=0.0)` (poisoning `generalized_intrinsic_difference()` on zero-mass support mismatches); `mp2q()` returns `NaN` on shared zeros; `psq2()` and `mp2q()` divide by `len(p)` instead of `p.size` on multidimensional repertoires; `intrinsic_difference()` returns `+inf` contradicting its docstring; `l1()` and `hamming_emd()` reject Python lists.
- **JSON Serialization (`pyphi/jsonify.py` & model hooks)**: `_loadable_models()` has a class-name collision where IIT 4.0 `SystemIrreducibilityAnalysis` silently overwrites IIT 3.0's; `SystemPartition`, `NullPhiStructure`, and `NullSystemIrreducibilityAnalysis` are missing; `jsonify()` rejects `np.int8`/`int16`/`uint8`/`float32`/`bool_`; `PhiStructure` with `AnalyticalRelations`, `NullPhiStructure`, `NullSIA`, and IIT 3.0 `SIA` all crash on `dumps()`/`loads()`; and `GeneralKCut` deserializes `_cut_matrix` as a tuple.
- **Python Data-Model Contracts (`pyphi/models/`)**: `SystemPartition.__eq__`/`__hash__` ignore `.direction` (`CAUSE == EFFECT`); `Orderable` breaks `a <= b or b <= a` totality; `numpy_aware_eq({"a": 1}, {"a": 2})` returns `True`; `RIA` and `SIA3` violate `a == b => hash(a) == hash(b)`; `SIA3.__bool__` returns `True` for negative `phi`; `Cut.format()`, `CauseEffectStructure.__repr__(REPR_VERBOSITY=0)`, `fmt_number(NaN/inf)`, and `fmt_sia_4()` all crash.
- **Compute Network (`pyphi/compute/network.py`)**: `all_complexes()` and `major_complex()` overcount `total = 2 ** len(network) - 1` when causally insignificant nodes are present.

## Verification & Zero Canonical Drift

With all 11 reversible in-memory patches active simultaneously:
- **92 / 92** patchable defect probes pass (`100%`).
- **49 / 49** exact IIT 4.0 `sia()` calls across 24 canonical states produce **`max |ΔΦ| = 0.0` bits** with `100%` identical `system_state` and `partition` outputs.
- **3 / 3** controls pass (`C1`, `C2`, `C3`) and **6 / 6** pre-registered hypotheses are supported in **3.71 s**.
