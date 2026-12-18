# Pre-Registered Hypotheses & Controls: PyPhi 4.0 Graph, Partition, Subsystem, Connectivity, and Labels Audit

**Study slug**: `pyphi_graph_partition_subsystems_audit`  
**Date**: 2026-12-18  
**Pinned PyPhi commit**: `b78d0e342` (`/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`, 77 `.py` files; strictly read-only on disk)  
**Environment**: `/workspace/obgs-venv/bin/python` (Python 3.13, exact IIT 4.0, max `--jobs 2`; unused `graphillion` stub disclosed)

## Scope

This audit targets hitherto-unaudited core PyPhi 4.0 modules:
1. `pyphi/partition.py` (and system-partition / cut-matrix generation used by `pyphi/new_big_phi/__init__.py`; note `pyphi/new_big_phi/system_cuts.py` does not exist in pinned `b78d0e342`).
2. `pyphi/subsystem.py` (`Subsystem` construction, background conditioning, `proper_state`, `cause_repertoire`/`effect_repertoire`/`partitioned_repertoire`, `apply_cut`, cache lifecycle).
3. `pyphi/connectivity.py` (`is_strong`, `is_weak`, `is_full`, `get_inputs_from_cm`, `get_outputs_from_cm`, `causally_significant_nodes`, `block_cm`, `block_reducible`, `relevant_connections`, `subadjacency`).
4. `pyphi/labels.py`, `pyphi/registry.py`, and `pyphi/direction.py` (`NodeLabels`, `Registry`, `Direction`).
5. Reversible in-memory monkey-patch prototypes (`patches.py`) verifying each fix without modifying `site-packages/pyphi/`.

## Pre-Registered Falsifiable Hypotheses

### H1 — `pyphi/partition.py`: Symmetric cut-matrix corruption ($n \ge 4$), `k_partitions` $k > n$ boundary violation, and `directed_bipartition_of_one` duplication
- **Prediction**:
  1. `_cut_matrices(n, symmetric=True)` (and therefore `system_partitions(..., partition_scheme="GENERAL_BIDIRECTIONAL")`) produces asymmetric cut matrices (`cm != cm.T`) for all $n \ge 4$ because `np.triu_indices(n, k=1)` and `np.tril_indices(n, k=-1)` pair mismatched off-diagonal coordinates for $n \ge 4$.
  2. `k_partitions(collection, k)` violates $S(n, k) = 0$ for $k > n$: it emits invalid partitions containing empty blocks when $k = n + 1$ and corrupts indices / raises `IndexError` when $k > n + 1$.
  3. `directed_bipartition_of_one(seq)` yields duplicate bipartitions when `len(seq) == 2` (4 items, only 2 unique), and `@cache`-backed `bipartition_indices(N)` returns a mutable `list` whose in-place mutation permanently corrupts the global cache.
- **Falsification**: Refuted if `_cut_matrices(4, symmetric=True)` yields 100% symmetric matrices, `k_partitions([0, 1], k)` returns `[]` for all $k > 2$, and `directed_bipartition_of_one((0, 1))` yields 2 unique items with no duplicates.

### H2 — `pyphi/subsystem.py`: Empty-mechanism `cause_repertoire` shape/axis mismatch on proper subsystems & incomplete cache teardown
- **Prediction**:
  1. For any proper subsystem ($|S| < |N|$), `Subsystem.cause_repertoire((), purview)` calls `max_entropy_distribution(self.node_indices, purview)` instead of `self.network.node_indices`, returning a tensor with `ndim == len(S)` instead of `len(N)`, disagreeing with non-empty `cause_repertoire(m, purview)` and causing shape/axis corruption or crashes in `partitioned_repertoire(Direction.CAUSE, ...)` (under non-GID metrics) and non-contiguous subsystems.
  2. `Subsystem.clear_caches()` and `Subsystem.cache_info()` omit `_forward_repertoire_cache` and `_unconstrained_forward_repertoire_cache`, leaving forward caches stale after `clear_caches()`.
- **Falsification**: Refuted if `sub.cause_repertoire((), purview).shape == repertoire_shape(net.node_indices, purview)` for all proper subsystems of a 3-node network and `sub.clear_caches()` empties all four repertoire caches.

### H3 — `pyphi/connectivity.py`: `block_cm` false positives on $1 \times m$ / $m \times 1$ matrices, empty-CM crash, and `ArrayLike` / return-type defects
- **Prediction**:
  1. `block_cm(cm)` falsely returns `True` (block-reducible) on connected $1 \times m$ ($m \ge 2$, e.g. `[[1, 1]]`) and $m \times 1$ ($m \ge 2$, e.g. `[[1], [1]]`) connectivity matrices and raises `ValueError` on an empty $0 \times 0$ matrix.
  2. Functions annotated `ArrayLike` (`subadjacency`, `block_cm`, `causally_significant_nodes`, `get_inputs_from_cm`, `get_outputs_from_cm`, `is_full`) raise `AttributeError`/`TypeError` when given plain Python lists; `is_full()` returns `np.bool_` rather than Python `bool`; and `causally_significant_nodes()` returns `np.int64` elements rather than native Python `int`.
- **Falsification**: Refuted if `block_cm` returns `False` on `[[1, 1]]` and `[[1], [1]]`, handles `0x0` without crashing, and `is_full` / `causally_significant_nodes` return native Python `bool` / `int`.

### H4 — `pyphi/labels.py`: `NodeLabels` coercion defects on `None`, `np.integer`, single-use iterables, and duplicate `node_indices`
- **Prediction**:
  1. `NodeLabels.coerce_to_labels(None)` returns `self.node_indices` (integers) instead of `self.labels`, causing `label_string(None, state)` to crash with `AttributeError: 'int' object has no attribute 'upper'`.
  2. `NodeLabels.coerce_to_labels()` checks `isinstance(node, (int, np.int64))` rather than `(int, np.integer)`, failing to coerce `np.int32`/`np.int16`/`np.int8`/`np.uint8`.
  3. Both `coerce_to_indices()` and `coerce_to_labels()` iterate `nodes` twice, exhausting single-use iterators/generators and silently returning `()` (causing `Subsystem(net, state, nodes=(i for i in (0, 1)))` to silently build an empty subsystem).
  4. `validate.node_labels` allows duplicate `node_indices`, silently corrupting `_i2l`.
- **Falsification**: Refuted if `coerce_to_labels(None) == nl.labels`, `label_string(None, state)` returns a formatted string, `np.int32` indices coerce to labels, generator inputs preserve all elements, and duplicate `node_indices` raise `ValueError`.

### H5 — `pyphi/direction.py` & `pyphi/registry.py`: `Direction.BIDIRECTIONAL.flip()` silent corruption and `Registry` overwrite/ergonomics defects
- **Prediction**:
  1. `Direction.BIDIRECTIONAL.flip()` silently returns `Direction.CAUSE` instead of raising `ValueError` (violating involution `d.flip().flip() == d` and contradicting `Direction.order()`).
  2. `Registry.register(name)` silently overwrites an already-registered entry without warning or opt-in flag, and `Registry.__getitem__` raises a `KeyError` with unformatted list output while exposing mutable `store`.
- **Falsification**: Refuted if `Direction.BIDIRECTIONAL.flip()` raises `ValueError` (or satisfies involution) and `Registry.register()` guards against accidental duplicate overwrites.

### H6 — Reversible in-memory patch verification
- **Prediction**: Clean, reversible in-memory monkey-patch context managers in `patches.py` resolve 100% of confirmed bugs across `partition.py`, `subsystem.py`, `connectivity.py`, `labels.py`, and `direction.py` while preserving bit-for-bit identical IIT 4.0 `sia()` outputs on canonical 3-node and 4-node networks and restoring all original PyPhi attributes cleanly on exit.
- **Falsification**: Refuted if any patch fails its targeted reproducer, alters baseline canonical `sia()` results, or leaves residual state after context exit.

## Pre-Registered Controls

- **C1 (77-file SHA-256 integrity)**: All 77 `.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` must have identical SHA-256 digests before and after the full audit and patch-verification suite.
- **C2 (Baseline `sia` determinism)**: Exact IIT 4.0 `pyphi.new_big_phi.sia` run twice on canonical 3-node and 4-node test networks (pre-audit and post-audit) must produce bit-for-bit identical `phi`, `normalized_phi`, and `partition` (`max |ΔΦ| == 0.0`).
- **C3 (Clean teardown)**: After every patch context manager exits, all patched symbols must restore by identity (`is original`), `pyphi.config` must match its pre-audit snapshot, and `partition_types` / `system_partition_types` registries must match their pre-audit keys.
