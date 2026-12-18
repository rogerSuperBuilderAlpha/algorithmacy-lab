# Nine hidden bugs in PyPhi 4.0's core graph, partition, subsystem, and label modules—and verified fixes for all nine

*Every number below comes directly from [`org_frontier/studies/pyphi_graph_partition_subsystems_audit/`](../../org_frontier/studies/pyphi_graph_partition_subsystems_audit/).*

When you use Integrated Information Theory (IIT 4.0) to study multi-agent coordination, the scientific conclusions are only as reliable as the low-level machinery underneath them: how the library cuts a graph, builds a subsystem, checks connectivity, and maps node names to indices.

In this study we audited six core PyPhi 4.0 modules that had not been audited before—`partition.py`, `subsystem.py`, `connectivity.py`, `labels.py`, `registry.py`, and `direction.py`—against pinned PyPhi `b78d0e342` without modifying a single file on disk (verified by SHA-256 across all 77 PyPhi source files before and after).

Across 128 probes and 36 exact IIT 4.0 `sia()` checks, all six pre-registered hypotheses held, all three controls passed, and we found **nine concrete upstream bugs**, two of them critical.

## The two critical bugs

1. **Bidirectional general system cuts are silently asymmetric for every network of 4 or more nodes (`pyphi/partition.py:738-745`).**  
   To generate symmetric cut matrices for `GENERAL_BIDIRECTIONAL`, PyPhi assigns the same flat bit tuple to `np.triu_indices(n, k=1)` and `np.tril_indices(n, k=-1)`. At `n = 2` and `n = 3`, those two index lists happen to line up. Starting at `n = 4`, they do not: index 2 of the upper triangle is `(0, 3)`, while index 2 of the lower triangle is `(2, 1)`. As a result, **32 of 63 (50.8%)** supposedly symmetric cut matrices at `n = 4`—and **992 of 1,023 (97.0%)** at `n = 5`—are actually asymmetric (`cm != cm.T`). Filling the upper triangle and setting `cm = cm + cm.T` fixes 100% of them.

2. **Empty-mechanism cause repertoires have the wrong shape on every proper subsystem (`pyphi/subsystem.py:382-383`).**  
   When `mechanism` is empty, `Subsystem.cause_repertoire((), purview)` calls `max_entropy_distribution(self.node_indices, purview)` instead of `self.network.node_indices`. On all 20 proper subsystems we tested across 3-node and 4-node networks, the returned array had fewer dimensions than a non-empty cause repertoire (e.g., `(1, 2)` instead of `(1, 2, 1)`). When `partitioned_repertoire(Direction.CAUSE, ...)` multiplies that `(1, 2)` array against a `(2, 1, 1)` array on subsystem `(0, 1)` of a 3-node network, NumPy right-aligns the axes to `(2, 1, 2)` instead of `(2, 2, 1)`—quietly moving Node 1's probabilities onto Node 2's axis and broadcasting `ur - pr` to `(2, 2, 2)`.

## Seven more bugs ready for upstream PRs

- **`NodeLabels` coercion (`pyphi/labels.py:98-121`)**: `coerce_to_labels(None)` returns integer indices instead of labels (crashing `label_string(None, state)` with `AttributeError`); `np.int32`, `np.int16`, `np.int8`, and `np.uint8` fail coercion because the code only checks `(int, np.int64)`; and both coercion methods iterate `nodes` twice, exhausting single-use generators so `Subsystem(net, state, nodes=(i for i in (0, 1)))` silently drops node `0` and string generators silently build an empty subsystem.
- **`k_partitions` boundary (`pyphi/partition.py:358-368`)**: missing a `k > n` guard causes 14/35 `(n, k)` grid violations, emitting invalid partitions with empty blocks and raising `IndexError` when `k` is large enough.
- **`block_cm` and `connectivity.py` (`pyphi/connectivity.py:118-155, 216-238`)**: `block_cm` misclassifies connected `1×m` and `m×1` matrices as reducible (5/12 false positives); 6 functions annotated `ArrayLike` crash on plain Python lists; `is_full()` returns `numpy.bool` instead of Python `bool`; and `causally_significant_nodes()` returns `numpy.int64` instead of `int`.
- **`Direction.BIDIRECTIONAL.flip()` (`pyphi/direction.py:58-63`)**: silently returns `Direction.CAUSE` instead of raising `ValueError`, breaking involution (`flip().flip() == EFFECT`) and contradicting `Direction.order()`.
- **Partition duplication and empty-set crashes (`pyphi/partition.py:34-60, 175-196, 584-596`)**: `directed_bipartition_of_one((0, 1))` yields 4 items with only 2 unique; `complete_partition()` raises `StopIteration` on empty mechanism or purview; `bipartition_indices()` returns a cached mutable `list`.
- **Stale forward caches (`pyphi/subsystem.py:222-233`)**: `Subsystem.clear_caches()` and `cache_info()` omit `_forward_repertoire_cache` and `_unconstrained_forward_repertoire_cache`.
- **Duplicate indices & silent overwrites (`pyphi/validate.py:68-76; pyphi/registry.py:23-35`)**: `validate.node_labels()` accepts duplicate `node_indices`, and `Registry.register()` silently overwrites existing keys without warning.

## All nine fixes verified in memory

In `patches.py`, we built nine reversible in-memory patch context managers (`PATCH-01` through `PATCH-09`). Every patch eliminates its target failure, restores the exact original PyPhi symbol on exit, leaves all 77 PyPhi source files untouched on disk, and preserves bit-for-bit identical IIT 4.0 `sia()` values (`max |ΔΦ| = 0.0`) across all 12 canonical 3-node and 4-node test states.
