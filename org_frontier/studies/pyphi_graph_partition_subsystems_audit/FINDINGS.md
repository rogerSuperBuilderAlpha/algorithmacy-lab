# Findings: PyPhi 4.0 Graph, Partition, Subsystem, Connectivity, and Labels Audit

**Study slug**: `pyphi_graph_partition_subsystems_audit`  
**Date**: 2026-12-18  
**Branch**: `study/dec18-pyphi-graph-partition-audit`  
**Pinned PyPhi**: `b78d0e342` (`/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`, 77 `.py` files; read-only on disk)  
**Environment**: `/workspace/obgs-venv/bin/python` (Python 3.13, exact IIT 4.0, `--jobs 2`; unused `graphillion` stub disclosed)

## Executive Summary

We audited six hitherto-unaudited core PyPhi 4.0 modules—`pyphi/partition.py`, `pyphi/subsystem.py`, `pyphi/connectivity.py`, `pyphi/labels.py`, `pyphi/registry.py`, and `pyphi/direction.py` (plus `pyphi/validate.py` where `NodeLabels` delegates)—running **128 targeted probes** and **36 exact IIT 4.0 `sia()` calls** (1.334 s full run; 1.705 s `--quick`). Note that `pyphi/new_big_phi/system_cuts.py` does not exist in pinned `b78d0e342`; system-cut generation lives in `pyphi/partition.py`.

- **Pre-registered hypotheses**: **6/6 SUPPORTED** (`H1`–`H6`).
- **Pre-registered controls**: **3/3 PASSED** (`C1` 77/77 SHA-256 unchanged; `C2` baseline `sia()` deterministic with `max |ΔΦ| = 0.0` across all 12 canonical `n = 3, 4` states; `C3` 100% clean identity teardown across all 19 patched symbols, registries, and `pyphi.config`).
- **Upstream PR candidates**: **9 confirmed, ranked bugs** (`PYPHI-GPS-01` through `PYPHI-GPS-09`), **9/9** resolved by reversible in-memory patch prototypes in `patches.py` with `0.0` drift on canonical IIT 4.0 `sia()` outputs.

## Hypothesis Verdicts

| Hypothesis | Verdict | Key Empirical Evidence (`results/summary.json`) |
|---|---|---|
| **H1** (`partition.py`) | **SUPPORTED** | `_cut_matrices(n, symmetric=True)` yields **32/63 (50.8%)** asymmetric matrices at `n = 4` and **992/1,023 (97.0%)`** at `n = 5`; `k_partitions` violates Stirling `S(n, k) = 0` on **14/35** `(n, k)` grid cells (empty blocks for `k > n`, `IndexError` at `n = 1, k = 5, 6`); `directed_bipartition_of_one((0, 1))` emits **4 items / 2 unique**; `bipartition_indices(3)` returns the same mutable `list` object. |
| **H2** (`subsystem.py`) | **SUPPORTED** | `Subsystem.cause_repertoire((), purview)` mismatches non-empty `cause_repertoire` shape on **20/22** tested subsystems (every proper subset of `n = 3` and `n = 4`, matching only on full networks); on `S = (0, 1) ⊂ (0, 1, 2)`, `partitioned_repertoire(Direction.CAUSE, bp, repertoire_distance="L1")` returns shape `(2, 1, 2)` vs `(2, 2, 1)`, broadcasting `ur - pr` to `(2, 2, 2)`; `clear_caches()` leaves `_unconstrained_forward_repertoire_cache` populated (`[0, 1] -> [0, 1]`) and `cache_info()` omits both forward caches. |
| **H3** (`connectivity.py`) | **SUPPORTED** | `block_cm` produces **5/12 false positives** (connected `1×2`, `1×3`, `2×1`, `3×1`, `1×1` matrices misclassified as reducible); **6/6** `ArrayLike`-annotated functions crash on plain Python lists; `is_full()` returns `numpy.bool` (not Python `bool`); `causally_significant_nodes()` returns `numpy.int64` elements (not Python `int`). |
| **H4** (`labels.py`, `validate.py`) | **SUPPORTED** | `coerce_to_labels(None)` returns `(0, 1, 2)` instead of `('A', 'B', 'C')`, crashing `label_string(None, (1, 0, 1))` with `AttributeError`; **4/6** integer dtypes (`np.int32`, `np.int16`, `np.int8`, `np.uint8`) fail coercion; generator inputs corrupt `coerce_to_indices` (`(1,)` on int gen, `()` on str gen) and silently corrupt `Subsystem(net3, state, nodes=gen)`; `NodeLabels(('A', 'B'), (0, 0))` is accepted without error. |
| **H5** (`direction.py`, `registry.py`) | **SUPPORTED** | `Direction.BIDIRECTIONAL.flip()` silently returns `Direction.CAUSE` (`flip().flip() == EFFECT`, violating involution and contradicting `Direction.order()`); `Registry.register("DUP")` silently overwrites without warning. |
| **H6** (Reversible patches) | **SUPPORTED** | **9/9** patches in `patches.py` eliminate 100% of targeted failures, pass clean teardown (`9/9`), and produce `max |ΔΦ| = 0.0` with 100% exact partition agreement on all 12 canonical `n = 3, 4` `sia()` calls under `all_patches()`. |

## Ranked Upstream PyPhi 4.0 PR Candidates (`results/pyphi_audit.json`)

1. **`PYPHI-GPS-01` (Critical — `pyphi/partition.py:738-745`)**: `_cut_matrices(n, symmetric=True)` assigns the same flat `combination` to `np.triu_indices(n, k=1)` and `np.tril_indices(n, k=-1)`. Because `triu_indices` and `tril_indices` enumerate off-diagonal entries in different orders for `n >= 4`, **32/63** (`n = 4`) and **992/1,023** (`n = 5`) supposedly symmetric cut matrices are asymmetric (`cm != cm.T`), breaking `GENERAL_BIDIRECTIONAL` system partitions for all `n >= 4`. **Fix (`PATCH-01`)**: populate upper triangle and set `cm = cm + cm.T`.
2. **`PYPHI-GPS-02` (Critical — `pyphi/subsystem.py:382-383`)**: `Subsystem.cause_repertoire((), purview)` calls `max_entropy_distribution(self.node_indices, purview)` instead of `self.network.node_indices`. On every proper subsystem (`20/20` proper subsets tested), the returned tensor has `ndim == len(S)` instead of `len(N)`. In `partitioned_repertoire(Direction.CAUSE, bp, repertoire_distance="L1")` on `S = (0, 1) ⊂ (0, 1, 2)`, NumPy right-aligns `(1, 2)` against `(2, 1, 1)` to produce `(2, 1, 2)` instead of `(2, 2, 1)`, putting Node 1 on Node 2's axis and broadcasting `ur - pr` to `(2, 2, 2)`. **Fix (`PATCH-02`)**: pass `self.network.node_indices`.
3. **`PYPHI-GPS-03` (High — `pyphi/labels.py:98-121`)**: `NodeLabels.coerce_to_labels(None)` returns `self.node_indices` (crashing `label_string(None, state)` with `AttributeError`), misses `np.int32`/`np.int16`/`np.int8`/`np.uint8`, and both `coerce_to_indices` and `coerce_to_labels` iterate `nodes` twice—exhausting generators so `Subsystem(net3, state, nodes=(i for i in (0, 1)))` silently drops node `0` (`node_indices == (1,)`) and string generators silently build an empty `Subsystem(())`. **Fix (`PATCH-03`)**: return `self.labels` for `None`, materialize `tuple(nodes)` once, and check `(int, np.integer)`.
4. **`PYPHI-GPS-04` (High — `pyphi/partition.py:358-368`)**: `k_partitions(collection, k)` omits `k > n`, violating Stirling `S(n, k) = 0` on **14/35** tested `(n, k)` pairs—emitting empty blocks (e.g. `[[[], [0], [1]]]`) and raising `IndexError` when `k` exceeds `2n + 2`. **Fix (`PATCH-04`)**: return `[]` when `k > n`.
5. **`PYPHI-GPS-05` (High — `pyphi/connectivity.py:118-155, 216-238`)**: `block_cm()` falsely returns `True` on connected `1×m` and `m×1` matrices (5/12 false positives); 6 `ArrayLike` functions crash on Python lists; `is_full()` returns `numpy.bool` and `causally_significant_nodes()` returns `numpy.int64` tuples. **Fix (`PATCH-05`)**: `np.asarray(cm)`, guard `shape[0] <= 1 or shape[1] <= 1`, check full sink/source coverage before returning `True`, cast to Python `bool`/`int`.
6. **`PYPHI-GPS-06` (Medium — `pyphi/direction.py:58-63`)**: `Direction.BIDIRECTIONAL.flip()` silently returns `Direction.CAUSE`, breaking involution and contradicting `Direction.order()`. **Fix (`PATCH-06`)**: validate via `validate.direction(self)` so `BIDIRECTIONAL` raises `ValueError`.
7. **`PYPHI-GPS-07` (Medium — `pyphi/partition.py:34-60, 175-196, 584-596`)**: `directed_bipartition_of_one((0, 1))` duplicates every cut (4 items, 2 unique); `complete_partition()` raises `StopIteration` on empty mechanism or purview (3/5 cases); `bipartition_indices()` returns a cached mutable `list`. **Fix (`PATCH-07`)**: skip redundant reversal at `n == 2`, handle empty mech/purview in `complete_partition`, return fresh list copy.
8. **`PYPHI-GPS-08` (Medium — `pyphi/subsystem.py:222-233`)**: `Subsystem.clear_caches()` and `cache_info()` omit `_forward_repertoire_cache` and `_unconstrained_forward_repertoire_cache`. **Fix (`PATCH-08`)**: clear and report all four caches.
9. **`PYPHI-GPS-09` (Low — `pyphi/validate.py:68-76; pyphi/registry.py:23-35`)**: `validate.node_labels()` accepts duplicate `node_indices` (silently breaking `_i2l` bijection), and `Registry.register()` silently overwrites existing keys. **Fix (`PATCH-09`)**: check `len(node_indices) == len(set(node_indices))` and warn on duplicate registration unless `overwrite=True`.

## Artifacts

- `hypotheses.md` — pre-registered hypotheses and controls (Commit 1)
- `patches.py` — 9 reversible in-memory patch context managers (`PATCH-01`–`PATCH-09`, `all_patches()`)
- `study.py` — reproducible audit driver (`--quick` < 2 s; full < 3 s)
- `results/summary.json` — full controls, verdicts, and pillar metrics
- `results/pyphi_audit.json` — ranked upstream PR candidates with `file:line` and minimal reproducers
- `results/partition_matrix.csv`, `results/subsystem_connectivity_matrix.csv`, `results/labels_direction_registry_matrix.csv`, `results/patch_verification.csv`
