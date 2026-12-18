# Findings: PyPhi 4.0 Models, Metrics, Distribution, Serialization & Compute Audit

**Study**: `studies/pyphi_models_metrics_distance_serialization_audit/`  
**PyPhi target**: pinned commit `b78d0e342` (`/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`)  
**Interpreter**: `/workspace/obgs-venv/bin/python` (Python 3.13)  
**Environment disclosures**:
- An unused `graphillion.py` stub is present in `site-packages`; this audit sets `RELATION_COMPUTATION = "ANALYTICAL"` and never relies on `graphillion`.
- Optional `pyemd` is not installed in this environment; `pyphi/metrics/ces.py` bugs (`PYPHI-MMS-02`) are verified using a strict 3-argument signature- and non-negativity-checking dummy EMD backend so the test isolates the PyPhi bugs directly.
- **Disk immutability**: `site-packages/pyphi/` was never modified on disk. All 77 `pyphi/**/*.py` files had bit-identical SHA-256 digests before and after execution (`0` modified files).

---

## Executive Summary

| Metric | Value | Source |
|---|---|---|
| Total audit probes | `114` (`94` defect + `20` control) | `results/summary.json` |
| Baseline defect failures | `91 / 94` (3/6 float outer-product pairs happened to round identically in IEEE-754) | `results/probe_matrix.csv` |
| Patchable probes passing under patches | `92 / 92` (`100%`; 2 probes document the intentional legacy 3.0 vs 4.0 `sia_partitions` boundary) | `results/probe_matrix.csv` |
| Upstream issues reproduced | `11 / 11` (3 Critical, 6 High, 2 Medium) | `results/pyphi_audit.json` |
| Reversible patch prototypes verified | `11 / 11` (`PATCH-01`–`PATCH-11`, 100% clean `is`-identity teardown) | `results/patch_verification.csv` |
| Exact IIT 4.0 `sia()` calls (canonical invariance) | `49` (`24` canonical states × baseline + all-patches + 1 fixture) | `results/canonical_sia_invariance.csv` |
| Max canonical `\|ΔΦ\|` under all 11 patches | `0.0` bits (100% exact `system_state` and `partition` match) | `results/summary.json` |
| Controls passed | `3 / 3` (`C1`, `C2`, `C3`) | `results/summary.json` |
| Pre-registered hypotheses supported | `6 / 6` (`H1`–`H6`) | `results/summary.json` |
| Full local runtime | `3.71 s` | `results/summary.json` |

---

## Hypothesis Verdicts (H1–H6)

- **H1 — SUPPORTED**: All three distribution/metrics defect clusters (`PYPHI-MMS-02`, `PYPHI-MMS-03`, `PYPHI-MMS-04`) reproduced cleanly (`39` baseline failures across `42` defect probes).
- **H2 — SUPPORTED**: All four model equality/hashing/ordering/formatting defect clusters (`PYPHI-MMS-07`, `PYPHI-MMS-08`, `PYPHI-MMS-09`, `PYPHI-MMS-10`) reproduced `100%` (`24 / 24` defect probes failed on baseline).
- **H3 — SUPPORTED**: Both JSON serialization defect clusters (`PYPHI-MMS-05`, `PYPHI-MMS-06`) reproduced `100%` (`18 / 18` defect probes failed on baseline), and baseline working round-trips emitted `PyPhiWarning` tie-loss drops (`46` on `PhiStructure_Analytical`, `11` on `SIA4`, `4` on `RIA`, `1` each on `NullSIA` and `NullPhiStructure`).
- **H4 — SUPPORTED**: Both compute-layer defect clusters (`PYPHI-MMS-01`, `PYPHI-MMS-11`) and both legacy-vs-4.0 `sia_partitions` friction probes reproduced `100%` (`10 / 10` probes).
- **H5 — SUPPORTED**: All `11 / 11` reversible in-memory patches (`PATCH-01`–`PATCH-11`) eliminated `92 / 92` patchable failures, restored `100%` of original attributes by object identity on exit, and produced `max |ΔΦ| = 0.0` bits across all `24` canonical 2-node and 3-node states (`49` exact IIT 4.0 `sia()` calls).
- **H6 — SUPPORTED**: `77 / 77` `pyphi/**/*.py` files were SHA-256 identical before and after the run (`0` modified), and the full audit completed in `3.71 s` (`< 45 s`).

---

## Controls (C1–C3)

- **C1 (Canonical IIT 4.0 `sia()` Invariance) — PASS**: Across 4 canonical networks (`copy2_noisy`, `xor_and2_noisy`, `xor_and_copy3_noisy`, `maj_or_xor3_noisy`; 24 states total), baseline and `all_patches()` matched bit-for-bit (`max |ΔΦ| = 0.0`, `24/24` `system_state` matches, `24/24` `partition` matches).
- **C2 (Valid Baseline Inputs) — PASS**: All `20 / 20` control probes (valid `distribution` calls, full-support metric axioms for `L1`/`KLD`/`ENTROPY_DIFFERENCE`/`ID`/`AID`/`PMI`/`WPMI`, and working `jsonify` round-trips on `Network`, `Subsystem`, `Cut`, `SIA4`, `RIA`) passed on unpatched PyPhi.
- **C3 (Disk SHA-256 & Patch Teardown) — PASS**: `0 / 77` `pyphi/**/*.py` files modified on disk, and all `11 / 11` context managers mutated attributes inside `with` and restored exact original object identity (`is`) upon exit.

---

## Ranked Upstream PyPhi 4.0 PR Candidates

### Critical Severity
1. **`PYPHI-MMS-01` (`pyphi/compute/subsystem.py:200, 205, 313, 360, 435`, `PATCH-01`, 6/6 reproduced & fixed)**  
   `_ces()` and `_sia_map_reduce()` pass `{"parallel": config.PARALLEL_CUT_EVALUATION}` to `MapReduce`. Because `config.PARALLEL_CUT_EVALUATION` is a non-empty `dict` (`{"parallel": False, ...}`), `bool(dict)` is `True`, forcing parallel execution and raising `MissingOptionalDependenciesError` on *every* serial `compute.sia()`, `major_complex()`, `all_complexes()`, and `condensed()` call when `pyphi[parallel]` is not installed. In addition, `SYSTEM_CUTS = "CONCEPT_STYLE"` crashes because `sia_concept_style()` rejects `**kwargs` and `ConceptStyleSystem.concept()` rejects `directions`/`progress`.
2. **`PYPHI-MMS-02` (`pyphi/metrics/ces.py:95-101, 169, 184-188, 209`, `PATCH-02`, 2/2 reproduced & fixed)**  
   `ces.emd()` calls `distribution.EMD.compute(concepts_only_in_C1, concepts_only_in_C2)` instead of `_emd(concepts_only_in_C1, concepts_only_in_C2)`; `emd_concept_distance()` calls removed `Concept.expand_cause_repertoire()`/`expand_effect_repertoire()` methods; and `_emd()` assigns negative mass to `d2[-1]` when `sum(C2.phis) > sum(C1.phis)`.
3. **`PYPHI-MMS-03` (`pyphi/distribution.py:59-72, 146-165`, `PATCH-03`, 13/16 baseline failures, 16/16 fixed)**  
   `distribution.unflatten()` passes swapped arguments `(purview, N)` to `repertoire_shape(all_node_indices, purview)`, raising `TypeError: argument of type 'int' is not iterable` on 100% of calls, and omits a `None` guard despite its docstring. `distribution.independent()` uses exact `np.array_equal` (3/6 false negatives on exact floating-point outer products) and crashes with `IndexError` on 0-d arrays.

### High Severity
4. **`PYPHI-MMS-04` (`pyphi/metrics/distribution.py:224-233, 286-296, 320-322, 345, 588, 661-666`, `PATCH-04`, 24/24 reproduced & fixed)**  
   `pointwise_mutual_information_vector()` and `APMI` call `np.nan_to_num(np.log2(p / q), nan=0.0)` without `posinf`/`neginf`, turning `±inf` into `±1.7976931348623157e+308` and poisoning `generalized_intrinsic_difference()` on zero-mass support mismatches; `mp2q()` returns `NaN` on shared zeros; `psq2()` and `mp2q()` use `len(p)` instead of `p.size` on n-D repertoires (2× error on 2×2 repertoires); `intrinsic_difference()` returns `+inf` when `p_i > 0, q_i == 0` contrary to its docstring; `l1()` and `hamming_emd()` crash on Python `list` `ArrayLike` inputs.
5. **`PYPHI-MMS-05` (`pyphi/jsonify.py:54-98, 137-145`, `PATCH-05`, 12/12 reproduced & fixed)**  
   `_loadable_models()` has a class-name collision where `pyphi.new_big_phi.SystemIrreducibilityAnalysis` silently overwrites `pyphi.models.SystemIrreducibilityAnalysis`, and omits `SystemPartition`, `NullPhiStructure`, `NullSystemIrreducibilityAnalysis`, `CompleteSystemPartition`, `CompleteGeneralKCut`, and `CompleteGeneralSetPartition`. `jsonify()` only converts `np.int32`/`int64`/`float64`, crashing on `np.int8`/`int16`/`uint8`/`float32`/`bool_`.
6. **`PYPHI-MMS-06` (`pyphi/new_big_phi/__init__.py:159-165`, `pyphi/models/subsystem.py:422-432`, `pyphi/models/cuts.py:327-332`, `pyphi/relations.py:299-345`, `PATCH-06`, 6/6 reproduced & fixed)**  
   `jsonify.dumps()` crashes on `PhiStructure` with `AnalyticalRelations` (`TypeError: 'AnalyticalRelations' object is not iterable`), on `NullPhiStructure`/`NullSystemIrreducibilityAnalysis` (`KeyError: '_ties'`, plus duplicate-kwarg `TypeError` on `loads()`), and on IIT 3.0 `SystemIrreducibilityAnalysis` (`AttributeError: 'small_phi_time'`). `GeneralKCut.from_json()` leaves `_cut_matrix` as a nested Python `tuple` instead of `np.ndarray`.
7. **`PYPHI-MMS-07` (`pyphi/models/cuts.py:189-190, 202-225`, `PATCH-07`, 6/6 reproduced & fixed)**  
   `SystemPartition` inherits `Cut.__eq__`/`__hash__` and silently ignores `.direction` (`CAUSE == EFFECT` is `True`); `Cut.format()` calls `fmt.fmt_part(self)`, always crashing with `AttributeError`.
8. **`PYPHI-MMS-08` (`pyphi/models/cmp.py:60-76, 100-115`, `PATCH-08`, 8/8 reproduced & fixed)**  
   `Orderable.__le__`/`__ge__` fail total preorder consistency (`a <= b` and `b <= a` both `False` for distinct equal-`order_by()` objects); `numpy_aware_eq()` ignores dictionary values (`{"a": 1} == {"a": 2}` returns `True`), depends on set iteration order (`{0, 8} != {8, 0}`), and crashes on unsized iterables (generators).
9. **`PYPHI-MMS-09` (`pyphi/models/mechanism.py:391-413`, `pyphi/models/subsystem.py:402-420`, `PATCH-09`, 5/5 reproduced & fixed)**  
   Hash–equality contract violations (`a == b` yet `hash(a) != hash(b)`) in `RepertoireIrreducibilityAnalysis` (permuted `mechanism` tuple or different `specified_state`) and `SystemIrreducibilityAnalysis` (`phi` within `PRECISION`); `SystemIrreducibilityAnalysis.__bool__` returns `True` for negative `phi`.

### Medium Severity
10. **`PYPHI-MMS-10` (`pyphi/models/subsystem.py:126-129`, `pyphi/models/fmt.py:385-408, 688-735`, `PATCH-10`, 5/5 reproduced & fixed)**  
    `CauseEffectStructure.__repr__` crashes at `REPR_VERBOSITY=0` on removed `subsystem` attribute; `fmt_number()` crashes on `NaN`/`±inf` when `PRINT_FRACTIONS=True`; `fmt_sia_4()` crashes with `AttributeError` on real IIT 4.0 `SystemIrreducibilityAnalysis` instances.
11. **`PYPHI-MMS-11` (`pyphi/compute/network.py:93, 126-138`, `PATCH-11`, 2/2 reproduced & fixed)**  
    `all_complexes()` and `major_complex()` hardcode `total = 2 ** len(network) - 1` instead of `2 ** len(network.causally_significant_nodes) - 1` and `major_complex()` omits forwarding subsystem `**kwargs` to `possible_complexes()`.
