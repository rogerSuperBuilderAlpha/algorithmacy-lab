"""Reversible in-memory patches for PyPhi 4.0 defects PYPHI-NVCT-01..11.

All patches operate strictly in memory via context managers and never touch any
file on disk under site-packages/pyphi/. Exiting any context manager restores
every patched attribute to its exact pre-patch object identity.
"""

from __future__ import annotations

import contextlib
import hashlib
import math
import operator
from itertools import chain, combinations, product

import numpy as np
from scipy.special import comb
from toolz import curry

import pyphi
from pyphi import connectivity, convert, network, node, timescale, utils, validate
from pyphi.labels import NodeLabels


PATCHED_TARGETS: list[tuple[object, str]] = [
    (timescale, "sparse"),
    (timescale, "run_tpm"),
    (timescale, "run_cm"),
    (utils, "np_hash"),
    (utils.np_hashable, "__eq__"),
    (network.Network, "_build_cm"),
    (network.Network, "from_json"),
    (node.Node, "__eq__"),
    (node.Node, "__lt__"),
    (node, "generate_nodes"),
    (connectivity, "subadjacency"),
    (connectivity, "apply_boundary_conditions_to_cm"),
    (connectivity, "get_inputs_from_cm"),
    (connectivity, "get_outputs_from_cm"),
    (connectivity, "causally_significant_nodes"),
    (connectivity, "block_cm"),
    (connectivity, "block_reducible"),
    (connectivity, "is_full"),
    (convert, "state2be_index"),
    (convert, "state2le_index"),
    (convert, "reverse_bits"),
    (convert, "be2le"),
    (convert, "le2be"),
    (convert, "be2le_state_by_state"),
    (convert, "le2be_state_by_state"),
    (convert, "state_by_state2state_by_node"),
    (convert, "sbs2sbn"),
    (validate, "connectivity_matrix"),
    (validate, "time_scale"),
    (validate, "coarse_grain"),
    (utils, "is_nonpositive"),
    (utils, "comb_indices"),
    (utils, "combs"),
    (utils, "all_same"),
    (utils, "all_are_equal"),
    (utils, "all_are_identical"),
    (utils, "all_extrema"),
    (utils, "all_minima"),
    (utils, "all_maxima"),
    (utils, "powerset"),
    (utils, "assume_integer"),
    (utils, "enforce_integer"),
]


def get_raw_attr(obj: object, attr: str) -> object:
    if isinstance(obj, type) and attr in obj.__dict__:
        return obj.__dict__[attr]
    return getattr(obj, attr)


@contextlib.contextmanager
def _swap(pairs: list[tuple[object, str, object]]):
    originals = [(obj, attr, get_raw_attr(obj, attr)) for obj, attr, _ in pairs]
    try:
        for obj, attr, val in pairs:
            setattr(obj, attr, val)
        yield
    finally:
        for obj, attr, orig in reversed(originals):
            setattr(obj, attr, orig)


@contextlib.contextmanager
def patch_nvct_01():
    """Fix timescale.sparse(), timescale.run_tpm(), and timescale.run_cm()."""

    def _sparse(matrix, threshold=0.1):
        arr = np.asarray(matrix)
        if arr.size == 0:
            return True
        return bool(np.sum(arr > 0) / arr.size < threshold)

    def _run_tpm(tpm, time_scale):
        if (
            isinstance(time_scale, bool)
            or not isinstance(time_scale, (int, np.integer))
            or time_scale <= 0
        ):
            raise ValueError("time scale must be a positive integer")
        sbs_tpm = convert.state_by_node2state_by_state(tpm)
        if timescale.sparse(sbs_tpm):
            out = timescale.sparse_time(sbs_tpm, int(time_scale))
        else:
            out = timescale.dense_time(sbs_tpm, int(time_scale))
        return convert.state_by_state2state_by_node(out)

    def _run_cm(cm, time_scale):
        if (
            isinstance(time_scale, bool)
            or not isinstance(time_scale, (int, np.integer))
            or time_scale < 0
        ):
            raise ValueError("time scale must be a non-negative integer")
        arr = np.asarray(cm)
        t = int(time_scale)
        if t == 0:
            return np.eye(arr.shape[0], dtype=arr.dtype)
        # Boolean binary exponentiation: exact reachability with zero int64 overflow
        base = (arr != 0).astype(np.bool_)
        acc = np.eye(arr.shape[0], dtype=np.bool_)
        exp = t
        while exp > 0:
            if exp & 1:
                acc = (acc.astype(np.int8) @ base.astype(np.int8)) > 0
            exp >>= 1
            if exp > 0:
                base = (base.astype(np.int8) @ base.astype(np.int8)) > 0
        return acc.astype(arr.dtype)

    with _swap([
        (timescale, "sparse", _sparse),
        (timescale, "run_tpm", _run_tpm),
        (timescale, "run_cm", _run_cm),
    ]):
        yield


@contextlib.contextmanager
def patch_nvct_02():
    """Fix Network and utils.np_hash / np_hashable hash-equality contract."""

    def _np_hash(a):
        if a is None:
            return hash(None)
        arr = np.ascontiguousarray(a)
        if np.issubdtype(arr.dtype, np.number) or arr.dtype == np.bool_:
            canon = arr.astype(np.float64, copy=True)
            canon[canon == 0] = 0.0
            h = hashlib.sha1()
            h.update(str(canon.shape).encode("ascii"))
            h.update(canon.tobytes())
            return int(h.hexdigest(), 16)
        return int(hashlib.sha1(arr.view(arr.dtype)).hexdigest(), 16)

    def _np_hashable_eq(self, other):
        if not isinstance(other, utils.np_hashable):
            return NotImplemented
        return np.array_equal(self._array, other._array)

    def _build_cm(self, cm):
        if cm is None:
            cm_arr = np.ones((self.size, self.size), dtype=int)
        else:
            cm_arr = np.array(cm)
        utils.np_immutable(cm_arr)
        return (cm_arr, utils.np_hash(cm_arr))

    with _swap([
        (utils, "np_hash", _np_hash),
        (utils.np_hashable, "__eq__", _np_hashable_eq),
        (network.Network, "_build_cm", _build_cm),
    ]):
        yield


@contextlib.contextmanager
def patch_nvct_03():
    """Fix Network.from_json() in-place mutation and subclass construction."""

    @classmethod
    def _from_json(cls, json_dict):
        data = dict(json_dict)
        data.pop("size", None)
        return cls(**data)

    with _swap([(network.Network, "from_json", _from_json)]):
        yield


@contextlib.contextmanager
def patch_nvct_04():
    """Fix Node.__eq__/__lt__ non-Node guards and generate_nodes default labels."""

    orig_eq = node.Node.__eq__

    def _node_eq(self, other):
        if not isinstance(other, node.Node):
            return NotImplemented
        return orig_eq(self, other)

    def _node_lt(self, other):
        if not isinstance(other, node.Node):
            return NotImplemented
        return self.index < other.index

    def _generate_nodes(cause_tpm, effect_tpm, cm, network_state, indices, node_labels=None):
        if node_labels is None:
            full_size = max(indices) + 1 if indices else 0
            node_labels = NodeLabels(None, tuple(range(full_size)))
        node_state = utils.state_of(indices, network_state)
        return tuple(
            node.Node(cause_tpm, effect_tpm, cm, index, state, node_labels)
            for index, state in zip(indices, node_state)
        )

    with _swap([
        (node.Node, "__eq__", _node_eq),
        (node.Node, "__lt__", _node_lt),
        (node, "generate_nodes", _generate_nodes),
    ]):
        yield


@contextlib.contextmanager
def patch_nvct_05():
    """Fix connectivity.block_cm() 1xk/kx1 false positives and ArrayLike handling."""

    orig_block_cm = connectivity.block_cm

    def _subadjacency(cm, source, target=None):
        arr = np.asarray(cm)
        if target is None:
            target = source
        return arr[np.ix_(source, target)]

    def _apply_bc(external_indices, cm):
        arr = np.array(cm, copy=True)
        arr[external_indices, :] = 0
        arr[:, external_indices] = 0
        return arr

    def _get_inputs(index, cm):
        arr = np.asarray(cm)
        return tuple(i for i in range(arr.shape[0]) if arr[i][index])

    def _get_outputs(index, cm):
        arr = np.asarray(cm)
        return tuple(i for i in range(arr.shape[0]) if arr[index][i])

    def _causally_sig(cm):
        arr = np.asarray(cm)
        inputs = arr.sum(0)
        outputs = arr.sum(1)
        return tuple(np.where(np.logical_and(inputs > 0, outputs > 0))[0])

    def _block_cm(cm):
        arr = np.asarray(cm)
        if arr.size == 0:
            return True
        if arr.shape[0] == 1 or arr.shape[1] == 1:
            return bool(not np.all(arr != 0))
        return bool(orig_block_cm(arr))

    def _block_reducible(cm, nodes1, nodes2):
        if not nodes1 or not nodes2:
            return True
        arr = np.asarray(cm)[np.ix_(nodes1, nodes2)]
        if not arr.sum(0).all() or not arr.sum(1).all():
            return True
        if len(nodes1) > 1 and len(nodes2) > 1:
            return _block_cm(arr)
        return False

    def _is_full(cm, nodes1, nodes2):
        if not nodes1 or not nodes2:
            return True
        arr = _subadjacency(cm, nodes1, nodes2)
        return bool(arr.sum(0).all() and arr.sum(1).all())

    with _swap([
        (connectivity, "subadjacency", _subadjacency),
        (connectivity, "apply_boundary_conditions_to_cm", _apply_bc),
        (connectivity, "get_inputs_from_cm", _get_inputs),
        (connectivity, "get_outputs_from_cm", _get_outputs),
        (connectivity, "causally_significant_nodes", _causally_sig),
        (connectivity, "block_cm", _block_cm),
        (connectivity, "block_reducible", _block_reducible),
        (connectivity, "is_full", _is_full),
    ]):
        yield


@contextlib.contextmanager
def patch_nvct_06():
    """Fix convert.state2{be,le}_index(()), reverse_bits bounds, and be2le_state_by_state."""

    def _state2be_index(state):
        if len(state) == 0:
            return 0
        return int("".join(str(int(n)) for n in state), 2)

    def _state2le_index(state):
        if len(state) == 0:
            return 0
        return int("".join(str(int(n)) for n in state[::-1]), 2)

    def _reverse_bits(i, n):
        if isinstance(n, bool) or not isinstance(n, (int, np.integer)) or n < 0:
            raise ValueError(f"bit width n must be a non-negative integer, got {n!r}")
        if isinstance(i, bool) or not isinstance(i, (int, np.integer)) or i < 0 or i >= (1 << int(n)):
            raise ValueError(f"index i={i!r} out of range for {n}-bit integer [0, {1 << int(n)})")
        if n == 0:
            return 0
        return int(bin(int(i))[2:].zfill(int(n))[::-1], 2)

    def _be2le(i, n):
        return _reverse_bits(i, n)

    def _is_pow2(k: int) -> bool:
        return k > 0 and (k & (k - 1)) == 0

    def _be2le_sbs(tpm):
        arr = np.asarray(tpm)
        if arr.ndim != 2:
            raise ValueError("state-by-state TPM must be 2-dimensional")
        R, C = arr.shape
        if not (_is_pow2(R) and _is_pow2(C)):
            raise ValueError(
                f"state-by-state TPM dimensions must be powers of 2; got shape {arr.shape}"
            )
        n_r = int(math.log2(R))
        n_c = int(math.log2(C))
        row_perm = [_reverse_bits(i, n_r) for i in range(R)]
        col_perm = [_reverse_bits(j, n_c) for j in range(C)]
        return arr[np.ix_(row_perm, col_perm)].copy()

    with _swap([
        (convert, "state2be_index", _state2be_index),
        (convert, "state2le_index", _state2le_index),
        (convert, "reverse_bits", _reverse_bits),
        (convert, "be2le", _be2le),
        (convert, "le2be", _be2le),
        (convert, "be2le_state_by_state", _be2le_sbs),
        (convert, "le2be_state_by_state", _be2le_sbs),
    ]):
        yield


@contextlib.contextmanager
def patch_nvct_07():
    """Fix convert.state_by_state2state_by_node rectangular support and roundoff cleanup."""

    def _is_pow2(k: int) -> bool:
        return k > 0 and (k & (k - 1)) == 0

    def _sbs2sbn(tpm):
        arr = np.asarray(tpm, dtype=float)
        if arr.ndim != 2:
            raise ValueError("state-by-state TPM must be 2-dimensional")
        S_prev, S_next = arr.shape
        if not (_is_pow2(S_prev) and _is_pow2(S_next)):
            raise ValueError(
                f"state-by-state TPM dimensions must be powers of 2; got shape {arr.shape}"
            )
        M = int(math.log2(S_prev))
        N = int(math.log2(S_next))
        next_states = [convert.le_index2state(j, N) for j in range(S_next)]
        node_on = np.array(
            [[next_states[j][n] for j in range(S_next)] for n in range(N)],
            dtype=float,
        )
        # Vectorized marginalization: (S_prev, S_next) @ (S_next, N) -> (S_prev, N)
        sbn_2d = arr @ node_on.T if N > 0 else np.zeros((S_prev, 0), dtype=float)
        # Eliminate 1e-16 summation drift while preserving genuine probabilities
        sbn_2d = np.clip(np.round(sbn_2d, 15), 0.0, 1.0)
        sbn_tpm = np.zeros([2] * M + [N], dtype=float)
        for i in range(S_prev):
            sbn_tpm[convert.le_index2state(i, M)] = sbn_2d[i]
        return sbn_tpm

    with _swap([
        (convert, "state_by_state2state_by_node", _sbs2sbn),
        (convert, "sbs2sbn", _sbs2sbn),
    ]):
        yield


@contextlib.contextmanager
def patch_nvct_08():
    """Fix validate.connectivity_matrix() empty-array bypass and validate.time_scale()."""

    def _connectivity_matrix(cm):
        arr = np.asarray(cm)
        if arr.ndim != 2:
            raise ValueError("Connectivity matrix must be 2-dimensional.")
        if arr.shape[0] != arr.shape[1]:
            raise ValueError("Connectivity matrix must be square.")
        if arr.size == 0:
            return True
        if not np.all(np.logical_or(arr == 1, arr == 0)):
            raise ValueError("Connectivity matrix must contain only binary values.")
        return True

    def _time_scale(ts):
        if isinstance(ts, (bool, np.bool_)) or not isinstance(ts, (int, np.integer)) or ts <= 0:
            raise ValueError("time scale must be a positive integer")

    with _swap([
        (validate, "connectivity_matrix", _connectivity_matrix),
        (validate, "time_scale", _time_scale),
    ]):
        yield


@contextlib.contextmanager
def patch_nvct_09():
    """Fix validate.coarse_grain() overlapping, empty, and non-binary groupings."""

    def _coarse_grain(cg):
        validate.partition(cg.partition)
        if len(cg.partition) != len(cg.grouping):
            raise ValueError("output and state groupings must be the same size")
        for part, group in zip(cg.partition, cg.grouping):
            if len(group) != 2:
                raise ValueError(
                    f"state grouping {group} must have exactly 2 groups (OFF and ON)"
                )
            g0, g1 = set(group[0]), set(group[1])
            if not g0 or not g1:
                raise ValueError(
                    f"state grouping {group} must have non-empty OFF and ON groups"
                )
            if not g0.isdisjoint(g1):
                raise ValueError(
                    f"state grouping {group} has overlapping OFF/ON elements: {g0 & g1}"
                )
            if set(range(len(part) + 1)) != (g0 | g1):
                raise ValueError(
                    f"elements in output grouping {part} do not match "
                    f"elements in state grouping {group}"
                )

    with _swap([(validate, "coarse_grain", _coarse_grain)]):
        yield


@contextlib.contextmanager
def patch_nvct_10():
    """Fix utils.is_nonpositive() precision gap and combs/comb_indices r=0 edge cases."""

    def _is_nonpositive(x):
        return not utils.is_positive(x)

    def _comb_indices(n, k):
        if k == 0:
            return np.empty((1, 0), dtype=int)
        count = comb(n, k, exact=True)
        indices = np.fromiter(
            chain.from_iterable(combinations(range(n), k)), int, count=(count * k)
        )
        return indices.reshape(-1, k)

    def _combs(a, r):
        arr = np.asarray(a)
        if r == 0:
            return np.empty((1, 0), dtype=arr.dtype)
        data_type = np.dtype([("", arr.dtype)] * r)
        b = np.fromiter(combinations(arr, r), data_type)
        return b.view(arr.dtype).reshape(-1, r)

    with _swap([
        (utils, "is_nonpositive", _is_nonpositive),
        (utils, "comb_indices", _comb_indices),
        (utils, "combs", _combs),
    ]):
        yield


@contextlib.contextmanager
def patch_nvct_11():
    """Fix utils.all_same/all_extrema sequences, powerset(min_size=None), assume/enforce_integer."""

    @curry
    def _all_same(comparison, seq):
        it = iter(seq)
        sentinel = object()
        first = next(it, sentinel)
        if first is sentinel:
            return True
        return all(comparison(first, other) for other in it)

    @curry
    def _all_extrema(comparison, seq, default=utils.NO_DEFAULT):
        it = iter(seq)
        extrema = []
        sentinel = object()
        current_extremum = next(it, sentinel)
        if current_extremum is sentinel:
            if default is utils.NO_DEFAULT:
                raise ValueError("Cannot find extrema of empty sequence without default")
            return [default]
        extrema.append(current_extremum)
        for element in it:
            if comparison(element, current_extremum):
                extrema = [element]
                current_extremum = element
            elif element == current_extremum:
                extrema.append(element)
        return extrema

    def _powerset(iterable, nonempty=False, reverse=False, min_size=0, max_size=None):
        items = list(iterable)
        if min_size is None:
            min_size = 0
        if nonempty and min_size <= 0:
            min_size = 1
        if max_size is None:
            max_size = len(items)
        seq_sizes = range(min_size, max_size + 1)
        if reverse:
            seq_sizes = reversed(seq_sizes)
            items.reverse()
        return chain.from_iterable(combinations(items, r) for r in seq_sizes)

    def _assume_integer(x):
        if isinstance(x, (float, np.floating)) and not float(x).is_integer():
            raise ValueError(f"expected integer, got {type(x)} {x}")
        return int(x)

    def _enforce_integer(i, name="", min=float("-inf")):
        if isinstance(i, bool) or not isinstance(i, (int, np.integer)) or i < min:
            if min == float("-inf"):
                raise ValueError(f"{name} must be an integer")
            raise ValueError(f"{name} must be an integer >= {min}")
        return int(i)

    with _swap([
        (utils, "all_same", _all_same),
        (utils, "all_are_equal", _all_same(utils.eq)),
        (utils, "all_are_identical", _all_same(operator.is_)),
        (utils, "all_extrema", _all_extrema),
        (utils, "all_minima", _all_extrema(operator.lt)),
        (utils, "all_maxima", _all_extrema(operator.gt)),
        (utils, "powerset", _powerset),
        (utils, "assume_integer", _assume_integer),
        (utils, "enforce_integer", _enforce_integer),
    ]):
        yield


PATCH_BY_ID = {
    "PYPHI-NVCT-01": patch_nvct_01,
    "PYPHI-NVCT-02": patch_nvct_02,
    "PYPHI-NVCT-03": patch_nvct_03,
    "PYPHI-NVCT-04": patch_nvct_04,
    "PYPHI-NVCT-05": patch_nvct_05,
    "PYPHI-NVCT-06": patch_nvct_06,
    "PYPHI-NVCT-07": patch_nvct_07,
    "PYPHI-NVCT-08": patch_nvct_08,
    "PYPHI-NVCT-09": patch_nvct_09,
    "PYPHI-NVCT-10": patch_nvct_10,
    "PYPHI-NVCT-11": patch_nvct_11,
}


@contextlib.contextmanager
def all_patches():
    """Apply all 11 reversible in-memory patches together."""
    with contextlib.ExitStack() as stack:
        for fn in PATCH_BY_ID.values():
            stack.enter_context(fn())
        yield
