# Findings: PyPhi 4.0 Core Subsystem, Partitions, Repertoires, Relations & Metrics Audit

- **Study ID:** `pyphi_subsystem_partitions_repertoire_audit`
- **Branch:** `study/dec18-pyphi-subsystem-partitions-audit`
- **PyPhi Version Audited:** `1.2.1.dev1470+gb78d0e342` (`/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`, 77 `.py` files; unmodified on disk)
- **Audit Script:** `studies/pyphi_subsystem_partitions_repertoire_audit/audit.py` (runtime `12.38 s`, deterministic in-process execution)
- **Reversible Patch Suite:** `studies/pyphi_subsystem_partitions_repertoire_audit/patches.py`
- **Raw Data:** `studies/pyphi_subsystem_partitions_repertoire_audit/results.json`

---

## Executive Summary

All **11/11** pre-registered defects (`PYPHI-SPR-01` through `PYPHI-SPR-11`) reproduced deterministically across **48/48** baseline probes on unmodified PyPhi 4.0 (`b78d0e342`). Every reversible in-memory context-manager patch resolved **100%** of its target probes individually (**48/48**), and composing all 11 patches simultaneously via `all_patches()` resolved **48/48** probes with zero cross-patch regressions. All **6/6** pre-registered hypotheses (`H1`–`H6`) are **SUPPORTED**, and all **3/3** controls (`C1`–`C3`) **PASSED**.

| Metric | Result |
|---|---|
| Pre-registered defects reproduced (baseline) | **11 / 11** (**48 / 48** probes) |
| Probes fixed by individual patches | **48 / 48** (**11 / 11** defects) |
| Probes fixed under `all_patches()` | **48 / 48** (**11 / 11** defects) |
| Control `C1` (`site-packages/pyphi/` read-only integrity) | **PASS** (`0 / 77` files modified; SHA-256 `b64a37068ed114d0ce4cd62b0e41a6b0ea8501defc0b88952a250c2301763bba`) |
| Control `C2` (clean in-memory teardown) | **PASS** (`48 / 48` individual + `48 / 48` combined restored; `0` mismatches) |
| Control `C3` (canonical IIT 4.0 `sia()` invariance) | **PASS** (`42 / 42` identical `phi`, `42 / 42` identical cuts, `max |ΔΦ| = 0.000000` bits) |

---

## Hypothesis Verdicts (`H1` – `H6`)

| Hypothesis | Verdict | Evidence (`results.json`) |
|---|---|---|
| **H1** (Baseline reproducibility) | **SUPPORTED** | `11/11` defects and `48/48` probes reproduced on unmodified PyPhi 4.0 (`b78d0e342`). |
| **H2** (Individual patch efficacy) | **SUPPORTED** | `11/11` individual context-manager patches fixed `48/48` probes. |
| **H3** (Combined patch composition) | **SUPPORTED** | `all_patches()` fixed `48/48` probes simultaneously with `0` conflicts. |
| **H4** (Negative `sia.phi` & C2 relabeling resolution) | **SUPPORTED** | `PYPHI-SPR-02` eliminated `4/8` negative `sia.phi` on 3-node MAJ (min `-0.584115` bits), `6/16` on 4-node mixed (min `-0.995628` bits), and `±1.7976931348623157e+308` PMI/GID overflows; `PYPHI-SPR-03` eliminated `0.000000 ↔ 0.175963` and `0.449245 ↔ 0.189181` C2 relabeling asymmetries (`diff = 0.000000`). |
| **H5** (Partition & distribution mathematical exactness) | **SUPPORTED** | `PYPHI-SPR-06` restored `0/63` (`n=4`) and `0/1023` (`n=5`) asymmetric cut matrices; `PYPHI-SPR-08` restored `unflatten()` round-trips and `independent()` on float products; `PYPHI-SPR-10` restored exact 2D `psq2`, `mp2q`, `intrinsic_difference`, and `_hamming_matrix(-1)` validation. |
| **H6** (Strict non-mutation & canonical invariance) | **SUPPORTED** | `C1` (`0/77` files modified), `C2` (`0` teardown mismatches), `C3` (`42/42` exact matches, `max |ΔΦ| = 0.000000` bits). |

---

## Root-Cause Analysis: Negative Raw `sia.phi` and Coupled C2 Node-Relabeling Asymmetries

Across our recent 4-node empirical studies, unmodified PyPhi 4.0 repeatedly produced two troubling artifacts: **negative raw `sia.phi`** values and **C2 node-relabeling asymmetries** (where permuting node indices changes `sia.phi`). Source inspection and live patching revealed that these two artifacts are **mechanistically coupled**:

1. **Negative raw `sia.phi` (`PYPHI-SPR-02`):** In `metrics/distribution.py:628-641`, `generalized_intrinsic_difference` computes `selectivity_repertoire * log2(p / q)`, which is strictly negative whenever a cut *increases* the forward probability of the specified state (`p < q`). In `new_big_phi/__init__.py:251-253`, `evaluate_partition()` passes this negative `phi` unclamped into `normalized_phi = phi * norm`. Because `sia_minimization_key` minimizes `(normalized_phi, -phi)`, a larger normalization factor amplifies a negative `phi` into an even more negative `normalized_phi`. Separately, `pointwise_mutual_information_vector()` calls `np.nan_to_num(np.log2(p / q), nan=0.0)` without `posinf=0.0, neginf=0.0`, turning `log2(0)` and `log2(inf)` into `±1.7976931348623157e+308` (producing `gid = 8.988465674311579e+307` when multiplied by `0.5`).
2. **Coupled C2 node-relabeling asymmetries (`PYPHI-SPR-03` + `PYPHI-SPR-02`):**
   - **Cause A (clamped and positive-to-positive flips):** `Subsystem.intrinsic_information()` (`subsystem.py:1039-1056`) enumerates states in little-endian index order, compares raw floats for ties, and unconditionally returns `ties[0]`. Under a node relabeling `π`, `ties[0]` selects a different physical state, so `new_big_phi.sia()` evaluates partitions against a different `system_state`, producing both zero-to-positive flips (`0.000000 ↔ 0.175963` bits on our 3-node probe under `(2,1,0)` and `(1,0,2)`) and positive-to-positive flips (`0.449245 ↔ 0.189181` bits, `Δ = 0.260064` bits). Evaluating across all tied `(cause, effect)` state specifications in `sia()` eliminates Cause A completely.
   - **Cause B (raw negative flips):** In `new_big_phi/__init__.py:389`, `MapReduce(..., shortcircuit_func=utils.is_falsy)` stops on the **first** partition with `bool(sia) == False` (i.e. `phi <= 0`). When multiple partitions have *different negative* `phi` values, permuting node labels permutes partition enumeration order and short-circuits on a different negative `phi`. Clamping `phi = max(0.0, phi)` (`PYPHI-SPR-02`) makes every `phi <= 0` partition equal to `0.0`, eliminating Cause B completely.

---

## Ranked Upstream PyPhi 4.0 PR Candidates

| Rank | Defect ID | Severity | File & Lines | Empirical Impact (Baseline → Patched) |
|---|---|---|---|---|
| **1** | `PYPHI-SPR-01` | **Critical** | `new_big_phi/__init__.py:350-367` | Dead-code `if partitions == "GENERAL":` inside `if partitions is None:` silently skips `is_disconnecting_partition`. On `examples.basic_network()`, baseline short-circuits after `3` cuts on a non-disconnecting cut (`non_disconnecting=1`); patched evaluates all `55` disconnecting cuts (`non_disconnecting=0`). |
| **2** | `PYPHI-SPR-06` | **Critical** | `partition.py:584-596, 721-745` | `_cut_matrices(n, symmetric=True)` emits `32/63` (`50.8%`) asymmetric matrices at `n=4` and `992/1023` (`97.0%`) at `n=5`, corrupting `GENERAL_BIDIRECTIONAL`; `complete_partition((), ())` raises `StopIteration`. Patched: `0/63` and `0/1023` asymmetric. |
| **3** | `PYPHI-SPR-08` | **Critical** | `distribution.py:59-72, 90-99, 146-166` | `distribution.unflatten()` unconditionally raises `TypeError: argument of type 'int' is not iterable` on every call (swapped `repertoire_shape(purview, N)`); `independent()` returns `False` on `[1/3, 2/3] ⊗ [1/7, 6/7] ⊗ [0.3, 0.7]` and crashes on 0-D arrays; `purview_size(None)` raises `TypeError`. |
| **4** | `PYPHI-SPR-11` | **Critical** | `metrics/ces.py:184, 206-210` | `metrics.ces.emd()` calls `distribution.EMD.compute(concepts_only_in_C1, concepts_only_in_C2)` instead of `_emd()`, leaving `_emd()` unreachable and crashing on every non-trivial CES pair; `_emd()` creates negative mass when `sum(d2) > sum(d1)`. |
| **5** | `PYPHI-SPR-02` | **Critical** | `metrics/distribution.py:664-666`, `new_big_phi/__init__.py:251-254` | `pointwise_mutual_information_vector()` returns `±1.7976931348623157e+308` on zero probabilities (`gid = 8.988e+307`); unclamped negative raw `sia.phi` hits `4/8` (`-0.584115`) on 3-node MAJ and `6/16` (`-0.995628`) on 4-node mixed. |
| **6** | `PYPHI-SPR-03` | **Critical** | `subsystem.py:1039-1056`, `new_big_phi/__init__.py:369-409` | Arbitrary `ties[0]` state selection causes `0.000000 ↔ 0.175963` and `0.449245 ↔ 0.189181` C2 node-relabeling asymmetries in `sia()`. Patched: `diff = 0.000000` across all 4 probes. |
| **7** | `PYPHI-SPR-07` | **High** | `subsystem.py:1032-1036, 1262-1288` | `Subsystem.intrinsic_information()` drops `repertoire_distance` & `direction` in its non-GID `else:` branch (crashing `"IIT_4.0_SMALL_PHI"`, `"APMI"`, `"IIT_4.0_SMALL_PHI_NO_ABSOLUTE_VALUE"` with `TypeError`); `all_distinctions(**kwargs)` crashes forwarding kwargs to `distinction(self, mechanism)`. |
| **8** | `PYPHI-SPR-04` | **High** | `new_big_phi/__init__.py:425, 576-582` | `maximal_complex()` returns `NullPhiStructure` (wrong type, raises `AttributeError` on `.node_indices`) and flips tied winners `['C', 'D'] ↔ ['A', 'B']` under reversal `(3,2,1,0)`. |
| **9** | `PYPHI-SPR-05` | **High** | `new_big_phi/__init__.py:146-148, 159-165, 178-190` | `SIA.to_json()` raises `KeyError: '_ties'`; `repr(NullSIA())` raises `AttributeError` (`node_labels=None`); `repr(NullSIA(system_state=...))` raises `ValueError` (`append` vs `extend`); `repr(SIA)` with enum `reasons` raises `TypeError`. |
| **10** | `PYPHI-SPR-10` | **High** | `metrics/distribution.py:191-193, 307-346, 561-589` | `psq2` (`0.106068` vs `0.056068`) and `mp2q` (`0.106068` vs `0.212136`) use `len(p)` instead of `p.size`; `mp2q([0,1],[0,1])` returns `nan`; `intrinsic_difference([0.5,0.5],[0,1])` returns `inf` instead of `0.0`; `_hamming_matrix(-1)` silently returns a `(512, 512)` matrix. |
| **11** | `PYPHI-SPR-09` | **High** | `relations.py:32-51, 95-100, 138-155, 261-267` | `RelationFace.from_json(f.to_json())` raises `ValueError` (missing `phi`); misapplied `@total_ordering` on `__lt__` gives `lt=True, le=False, gt=False, ge=False`; empty `RelationFace`/`Relation` raise `TypeError`; `AnalyticalRelations.to_json()` raises `TypeError`. |

---

## Exact Upstream Unified Diffs (`file:line`)

### 1. `pyphi/new_big_phi/__init__.py:350-367` (`PYPHI-SPR-01`)
```diff
     if partitions is None:
         filter_func = None
-        if partitions == "GENERAL":
+        if partition_scheme == "GENERAL":
```

### 2. `pyphi/partition.py:736-745` & `584-596` (`PYPHI-SPR-06`)
```diff
+    rows, cols = np.triu_indices(n, k=1)
     for combination in itertools.islice(product([0, 1], repeat=repeat), 1, None):
         cm = np.zeros([n, n], dtype=int)
         if symmetric:
-            triu = tril = combination
+            cm[rows, cols] = combination
+            cm[cols, rows] = combination
         else:
-            triu = combination[:mid]
-            tril = combination[mid:]
-        cm[np.triu_indices(n, k=1)] = triu
-        cm[np.tril_indices(n, k=-1)] = tril
+            cm[rows, cols] = combination[:mid]
+            cm[np.tril_indices(n, k=-1)] = combination[mid:]
         yield cm
```

### 3. `pyphi/distribution.py:59-72, 90-99, 164-166` (`PYPHI-SPR-08`)
```diff
 def unflatten(repertoire, purview, N, big_endian=False):
+    if repertoire is None:
+        return None
     order = "C" if big_endian else "F"
-    return repertoire.reshape(repertoire_shape(purview, N), order=order)
+    return repertoire.reshape(repertoire_shape(range(N), purview), order=order)
```
```diff
 def independent(repertoire):
+    if repertoire.ndim == 0:
+        return True
     marginals = [marginal(repertoire, i) for i in range(repertoire.ndim)]
     joint = marginals[0]
     for m in marginals[1:]:
         joint = joint * m
-    return np.array_equal(repertoire, joint)
+    return bool(np.allclose(repertoire, joint, atol=10 ** (-config.PRECISION), rtol=0.0))
```

### 4. `pyphi/metrics/ces.py:181-188, 206-210` (`PYPHI-SPR-11`)
```diff
-    d2[-1] = sum(d1) - sum(d2)
+    diff = sum(d1) - sum(d2)
+    if diff >= 0:
+        d2[-1] = diff
+    else:
+        d1[-1] = -diff
```
```diff
     if not concepts_only_in_C1 or not concepts_only_in_C2:
         dist = _emd_simple(C1, C2)
     else:
-        dist = distribution.EMD.compute(concepts_only_in_C1, concepts_only_in_C2)
+        dist = _emd(concepts_only_in_C1, concepts_only_in_C2)
```

### 5. `pyphi/metrics/distribution.py:664-666` & `pyphi/new_big_phi/__init__.py:251-254` (`PYPHI-SPR-02`)
```diff
 @np_suppress()
 def pointwise_mutual_information_vector(p: ArrayLike, q: ArrayLike) -> np.ndarray:
-    return np.nan_to_num(np.log2(p / q), nan=0.0)
+    p_arr, q_arr = np.asarray(p, dtype=float), np.asarray(q, dtype=float)
+    return np.where((p_arr == 0.0) | (q_arr == 0.0), 0.0, np.log2(p_arr / q_arr))
```
```diff
-    phi = min(integration[direction].phi for direction in directions)
+    phi = max(0.0, min(integration[direction].phi for direction in directions))
```

### 6. `pyphi/subsystem.py:1032-1036, 1262-1270` (`PYPHI-SPR-07`)
```diff
             def evaluate_state(state):
                 return _repertoire_distance(
-                    repertoire, unconstrained_repertoire, state=state
+                    repertoire,
+                    unconstrained_repertoire,
+                    direction=direction,
+                    repertoire_distance=repertoire_distance,
+                    state=state,
                 )
```
```diff
-    def distinction(self, mechanism):
-        maximally_irreducible_cause = self.find_mice(Direction.CAUSE, mechanism)
-        maximally_irreducible_effect = self.find_mice(Direction.EFFECT, mechanism)
+    def distinction(self, mechanism, **kwargs):
+        maximally_irreducible_cause = self.find_mice(Direction.CAUSE, mechanism, **kwargs)
+        maximally_irreducible_effect = self.find_mice(Direction.EFFECT, mechanism, **kwargs)
```

### 7. `pyphi/new_big_phi/__init__.py:146-148, 164, 178-190, 425, 576-582` (`PYPHI-SPR-04` & `PYPHI-SPR-05`)
```diff
-        del dct["_ties"]
+        dct.pop("_ties", None)
```
```diff
         if self.system_state is not None:
-            columns.append(self.system_state._repr_columns())
+            columns.extend(self.system_state._repr_columns())
```
```diff
 class PhiStructure(cmp.Orderable):
-    _SIA_INHERITED_ATTRIBUTES = ["phi", "partition", "system_state"]
+    _SIA_INHERITED_ATTRIBUTES = ["phi", "partition", "system_state", "node_indices", "node_labels"]
```
```diff
 def maximal_complex(network, state, **kwargs):
     return max(
-        irreducible_complexes(network, state, **kwargs), default=NullPhiStructure()
+        irreducible_complexes(network, state, **kwargs),
+        default=NullSystemIrreducibilityAnalysis(node_indices=(), node_labels=network.node_labels),
     )
```
*(Plus canonical label tie-breaking key `(PyPhiFloat(s.phi), len(s.node_indices), sorted_labels)` as implemented in `patches.py`.)*

### 8. `pyphi/metrics/distribution.py:191-193, 320-322, 345, 588` (`PYPHI-SPR-10`)
```diff
 def _hamming_matrix(N: int) -> np.ndarray:
+    if N < 0:
+        raise ValueError(f"N must be non-negative, got {N}")
     if N < _NUM_PRECOMPUTED_HAMMING_MATRICES:
```
```diff
-    fp = (p * (-1.0 * entr(p))).sum() / _LN_OF_2 + (p**2 * log2(len(p))).sum()
-    fq = (q * (-1.0 * entr(q))).sum() / _LN_OF_2 + (q**2 * log2(len(q))).sum()
+    fp = (p * (-1.0 * entr(p))).sum() / _LN_OF_2 + (p**2 * log2(p.size)).sum()
+    fq = (q * (-1.0 * entr(q))).sum() / _LN_OF_2 + (q**2 * log2(q.size)).sum()
```
```diff
-    return np.sum(p / q * information_density(p, q) / len(p))
+    return float(np.sum(np.where(p == 0.0, 0.0, (p / q) * information_density(p, q))) / p.size)
```
```diff
-    return np.max(information_density(p, q))
+    return float(np.max(np.where((p == 0.0) | (q == 0.0), 0.0, p * np.log2(p / q))))
```

### 9. `pyphi/relations.py:32-51, 95-100, 138-155, 261-267` (`PYPHI-SPR-09`)
- Replace misplaced method decorator `@total_ordering` on `RelationFace.__lt__` with explicit `phi`-based `__lt__`, `__le__`, `__gt__`, `__ge__` (avoiding inherited `frozenset` subset comparisons).
- Include `"phi": self.phi` in `RelationFace.to_json()` and `phi=data["phi"]` in `RelationFace.from_json()`.
- Guard `len(self) == 0` (not `if not self:`, which recurses via `__bool__`) in `RelationFace.overlap`, `RelationFace.congruent_overlap`, `Relation.purview`, and `Relation.phi`.
- Override `AnalyticalRelations.to_json()` to serialize `sum_phi`, `num_relations`, and `distinctions`.

---

## Controls & Environment Disclosures

1. **Unused `graphillion` stub disclosure:** The box environment contains a minimal stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (raising `RuntimeError` on `setset`) because the `graphillion` C++ extension cannot be built on this Linux box. None of our 48 probes invoke `graphillion.setset`; all `relations.py` probes test pure-Python classes (`RelationFace`, `Relation`, `AnalyticalRelations`).
2. **Module refactoring disclosure (`distance.py`):** Legacy `pyphi/distance.py` does not exist in PyPhi 4.0 (`b78d0e342`); its functionality lives in `pyphi/metrics/distribution.py` and `pyphi/metrics/ces.py`, both of which are audited and patched here.
3. **Optional `pyemd` disclosure:** Optional dependency `pyemd` is not installed in `obgs-venv`. Probes for `PYPHI-SPR-11` validate the exact `(d1, d2, distance_matrix)` call contract and non-negative mass conservation of `metrics.ces.emd()` and `_emd()` using a pure-Python test double on `distribution.EMD.compute`, restored immediately in a `finally:` block.
