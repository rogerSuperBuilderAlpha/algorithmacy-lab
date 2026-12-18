"""Reversible in-memory monkey-patch prototypes for confirmed PyPhi 4.0 bugs.

NEVER modifies site-packages/pyphi/ on disk. Every patch is implemented as a
context manager that restores the exact original attribute by identity on exit.
"""

from __future__ import annotations

import contextlib
import itertools
import warnings
from itertools import product
from typing import Iterator

import numpy as np

from pyphi import connectivity, distribution, labels, partition, registry, subsystem, validate
from pyphi.direction import Direction
from pyphi.models.cuts import Part


@contextlib.contextmanager
def patch_symmetric_cut_matrices() -> Iterator[None]:
    """PATCH-01 (PYPHI-GPS-01): Fix pyphi.partition._cut_matrices(n, symmetric=True).

    For n >= 4, np.triu_indices(n, k=1) and np.tril_indices(n, k=-1) enumerate
    off-diagonal pairs in different orders, producing asymmetric cut matrices.
    """
    orig = partition._cut_matrices

    def _fixed_cut_matrices(n, symmetric=False):
        repeat = n**2 - n
        if symmetric:
            repeat = repeat // 2
        mid = repeat // 2
        for combination in itertools.islice(product([0, 1], repeat=repeat), 1, None):
            cm = np.zeros([n, n], dtype=int)
            if symmetric:
                cm[np.triu_indices(n, k=1)] = combination
                cm = cm + cm.T
            else:
                cm[np.triu_indices(n, k=1)] = combination[:mid]
                cm[np.tril_indices(n, k=-1)] = combination[mid:]
            yield cm

    partition._cut_matrices = _fixed_cut_matrices
    try:
        yield
    finally:
        partition._cut_matrices = orig


@contextlib.contextmanager
def patch_subsystem_empty_mech_cause_repertoire() -> Iterator[None]:
    """PATCH-02 (PYPHI-GPS-02): Fix Subsystem.cause_repertoire((), purview) shape.

    Passes self.network.node_indices (not self.node_indices) to
    max_entropy_distribution so empty-mechanism cause repertoires match the
    dimensionality and axis alignment of non-empty cause repertoires on proper
    subsystems.
    """
    orig = subsystem.Subsystem.cause_repertoire

    def _fixed_cause_repertoire(self, mechanism, purview, **kwargs):
        if not purview:
            return np.array([1.0])
        if not mechanism:
            return distribution.max_entropy_distribution(
                self.network.node_indices, purview
            )
        return self._cause_repertoire(mechanism, purview)

    subsystem.Subsystem.cause_repertoire = _fixed_cause_repertoire
    try:
        yield
    finally:
        subsystem.Subsystem.cause_repertoire = orig


@contextlib.contextmanager
def patch_node_labels_coercion() -> Iterator[None]:
    """PATCH-03 (PYPHI-GPS-03): Fix NodeLabels.coerce_to_indices & coerce_to_labels.

    1. coerce_to_labels(None) returns self.labels (not self.node_indices).
    2. Materializes single-use iterables once before type inspection.
    3. Accepts all np.integer subtypes (not just np.int64).
    """
    orig_c2i = labels.NodeLabels.coerce_to_indices
    orig_c2l = labels.NodeLabels.coerce_to_labels

    def _fixed_coerce_to_indices(self, nodes):
        if nodes is None:
            return self.node_indices
        nodes = tuple(nodes)
        if all(isinstance(node, str) for node in nodes):
            indices = self.labels2indices(nodes)
        else:
            indices = map(int, nodes)
        return tuple(sorted(set(indices)))

    def _fixed_coerce_to_labels(self, nodes):
        if nodes is None:
            return self.labels
        nodes = tuple(nodes)
        if all(isinstance(node, (int, np.integer)) for node in nodes):
            out = self.indices2labels(nodes)
        else:
            out = nodes
        return tuple(out)

    labels.NodeLabels.coerce_to_indices = _fixed_coerce_to_indices
    labels.NodeLabels.coerce_to_labels = _fixed_coerce_to_labels
    try:
        yield
    finally:
        labels.NodeLabels.coerce_to_indices = orig_c2i
        labels.NodeLabels.coerce_to_labels = orig_c2l


@contextlib.contextmanager
def patch_k_partitions_bounds() -> Iterator[None]:
    """PATCH-04 (PYPHI-GPS-04): Fix pyphi.partition.k_partitions for k > n."""
    orig = partition.k_partitions

    def _fixed_k_partitions(collection, k):
        collection = list(collection)
        n = len(collection)
        if n == 0 or k < 1 or k > n:
            return []
        if k == 1:
            return [[collection]]
        if k == n:
            return [[[item] for item in collection]]
        a = [0] * (n + 1)
        for j in range(1, k + 1):
            a[n - k + j] = j - 1
        return partition._f(k, n, 0, n, a, k, collection)

    partition.k_partitions = _fixed_k_partitions
    try:
        yield
    finally:
        partition.k_partitions = orig


@contextlib.contextmanager
def patch_connectivity_edge_cases() -> Iterator[None]:
    """PATCH-05 (PYPHI-GPS-05): Fix block_cm, subadjacency, is_full, causally_significant_nodes."""
    orig_block_cm = connectivity.block_cm
    orig_subadj = connectivity.subadjacency
    orig_is_full = connectivity.is_full
    orig_csn = connectivity.causally_significant_nodes
    orig_in = connectivity.get_inputs_from_cm
    orig_out = connectivity.get_outputs_from_cm

    def _fixed_subadjacency(cm, source, target=None):
        cm = np.asarray(cm)
        if target is None:
            target = source
        return cm[np.ix_(source, target)]

    def _fixed_get_inputs(index, cm):
        cm = np.asarray(cm)
        return tuple(i for i in range(cm.shape[0]) if cm[i, index])

    def _fixed_get_outputs(index, cm):
        cm = np.asarray(cm)
        return tuple(i for i in range(cm.shape[0]) if cm[index, i])

    def _fixed_csn(cm):
        cm = np.asarray(cm)
        if cm.size == 0:
            return ()
        inputs = cm.sum(0)
        outputs = cm.sum(1)
        mask = np.logical_and(inputs > 0, outputs > 0)
        return tuple(int(i) for i in np.where(mask)[0])

    def _fixed_is_full(cm, nodes1, nodes2):
        if not nodes1 or not nodes2:
            return True
        sub = _fixed_subadjacency(cm, nodes1, nodes2)
        return bool(sub.sum(0).all() and sub.sum(1).all())

    def _fixed_block_cm(cm):
        cm = np.asarray(cm)
        if cm.size == 0:
            return True
        if np.any(cm.sum(1) == 0) or np.any(cm.sum(0) == 0):
            return True
        if cm.shape[0] <= 1 or cm.shape[1] <= 1:
            return False

        outputs = list(range(cm.shape[1]))

        def outputs_of(nodes):
            return np.where(cm[nodes, :].sum(0))[0]

        def inputs_to(nodes):
            return np.where(cm[:, nodes].sum(1))[0]

        sources = [int(np.argmax(cm.sum(1)))]
        sinks = outputs_of(sources)
        sink_inputs = inputs_to(sinks)

        while True:
            if np.array_equal(sinks, outputs) and len(sink_inputs) == cm.shape[0]:
                return False
            if np.array_equal(sink_inputs, sources):
                return True
            sources = sink_inputs
            sinks = outputs_of(sources)
            sink_inputs = inputs_to(sinks)

    connectivity.block_cm = _fixed_block_cm
    connectivity.subadjacency = _fixed_subadjacency
    connectivity.is_full = _fixed_is_full
    connectivity.causally_significant_nodes = _fixed_csn
    connectivity.get_inputs_from_cm = _fixed_get_inputs
    connectivity.get_outputs_from_cm = _fixed_get_outputs
    try:
        yield
    finally:
        connectivity.block_cm = orig_block_cm
        connectivity.subadjacency = orig_subadj
        connectivity.is_full = orig_is_full
        connectivity.causally_significant_nodes = orig_csn
        connectivity.get_inputs_from_cm = orig_in
        connectivity.get_outputs_from_cm = orig_out


@contextlib.contextmanager
def patch_direction_flip() -> Iterator[None]:
    """PATCH-06 (PYPHI-GPS-06): Reject Direction.BIDIRECTIONAL in Direction.flip()."""
    orig = Direction.flip

    def _fixed_flip(self):
        if self == Direction.CAUSE:
            return Direction.EFFECT
        if self == Direction.EFFECT:
            return Direction.CAUSE
        validate.direction(self)
        raise ValueError(f"Cannot flip direction {self!r}")

    Direction.flip = _fixed_flip
    try:
        yield
    finally:
        Direction.flip = orig


@contextlib.contextmanager
def patch_partition_duplication_and_complete() -> Iterator[None]:
    """PATCH-07 (PYPHI-GPS-07): Deduplicate directed_bipartition_of_one(n=2),
    guard complete_partition on empty mechanism/purview, and isolate cached
    bipartition_indices from caller mutation.
    """
    orig_dbo = partition.directed_bipartition_of_one
    orig_cp = partition.complete_partition
    orig_bi = partition.bipartition_indices

    def _fixed_dbo(seq):
        bipartitions = list(partition.bipartition_of_one(seq))
        if len(bipartitions) == 2:
            # For n == 2, bipartition_of_one already yields ((a,), (b,)) and ((b,), (a,))
            return iter(bipartitions)
        return itertools.chain(bipartitions, partition.reverse_elements(bipartitions))

    def _fixed_complete_partition(mechanism, purview):
        if not mechanism or not purview:
            return partition.CompletePartition(Part((), purview), Part(mechanism, ()))
        n_parts = len(next(partition.mip_partitions(mechanism, purview)))
        parts = [Part((), ())] * (n_parts - 2) + [Part((), purview), Part(mechanism, ())]
        return partition.CompletePartition(*parts)

    def _fixed_bipartition_indices(N: int):
        return list(orig_bi(N))

    partition.directed_bipartition_of_one = _fixed_dbo
    partition.complete_partition = _fixed_complete_partition
    partition.bipartition_indices = _fixed_bipartition_indices
    try:
        yield
    finally:
        partition.directed_bipartition_of_one = orig_dbo
        partition.complete_partition = orig_cp
        partition.bipartition_indices = orig_bi


@contextlib.contextmanager
def patch_subsystem_clear_caches() -> Iterator[None]:
    """PATCH-08 (PYPHI-GPS-08): Include forward repertoire caches in Subsystem.clear_caches/cache_info."""
    orig_clear = subsystem.Subsystem.clear_caches
    orig_info = subsystem.Subsystem.cache_info

    def _fixed_clear_caches(self):
        self._single_node_repertoire_cache.clear()
        self._repertoire_cache.clear()
        self._forward_repertoire_cache.clear()
        self._unconstrained_forward_repertoire_cache.clear()

    def _fixed_cache_info(self):
        return {
            "single_node_repertoire": self._single_node_repertoire_cache.info(),
            "repertoire": self._repertoire_cache.info(),
            "forward_repertoire": self._forward_repertoire_cache.info(),
            "unconstrained_forward_repertoire": self._unconstrained_forward_repertoire_cache.info(),
        }

    subsystem.Subsystem.clear_caches = _fixed_clear_caches
    subsystem.Subsystem.cache_info = _fixed_cache_info
    try:
        yield
    finally:
        subsystem.Subsystem.clear_caches = orig_clear
        subsystem.Subsystem.cache_info = orig_info


@contextlib.contextmanager
def patch_validate_node_labels_and_registry() -> Iterator[None]:
    """PATCH-09 (PYPHI-GPS-09): Reject duplicate node_indices in validate.node_labels
    and warn on duplicate Registry.register overwrites.
    """
    orig_vnl = validate.node_labels
    orig_reg = registry.Registry.register

    def _fixed_validate_node_labels(node_labels, node_indices):
        orig_vnl(node_labels, node_indices)
        if len(node_indices) != len(set(node_indices)):
            raise ValueError(f"Node indices {node_indices} must be unique.")

    def _fixed_register(self, name: str, *, overwrite: bool = False):
        def register_func(func):
            if name in self.store and not overwrite:
                warnings.warn(
                    f"Overwriting existing registry entry '{name}' in {type(self).__name__}",
                    UserWarning,
                    stacklevel=2,
                )
            self.store[name] = func
            return func

        return register_func

    validate.node_labels = _fixed_validate_node_labels
    registry.Registry.register = _fixed_register
    try:
        yield
    finally:
        validate.node_labels = orig_vnl
        registry.Registry.register = orig_reg


@contextlib.contextmanager
def all_patches() -> Iterator[None]:
    """Apply all 9 reversible patches together and cleanly restore on exit."""
    with contextlib.ExitStack() as stack:
        for cm in (
            patch_symmetric_cut_matrices,
            patch_subsystem_empty_mech_cause_repertoire,
            patch_node_labels_coercion,
            patch_k_partitions_bounds,
            patch_connectivity_edge_cases,
            patch_direction_flip,
            patch_partition_duplication_and_complete,
            patch_subsystem_clear_caches,
            patch_validate_node_labels_and_registry,
        ):
            stack.enter_context(cm())
        yield
