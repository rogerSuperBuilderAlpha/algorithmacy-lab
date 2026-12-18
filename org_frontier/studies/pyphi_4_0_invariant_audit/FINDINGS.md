# Findings: PyPhi 4.0 (b78d0e342) Invariant, Correctness, and Performance Audit

- **Study:** `org_frontier/studies/pyphi_4_0_invariant_audit/`
- **Script:** `study.py --jobs 2` (seed `20261217`, elapsed `155.182s`)
- **Environment:** Python `3.13.5` (`/workspace/obgs-venv/bin/python`), exact IIT-4.0 PyPhi pinned at `b78d0e342` (`Fix bugs in test_tpm.py and tpm.simulate()`) with a one-file stub `graphillion.py` (raising `RuntimeError` if `setset` is ever called).
- **Benchmark:** 132 organizational TPMs across Suites A1 (12 det `n=3`), A2 (10 stoch `n=3`), B1 (60 random det `n=3`), B2 (30 random stoch `n=3`), C1 (8 det `n=4`), C2 (6 stoch `n=4`), and D (6 det `n=5`).
- **Overall Verdict:** **11 of 14 pre-registered sub-hypotheses SUPPORTED; 3 REFUTED** (`H2b`, `H3b`, `H7a`) — each refutation pinpointing a deeper mechanism inside PyPhi 4.0.

---

## Hypothesis Summary Table

| ID | Audit Target | Pre-Registered Prediction | Observed Result | Verdict |
|---|---|---|---|---|
| **H1a** | `partitions == "GENERAL"` dead code | 100% false zeros on irreducible states | **23 / 23 (100.0%)** false zeros (`n=3, 4`) | **SUPPORTED** |
| **H1b** | Leaked `GENERAL` partitions & fix | >=3 (`n=3`), >=100 (`n=4`), >=4,000 (`n=5`); 0 false zeros fixed | **17** (`n=3`), **1,605** (`n=4`), **565,080** (`n=5` clique; **4,096** `n=5` star); **0** false zeros fixed | **SUPPORTED** |
| **H2a** | Negative `sia.phi` relabeling break | >=50% negative-`Phi` pairs break permutation invariance | **105 / 116 (90.52%)** broken; max spread **2.260673 bits** | **SUPPORTED** |
| **H2b** | Removing falsy short-circuit fixes all | 0/116 residual breaks | **21 / 116 (18.1%)** still broken (max spread **1.066918 bits**) due to Audit 2 x Audit 4 state-tie interaction | **REFUTED** |
| **H3a** | `maximal_complex()` return type | 100% `AttributeError` on reducible states | **293 / 293 (100.0%)** reducible states raise `AttributeError` on `.node_indices` | **SUPPORTED** |
| **H3b** | `maximal_complex()` tie-breaking | >=10% identity flips AND cardinality flip on `A1_triad_AND` | **33 / 72 (45.8%)** identity flips, **11 / 72 (15.3%)** cardinality flips, but `A1_triad_AND` flips identity only (`{0,1}` vs `{1,2}`, cardinality fixed at 2) | **REFUTED** |
| **H4a** | Silent state-tie `Phi` ambiguity | >=50% forms with ties; >=10% with `Phi` spread | **66 / 72 (91.7%)** with ties; **16 / 72 (22.2%)** with `Phi` spread (max **0.830075 bits**) | **SUPPORTED** |
| **H4b** | Silent binary irreducibility flips | >=3% forms flip `Phi>0` vs `Phi<=0` with 0 warnings | **11 / 72 (15.3%)** flip binary verdict; **0** warnings emitted | **SUPPORTED** |
| **H5a** | `GeneralKCut.cut_matrix(self, n)` | 100% `TypeError` w/o `n`, 100% `IndexError` on small `n`, 100% compat fix | **20 / 20** `TypeError`, **20 / 20** `IndexError`, **20 / 20** backward-compatible with `n=None` | **SUPPORTED** |
| **H6a** | Eager `graphillion` import | Exactly 2 import files; 0 runtime calls in `sia`/`maximal_complex` | **2** files (`combinatorics.py:9`, `relations.py:9`); **0** runtime calls across 11 `sia` + 9 `maximal_complex` runs | **SUPPORTED** |
| **H7a** | Redundant cache clearing on tied states | >=1.15x speedup, 0 diff | **1.087x** speedup (`5.431s -> 4.997s`, 310 evals, max diff `0.0`) — below 1.15x bar | **REFUTED** |
| **H7b** | Zero-TV directional-cut ordering | >=5.0x speedup at `n=5`, 0 false zeros | **19.28x** at `n=4` (`0.0367s -> 0.0019s`), **113.0x** at `n=5` (`0.2525s -> 0.0022s`), **0 / 9** false zeros | **SUPPORTED** |
| **H8a** | `NullSIA._repr_columns` (`node_labels=None`) | 100% `AttributeError` on `repr()` | **4 / 4 (100.0%)** crash with `AttributeError` | **SUPPORTED** |
| **H8b** | `NullSIA._repr_columns` (`system_state`) | 100% `ValueError` on `repr()` | **1 / 1 (100.0%)** `NO_CAUSE`/`NO_EFFECT` null SIA crashes with `ValueError` | **SUPPORTED** |

---

## Detailed Audit Findings, Minimal Reproducers & Proposed Upstream Diffs

### Rank 1 (Critical Bug): Dead-code `if partitions == "GENERAL":` (`pyphi/new_big_phi/__init__.py:350-360`)
Inside `if partitions is None:`, line 352 checks `if partitions == "GENERAL":` instead of `if partition_scheme == "GENERAL":`. That branch can never execute. As a result, `is_disconnecting_partition` is never passed to `system_partitions()`, leaking **17** non-disconnecting partitions on a 3-node clique, **1,605** on a 4-node clique, **565,080** on a 5-node clique (OEIS A003030), and **4,096** on the 5-node star quorum `2211q2`. Worse, the unfiltered `GENERAL` generator emits the all-zeros no-op cut, causing `new_big_phi.sia(sub, partition_scheme="GENERAL")` to return **23 / 23 (100.0%) false zeros** (`phi == 0.0`) on truly irreducible `n = 3` and `n = 4` states. Fixing line 352 eliminates all false zeros (**0 / 23**).

**Minimal reproducer (7 lines):**
```python
import numpy as np, pyphi
from pyphi import new_big_phi
tpm = np.array([[0,0,0],[0,0,0],[1,0,1],[1,0,1],[0,0,0],[0,1,0],[1,0,1],[1,1,1]], float)
net = pyphi.Network(tpm)
sub = pyphi.Subsystem(net, (1, 1, 1))
sia = new_big_phi.sia(sub, partition_scheme="GENERAL")
print("buggy phi:", float(sia.phi))  # prints 0.0; true phi is 2.0
```

**Proposed upstream diff:**
```diff
--- a/pyphi/new_big_phi/__init__.py
+++ b/pyphi/new_big_phi/__init__.py
@@ -349,7 +349,7 @@ def sia(
     if partitions is None:
         filter_func = None
-        if partitions == "GENERAL":
+        if partition_scheme == "GENERAL":
 
             def is_disconnecting_partition(partition):
```

---

### Rank 2 (High Bug): `maximal_complex()` return-type mismatch & silent tie-breaking (`pyphi/new_big_phi/__init__.py:578-582`)
`irreducible_complexes()` yields `SystemIrreducibilityAnalysis` objects, yet `maximal_complex()` passes `default=NullPhiStructure()`. Across 72 deterministic `n = 3` forms, **293 / 293 (100.0%)** reducible states return `NullPhiStructure`, raising `AttributeError` when callers access `.node_indices`.

Furthermore, Python's `max()` silently returns the first tied complex in generator order with no `.ties` field. Across all `3! = 6` node permutations of the 72 forms, **33 / 72 (45.8%)** flip the physical node set of the returned maximal complex, and **11 / 72 (15.3%)** flip even its **cardinality** (for example, `B1_rand3_det_07` in state `(1, 0, 0)` flips between the 2-node complex `{0, 1}` and the 3-node complex `{0, 1, 2}`). On `A1_triad_AND`, `all_complexes()` yields subsystems in ascending size order (`1 -> 2 -> 3`), so `max()` always picks a tied 2-node dyad across all permutations — flipping identity between `{0, 1}` and `{1, 2}` while keeping cardinality at 2 (explaining the `H3b` sub-clause refutation).

**Minimal reproducer (7 lines):**
```python
import numpy as np, pyphi
from pyphi import new_big_phi
tpm = np.zeros((8, 3), float)
net = pyphi.Network(tpm)
mc = new_big_phi.maximal_complex(net, (0, 0, 0))
print(type(mc).__name__)  # NullPhiStructure instead of NullSystemIrreducibilityAnalysis
mc.node_indices  # AttributeError!
```

**Proposed upstream diff:**
```diff
--- a/pyphi/new_big_phi/__init__.py
+++ b/pyphi/new_big_phi/__init__.py
@@ -577,6 +577,6 @@ def irreducible_complexes(network, state, **kwargs):
 def maximal_complex(network, state, **kwargs):
     # TODO(4.0) parallelize
     return max(
-        irreducible_complexes(network, state, **kwargs), default=NullPhiStructure()
+        irreducible_complexes(network, state, **kwargs),
+        default=NullSystemIrreducibilityAnalysis(),
     )
```

---

### Rank 3 (High Bug — Newly Discovered): `NullSystemIrreducibilityAnalysis._repr_columns()` crashes (`pyphi/new_big_phi/__init__.py:179-191`)
Inspecting `NullSystemIrreducibilityAnalysis` during this audit revealed two 100%-reproducible crashes on `repr()`/`str()`:
1. Line 185 calls `self.node_labels.coerce_to_labels(self.node_indices)` unconditionally, crashing with `AttributeError: 'NoneType' object has no attribute 'coerce_to_labels'` whenever `node_labels is None` (**4 / 4** tested instances, including `repr(NullPhiStructure())` and `repr(maximal_complex(net, reducible_state))`).
2. Line 188 calls `columns.append(self.system_state._repr_columns())` instead of `columns.extend(...)`, nesting a list inside `columns` and crashing `fmt.align_columns()` with `ValueError` on every `NO_CAUSE` / `NO_EFFECT` null SIA (**1 / 1** reachable constant-zero form).

**Minimal reproducer (5 lines):**
```python
import numpy as np, pyphi
from pyphi import new_big_phi
repr(new_big_phi.NullSystemIrreducibilityAnalysis())  # AttributeError
net = pyphi.Network(np.zeros((8, 3), float), cm=np.ones((3, 3), int))
repr(new_big_phi.sia(pyphi.Subsystem(net, (0, 0, 0))))  # ValueError
```

**Proposed upstream diff:**
```diff
--- a/pyphi/new_big_phi/__init__.py
+++ b/pyphi/new_big_phi/__init__.py
@@ -179,13 +179,19 @@ class NullSystemIrreducibilityAnalysis(SystemIrreducibilityAnalysis):
     def _repr_columns(self):
+        if self.node_labels is not None and self.node_indices is not None:
+            subsystem_label = ",".join(
+                self.node_labels.coerce_to_labels(self.node_indices)
+            )
+        elif self.node_indices is not None:
+            subsystem_label = ",".join(map(str, self.node_indices))
+        else:
+            subsystem_label = None
         columns = [
-            (
-                "Subsystem",
-                ",".join(self.node_labels.coerce_to_labels(self.node_indices)),
-            ),
+            ("Subsystem", subsystem_label),
             (f"           {fmt.BIG_PHI}", self.phi),
         ]
         if self.system_state is not None:
-            columns.append(self.system_state._repr_columns())
+            columns.extend(self.system_state._repr_columns())
         if self.reasons:
             columns.append(("Reasons", ", ".join([r.name for r in self.reasons])))
         return columns
```

---

### Rank 4 (High Bug): Negative `sia.phi` node-relabeling symmetry breaking (`pyphi/new_big_phi/__init__.py:381-394`)
Because `MapReduce(..., shortcircuit_func=utils.is_falsy)` halts at the first partition with `phi <= 0` in list order, **105 / 116 (90.52%)** negative-`Phi` `(form, state)` pairs across 46 stochastic `n = 3, 4` forms violate node-permutation invariance, with discrepancies up to **2.260673 bits** (`A2_noisy_AND`, state `(0, 1, 1)`: `min = -2.260673`, `max = 0.0`, true full-partition minimum `-2.738930`).

**Informative refutation of H2b:** Removing `shortcircuit_func` eliminates **80%** of violations (`105/116 -> 21/116`), but **21 / 116 (18.1%)** pairs across 14 forms still vary across permutations (max spread **1.066918 bits**). Direct diagnostic checks confirmed why: every residual violation occurs on a state with tied maximal intrinsic-information cause/effect states (e.g. `A2_noisy_majority` with 4 cause ties, `A2_noisy_211q2` with 5 cause ties, `B2_rand3_stoch_04` with 4 cause ties), where permuting node labels changes which tied state appears first in `utils.all_states()` (`ties[0]`). Restoring full permutation invariance therefore requires fixing **both** Audit 2 (`shortcircuit_func`) and Audit 4 (state-tie resolution).

**Minimal reproducer (9 lines):**
```python
import numpy as np, pyphi
from pyphi import new_big_phi
tpm = np.zeros((8, 3))
for i in range(8):
    w, s, c = i & 1, (i >> 1) & 1, (i >> 2) & 1
    tpm[i] = [0.25 * s + 0.75 * c, w & c, 0.25 * s + 0.75 * w]
tpm = 0.99 * tpm + 0.01 * (1 - tpm)
net = pyphi.Network(tpm)
print(float(new_big_phi.sia(pyphi.Subsystem(net, (1, 1, 0))).phi),
      float(new_big_phi.sia(pyphi.Subsystem(net, (0, 1, 1))).phi))  # unequal!
```

**Proposed upstream diff:**
```diff
--- a/pyphi/new_big_phi/__init__.py
+++ b/pyphi/new_big_phi/__init__.py
@@ -387,7 +387,7 @@ def sia(
             repertoire_distance=repertoire_distance,
             directions=directions,
         ),
-        shortcircuit_func=utils.is_falsy,
+        shortcircuit_func=utils.is_falsy if config.SHORTCIRCUIT_SIA else None,
         desc="Evaluating partitions",
         **parallel_kwargs,
     ).run()
```

---

### Rank 5 (Medium Correctness): Silent state-tie `Phi` ambiguity (`pyphi/new_big_phi/__init__.py:48-61, 369-370`)
`subsystem.intrinsic_information()` computes all tied maximal intrinsic-information states and stores them on `.ties`, then returns `ties[0]`. Across 72 deterministic `n = 3` forms, **66 / 72 (91.7%)** exhibit tied `(cause, effect)` states, **16 / 72 (22.2%)** yield strictly different `sia.phi` values across tied states (up to **0.830075 bits** on `B1_rand3_det_34` state `(1, 1, 0)`), and **11 / 72 (15.3%)** flip the binary irreducibility verdict (`Phi > 0` vs `Phi == 0`) with **0** warnings emitted.

**Proposed upstream diff (emit `PyPhiWarning` when `sia()` silently selects `ties[0]`):**
```diff
--- a/pyphi/new_big_phi/__init__.py
+++ b/pyphi/new_big_phi/__init__.py
@@ -367,6 +367,12 @@ def sia(
     if system_state is None:
         system_state = system_intrinsic_information(subsystem, directions=directions)
+        if len(system_state.cause.ties) > 1 or len(system_state.effect.ties) > 1:
+            warnings.warn(
+                f"Tied maximal intrinsic-information states ({len(system_state.cause.ties)} cause, "
+                f"{len(system_state.effect.ties)} effect); sia() evaluates only ties[0].",
+                PyPhiWarning,
+            )
```

---

### Rank 6 (Medium Packaging): Eager `from graphillion import setset` blocking Python 3.13 (`pyphi/combinatorics.py:9`, `pyphi/relations.py:9`)
An AST scan of the entire `pyphi` package confirms `graphillion` is imported at top level in exactly two files: `pyphi/combinatorics.py:9` and `pyphi/relations.py:9`. Running `new_big_phi.sia()` (11 forms across `n = 3, 4, 5`) and `new_big_phi.maximal_complex()` (9 forms) with a stub raising `RuntimeError` on `setset` produced **0** runtime invocations. Guarding both imports with `try/except ImportError` lets PyPhi 4.0 system-level IIT run out of the box on Python 3.13 without building `graphillion`.

---

### Rank 7 (Medium Performance): Zero-TV directional-cut ordering & cache clearing (`pyphi/new_big_phi/__init__.py:372-392, 410-411`)
- **Zero-TV directional-cut ordering (H7b SUPPORTED):** Checking the TPM for an exact zero-TV directional cut `S -> T` (where `T`'s transition probabilities do not depend on `S`) and placing that valid `GeneralSetPartition` first in `partitions` hits `shortcircuit_func` on partition #1 with zero approximation. Speedup: **19.28x** at `n = 4` (`0.036708s -> 0.001904s`) and **113.0x** at `n = 5` (`0.252542s -> 0.002235s`), with **0 / 9** false zeros across all irreducible forms in Suites A1, C1, and D.
- **Cache clearing across tied `system_state`s (H7a REFUTED):** Setting `CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = False` across 310 tied-state `sia()` evaluations on 14 `n = 3, 4` subsystems yields exact numerical agreement (`max |Delta Phi| = 0.0`) but only a **1.087x** speedup (`5.431s -> 4.997s`, below the 1.15x threshold), because `evaluate_partition()` allocates a fresh `cut_subsystem` per partition.

---

### Rank 8 (Low Ergonomics): `GeneralKCut.cut_matrix(self, n)` requires `n` (`pyphi/models/cuts.py:301-305`)
Across 20 tested `GeneralKCut` and `GeneralSetPartition` instances (both dense `(0, 1, 2)` and sparse `(0, 2, 4)` indices), **20 / 20** raise `TypeError` on `.cut_matrix()` and **20 / 20** raise `IndexError` when `n <= max(node_indices)`. Defaulting `n=None` to `max(self.node_indices) + 1` (or `0` if empty) is **20 / 20** backward-compatible with explicit `n`.

---

## Reproducibility

```bash
# Full audit (132 forms, ~155s with --jobs 2)
/workspace/obgs-venv/bin/python org_frontier/studies/pyphi_4_0_invariant_audit/study.py --jobs 2

# Fast CI verification (~30s with --jobs 2)
/workspace/obgs-venv/bin/python org_frontier/studies/pyphi_4_0_invariant_audit/study.py --quick --jobs 2
```

All raw outputs are committed in `results/audit_summary.json`, `results/upstream_pr_candidates.json`, and `results/audit_details.csv`.
