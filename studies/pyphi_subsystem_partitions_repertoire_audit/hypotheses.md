# Pre-Registered Hypotheses & Defect Catalog: PyPhi 4.0 Core Subsystem, Partitions, Repertoires, Relations & Metrics Audit

- **Study ID:** `pyphi_subsystem_partitions_repertoire_audit`
- **Branch:** `study/dec18-pyphi-subsystem-partitions-audit`
- **Date:** 2026-12-18
- **Target PyPhi build:** PyPhi 4.0 pinned commit `b78d0e342` (`/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`, 77 `.py` files; strictly read-only on disk)
- **Scope note on `distance.py`:** In PyPhi 4.0 (`b78d0e342`), legacy `pyphi/distance.py` has been refactored into `pyphi/metrics/distribution.py` and `pyphi/metrics/ces.py`; both modules are audited here alongside `new_big_phi/__init__.py`, `partition.py`, `subsystem.py`, `relations.py`, and `distribution.py`.
- **Environment disclosure:** The venv contains a minimal `graphillion.py` stub (`/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`) because `graphillion` C++ extensions cannot be built on this box; probes in `relations.py` target pure-Python classes (`RelationFace`, `Relation`, `ConcreteRelations`, `AnalyticalRelations`) that do not depend on `graphillion.setset`.

---

## Pre-Registered Defect Catalog (`PYPHI-SPR-01` – `PYPHI-SPR-11`)

All 11 defects were identified by read-only static source inspection prior to executing any probe or patch.

| ID | Module & Lines | Severity | Pre-Registered Defect |
|---|---|---|---|
| `PYPHI-SPR-01` | `new_big_phi/__init__.py:350-367` | **Critical** | Dead-code `if partitions == "GENERAL":` nested inside `if partitions is None:` (intended `if partition_scheme == "GENERAL":`), silently disabling `is_disconnecting_partition` filtering for `GENERAL` system partitions. |
| `PYPHI-SPR-02` | `metrics/distribution.py:664-666`, `new_big_phi/__init__.py:251-254` | **Critical** | `pointwise_mutual_information_vector(p, q)` calls `np.nan_to_num(np.log2(p / q), nan=0.0)` without `posinf=0.0, neginf=0.0`, producing `±1.7976931348623157e+308` on zero probabilities; `evaluate_partition()` propagates negative GID `phi` unclamped into `sia()`, where larger `normalization_factor` amplifies negative `normalized_phi` to win the MIP. |
| `PYPHI-SPR-03` | `subsystem.py:1039-1056`, `new_big_phi/__init__.py:51-62, 369-409` | **Critical** | `Subsystem.intrinsic_information()` compares raw floats for ties and returns `ties[0]` in little-endian index order; `new_big_phi.sia()` evaluates partitions against only that single tied `system_state`, causing node-relabeling (C2) asymmetries in `sia.phi`. |
| `PYPHI-SPR-04` | `new_big_phi/__init__.py:425, 576-582` | **High** | `maximal_complex()` uses `default=NullPhiStructure()` (wrong return type vs `SystemIrreducibilityAnalysis`), `PhiStructure._SIA_INHERITED_ATTRIBUTES` omits `node_indices`/`node_labels` (raising `AttributeError`), and `max()` breaks equal-`phi` ties by subsystem enumeration order (relabeling flips). |
| `PYPHI-SPR-05` | `new_big_phi/__init__.py:146-148, 159-165, 178-190` | **High** | `SystemIrreducibilityAnalysis.to_json()` unconditionally runs `del dct["_ties"]` (`KeyError` if `.ties` never accessed); `NullSystemIrreducibilityAnalysis._repr_columns()` crashes when `node_labels is None` (`AttributeError`) and calls `columns.append(...)` instead of `extend(...)` when `system_state is not None` (`ValueError` in `repr()`); `SystemIrreducibilityAnalysis._repr_columns()` crashes on enum `reasons` (`TypeError`). |
| `PYPHI-SPR-06` | `partition.py:584-596, 721-745` | **Critical** | `_cut_matrices(n, symmetric=True)` writes the same row-major `combination` into `np.triu_indices(n, k=1)` and `np.tril_indices(n, k=-1)`, emitting asymmetric matrices for `n >= 4` (32/63 for `n=4`, 960/1023 for `n=5`) and corrupting `GENERAL_BIDIRECTIONAL`; `complete_partition((), ())` raises `StopIteration`. |
| `PYPHI-SPR-07` | `subsystem.py:1032-1036, 1262-1288` | **High** | `Subsystem.intrinsic_information()` omits `repertoire_distance=repertoire_distance, direction=direction` in its non-GID `else:` branch (crashing with `TypeError` under default GID config when passed e.g. `"IIT_4.0_SMALL_PHI"` or `"APMI"`); `all_distinctions(**kwargs)` forwards `**kwargs` to `distinction(self, mechanism)`, raising `TypeError`. |
| `PYPHI-SPR-08` | `distribution.py:59-72, 90-99, 146-166` | **Critical** | `distribution.unflatten(repertoire, purview, N)` calls `repertoire_shape(purview, N)` (swapped args and `int` passed as iterable), unconditionally raising `TypeError` on every call, and crashes on `repertoire=None`; `independent()` uses exact `np.array_equal` (false negatives on float rounding) and crashes on 0-D arrays; `purview_size(None)` raises `TypeError`. |
| `PYPHI-SPR-09` | `relations.py:32-51, 95-100, 138-155, 261-267` | **High** | `RelationFace.to_json()`/`from_json()` omits `phi` (raising `ValueError` on round-trip); `@total_ordering` is misapplied to method `RelationFace.__lt__` instead of the class (so `<` compares `phi` while `<=`/`>`/`>=` inherit `frozenset` subset comparisons); empty `RelationFace([], phi=0.0)` and `Relation([])` crash on `.overlap`/`.congruent_overlap`/`.purview`/`.phi`; `AnalyticalRelations.to_json()` crashes with `TypeError`. |
| `PYPHI-SPR-10` | `metrics/distribution.py:191-193, 307-346, 561-589` | **High** | `psq2()` and `mp2q()` use `len(p)` instead of `p.size` (wrong on all `ndim >= 2` repertoires); `mp2q()` produces `NaN` on `0/0` entries (even `mp2q(p, p)`); `intrinsic_difference()` returns `+inf` when `p > 0, q == 0` (violating its own docstring); `_hamming_matrix(N < 0)` silently returns wrong matrices via negative list indexing. |
| `PYPHI-SPR-11` | `metrics/ces.py:184, 206-210` | **Critical** | `metrics.ces.emd(C1, C2)` calls `distribution.EMD.compute(concepts_only_in_C1, concepts_only_in_C2)` instead of `_emd(concepts_only_in_C1, concepts_only_in_C2)`, crashing on every non-trivial CES pair and leaving `_emd()` unreachable; inside `_emd()`, `d2[-1] = sum(d1) - sum(d2)` produces negative mass when `sum(d2) > sum(d1)`. |

---

## Pre-Registered Hypotheses (`H1` – `H6`)

- **H1 (Baseline Reproducibility):** Every pre-registered defect `PYPHI-SPR-01` through `PYPHI-SPR-11` reproduces deterministically on unmodified PyPhi 4.0 (`b78d0e342`) across 100% of its pre-registered probes.
- **H2 (Individual Patch Efficacy):** Each reversible context-manager patch in `patches.py` resolves 100% of the probes for its target defect when applied individually.
- **H3 (Combined Patch Composition):** Applying all 11 patches simultaneously via `all_patches()` resolves 100% of all probes across all 11 defects with zero cross-patch regressions or conflicts.
- **H4 (Root-Cause Resolution of C2 Relabeling & Negative `sia.phi`):** Patching `PYPHI-SPR-02` eliminates 100% of negative raw `sia.phi` values and `±1e308` GID overflows on test networks, and patching `PYPHI-SPR-03` eliminates 100% of C2 node-relabeling asymmetries on tied-state 3- and 4-node networks.
- **H5 (Partition & Distribution Mathematical Exactness):** Patching `PYPHI-SPR-06`, `PYPHI-SPR-08`, and `PYPHI-SPR-10` restores 100% matrix symmetry in `_cut_matrices(n, symmetric=True)` for `n = 2..5`, exact `flatten`/`unflatten` round-trips across `big_endian in {False, True}`, exact `independent()` detection on product distributions, and exact `psq2`/`mp2q`/`intrinsic_difference` values on multi-dimensional repertoires.
- **H6 (Strict Non-Mutation & Canonical IIT 4.0 Invariance):** All three controls (`C1`, `C2`, `C3`) pass with zero disk mutation, zero teardown drift, and `max |ΔΦ| = 0.000000` bits on canonical non-buggy IIT 4.0 networks.

---

## Pre-Registered Controls (`C1` – `C3`)

- **C1 (Read-Only `site-packages/pyphi/` Integrity):** Compute individual and combined SHA-256 hashes over all 77 `.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` before and after the full audit run; require `0/77` files modified and identical combined SHA-256.
- **C2 (Clean In-Memory Teardown):** After exiting every individual patch context manager and `all_patches()`, re-run the baseline probes and verify 100% of baseline defect behaviors are restored (zero leaked monkey-patches).
- **C3 (Canonical IIT 4.0 `sia()` Invariance):** On a suite of canonical non-buggy, non-tied 2-, 3-, and 4-node networks (including `pyphi.examples.basic_network()`, deterministic/noisy feedback rings, and asymmetric triads across multiple states), compare exact `new_big_phi.sia()` before and inside `all_patches()`; require `max |ΔΦ| = 0.000000` bits and 100% identical MIP cuts.
