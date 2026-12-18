"""Upstream PyPhi 4.0 engineering audit:
pyphi/convert.py, pyphi/tpm.py (+ data_structures/array_like.py),
pyphi/direction.py (+ jsonify round-trip), pyphi/connectivity.py, pyphi/utils.py.

Strictly read-only with respect to site-packages/pyphi/ on disk.
All prototype fixes are applied solely in memory via reversible context managers.
"""

from __future__ import annotations

import argparse
import contextlib
import copy
import csv
import hashlib
import json
import math
import os
import time
from itertools import chain, combinations
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Tuple

import numpy as np
os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")
import pyphi
from pyphi import connectivity, convert, direction, exceptions, jsonify, tpm as tpm_mod, utils
from pyphi.conf import config
from pyphi.data_structures.array_like import ArrayLike
from pyphi.direction import Direction
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False


# ---------------------------------------------------------------------------
# SHA-256 disk integrity (Control C3)
# ---------------------------------------------------------------------------
def pyphi_sha256_manifest() -> Dict[str, str]:
    root = Path(pyphi.__file__).resolve().parent
    manifest: Dict[str, str] = {}
    for p in sorted(root.rglob("*.py")):
        rel = str(p.relative_to(root))
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        manifest[rel] = h
    return manifest


# ---------------------------------------------------------------------------
# Reversible in-memory patch prototypes
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_convert():
    orig_reverse_bits = convert.reverse_bits
    orig_be2le = convert.be2le
    orig_le2be = convert.le2be
    orig_b2l = convert.b2l
    orig_l2b = convert.l2b
    orig_s2be = convert.state2be_index
    orig_s2le = convert.state2le_index
    orig_s2b = convert.s2b
    orig_s2l = convert.s2l
    orig_be2le_sbs = convert.be2le_state_by_state
    orig_le2be_sbs = convert.le2be_state_by_state
    orig_b2l_sbs = convert.b2l_sbs
    orig_l2b_sbs = convert.l2b_sbs
    orig_to_md = convert.to_multidimensional
    orig_to_md_alias = convert.to_md
    orig_sbs2sbn = convert.state_by_state2state_by_node
    orig_sbs2sbn_alias = convert.sbs2sbn

    def _is_pow2(k: int) -> bool:
        return k > 0 and (k & (k - 1)) == 0

    def _reverse_bits(i, n):
        if i < 0 or n < 0:
            raise ValueError(f"reverse_bits requires i >= 0 and n >= 0, got i={i}, n={n}")
        if n == 0:
            if i != 0:
                raise ValueError(f"i={i} overflows n=0 bits")
            return 0
        if i >= (1 << n):
            raise ValueError(f"i={i} overflows n={n} bits (max {(1 << n) - 1})")
        return int(bin(i)[2:].zfill(n)[::-1], 2)

    def _state2be_index(state):
        if len(state) == 0:
            return 0
        return int("".join(str(int(n)) for n in state), 2)

    def _state2le_index(state):
        if len(state) == 0:
            return 0
        return int("".join(str(int(n)) for n in state[::-1]), 2)

    def _be2le_state_by_state(tpm):
        tpm = np.asarray(tpm)
        if tpm.ndim != 2:
            raise ValueError("State-by-state TPM must be 2-dimensional")
        r, c = tpm.shape
        if not (_is_pow2(r) and _is_pow2(c)):
            raise ValueError(f"State-by-state TPM dimensions must be powers of 2, got {tpm.shape}")
        n_prev = int(math.log2(r))
        n_next = int(math.log2(c))
        row_perm = [_reverse_bits(i, n_prev) for i in range(r)]
        col_perm = [_reverse_bits(j, n_next) for j in range(c)]
        return tpm[np.ix_(row_perm, col_perm)]

    def _to_multidimensional(tpm):
        arr = np.array(tpm, dtype=float)
        # Preserve existing multidimensional SBN with singleton (conditioned/marginalized) axes
        if arr.ndim > 2 and all(d in (1, 2) for d in arr.shape[:-1]):
            return arr
        prod_prev = int(np.prod(arr.shape[:-1]))
        if not _is_pow2(prod_prev):
            raise ValueError(f"Leading TPM dimensions product must be a power of 2, got {arr.shape}")
        n_prev = int(math.log2(prod_prev))
        n_next = arr.shape[-1]
        return arr.reshape([2] * n_prev + [n_next], order="F").astype(float)

    def _state_by_state2state_by_node(tpm):
        arr = np.asarray(tpm, dtype=float)
        if arr.ndim != 2:
            raise ValueError(f"State-by-state TPM must be 2-dimensional, got {arr.ndim}D")
        S_prev, S_next = arr.shape
        if not (_is_pow2(S_prev) and _is_pow2(S_next)):
            raise ValueError(f"State-by-state TPM shape must have power-of-2 dimensions, got {arr.shape}")
        N_prev = int(math.log2(S_prev))
        N_next = int(math.log2(S_next))
        sbn_tpm = np.zeros([2] * N_prev + [N_next], dtype=float)
        next_states = {j: convert.le_index2state(j, N_next) for j in range(S_next)}
        prev_states = {i: convert.le_index2state(i, N_prev) for i in range(S_prev)}
        node_on = np.array([[next_states[j][n] for j in range(S_next)] for n in range(N_next)], dtype=float)
        on_probs = arr @ node_on.T  # shape (S_prev, N_next)
        for i, state in prev_states.items():
            sbn_tpm[state] = on_probs[i]
        return sbn_tpm

    convert.reverse_bits = _reverse_bits
    convert.be2le = _reverse_bits
    convert.le2be = _reverse_bits
    convert.b2l = _reverse_bits
    convert.l2b = _reverse_bits
    convert.state2be_index = _state2be_index
    convert.state2le_index = _state2le_index
    convert.s2b = _state2be_index
    convert.s2l = _state2le_index
    convert.be2le_state_by_state = _be2le_state_by_state
    convert.le2be_state_by_state = _be2le_state_by_state
    convert.b2l_sbs = _be2le_state_by_state
    convert.l2b_sbs = _be2le_state_by_state
    convert.to_multidimensional = _to_multidimensional
    convert.to_md = _to_multidimensional
    convert.state_by_state2state_by_node = _state_by_state2state_by_node
    convert.sbs2sbn = _state_by_state2state_by_node
    try:
        yield
    finally:
        convert.reverse_bits = orig_reverse_bits
        convert.be2le = orig_be2le
        convert.le2be = orig_le2be
        convert.b2l = orig_b2l
        convert.l2b = orig_l2b
        convert.state2be_index = orig_s2be
        convert.state2le_index = orig_s2le
        convert.s2b = orig_s2b
        convert.s2l = orig_s2l
        convert.be2le_state_by_state = orig_be2le_sbs
        convert.le2be_state_by_state = orig_le2be_sbs
        convert.b2l_sbs = orig_b2l_sbs
        convert.l2b_sbs = orig_l2b_sbs
        convert.to_multidimensional = orig_to_md
        convert.to_md = orig_to_md_alias
        convert.state_by_state2state_by_node = orig_sbs2sbn
        convert.sbs2sbn = orig_sbs2sbn_alias


@contextlib.contextmanager
def patch_tpm():
    orig_val_prob = ExplicitTPM._validate_probabilities
    orig_val_shape = ExplicitTPM._validate_shape
    orig_is_sbs = ExplicitTPM.is_state_by_state
    orig_ci = ExplicitTPM.conditionally_independent
    orig_marg = ExplicitTPM.marginalize_out
    orig_cond = ExplicitTPM.condition_tpm
    orig_expand = ExplicitTPM.expand_tpm
    orig_infer_edge = ExplicitTPM.infer_edge
    orig_copy = ExplicitTPM.__dict__.get("__copy__")
    orig_deepcopy = ExplicitTPM.__dict__.get("__deepcopy__")
    orig_array = ArrayLike.__array__
    orig_tcf = ArrayLike._TYPE_CLOSED_FUNCTIONS

    def _is_pow2(k: int) -> bool:
        return k > 0 and (k & (k - 1)) == 0

    def _is_state_by_state(self):
        return (
            self.ndim == 2
            and self.shape[0] == self.shape[1]
            and _is_pow2(self.shape[0])
        )

    def _validate_probabilities(self):
        if (self._tpm < 0.0).any() or (self._tpm > 1.0).any():
            raise ValueError("Invalid TPM: probabilities must be in the interval [0, 1].")
        if self.is_state_by_state() and not np.all(
            np.isclose(np.sum(self._tpm, axis=1), 1.0, rtol=0.0, atol=1e-12)
        ):
            raise ValueError("Invalid TPM: probabilities must sum to 1.")
        return True

    def _validate_shape(self, check_independence=True):
        tpm = self._tpm
        N = tpm.shape[-1]
        if tpm.ndim == 2:
            is_valid_sbn = tpm.shape[0] == 2**N and tpm.shape[1] == N
            is_valid_sbs = tpm.shape[0] == tpm.shape[1] and _is_pow2(tpm.shape[0])
            if not (is_valid_sbn or is_valid_sbs):
                raise ValueError(
                    f"Invalid shape for 2-D TPM: {tpm.shape} (must be (2^N, N) SBN or (2^N, 2^N) SBS)."
                )
            if is_valid_sbs and check_independence:
                self.conditionally_independent()
        elif tpm.ndim == (N + 1):
            if tpm.shape != tuple([2] * N + [N]):
                raise ValueError(
                    f"Invalid shape for multidimensional state-by-node TPM: {tpm.shape}"
                )
        else:
            raise ValueError("Invalid TPM: Must be either 2-dimensional or multidimensional.")
        return True

    def _conditionally_independent(self):
        arr = np.array(self._tpm, dtype=float)
        atol = 10.0 ** (-config.PRECISION)
        if self.is_state_by_state():
            there_and_back_again = convert.state_by_node2state_by_state(
                convert.state_by_state2state_by_node(arr)
            )
        else:
            # Handle singleton axes cleanly by squeezing before SBN->SBS->SBN round-trip
            if arr.ndim > 2:
                squeeze_axes = tuple(i for i in range(arr.ndim - 1) if arr.shape[i] == 1)
                squeezed = arr.squeeze(axis=squeeze_axes) if squeeze_axes else arr
            else:
                squeezed = convert.to_multidimensional(arr)
            sbs = convert.state_by_node2state_by_state(squeezed)
            there_and_back_again = convert.state_by_state2state_by_node(sbs)
            arr = squeezed
        if not np.allclose(arr, there_and_back_again, rtol=0.0, atol=atol):
            raise exceptions.ConditionallyDependentError(
                "TPM is not conditionally independent."
            )
        return True

    def _marginalize_out(self, node_indices):
        node_indices = tuple(node_indices)
        if not node_indices:
            return type(self)(self._tpm.copy())
        denom = int(np.prod([self.shape[i] for i in node_indices]))
        tpm = self._tpm.sum(node_indices, keepdims=True) / denom
        return type(self)(tpm)

    def _condition_tpm(self, condition: Mapping[int, int]):
        arr = self._tpm
        if arr.ndim == 2 and not self.is_state_by_state():
            arr = convert.to_multidimensional(arr)
        conditioning_indices = [[slice(None)]] * (arr.ndim - 1)
        for i, state_i in condition.items():
            if state_i not in (0, 1):
                raise ValueError(f"Condition state for node {i} must be 0 or 1, got {state_i}")
            if arr.shape[i] != 1:
                conditioning_indices[i] = [int(state_i), np.newaxis]
        idx = tuple(chain.from_iterable(conditioning_indices))
        return type(self)(arr[idx])

    def _expand_tpm(self):
        arr = self._tpm
        if arr.ndim == 2 and not self.is_state_by_state():
            arr = convert.to_multidimensional(arr)
        unconstrained = np.ones([2] * (arr.ndim - 1) + [arr.shape[-1]])
        return type(self)(arr * unconstrained)

    def _infer_edge(self, a, b, contexts):
        atol = 10.0 ** (-config.PRECISION)

        def a_in_context(context):
            return (context[:a] + (0,) + context[a:], context[:a] + (1,) + context[a:])

        def a_affects_b(tpm, context):
            a_off, a_on = a_in_context(context)
            return not math.isclose(float(tpm[a_off][b]), float(tpm[a_on][b]), rel_tol=0.0, abs_tol=atol)

        tpm = self.to_multidimensional_state_by_node()
        return any(a_affects_b(tpm, context) for context in contexts)

    def _tpm_copy(self):
        return type(self)(self._tpm.copy())

    def _tpm_deepcopy(self, memo):
        res = type(self)(copy.deepcopy(self._tpm, memo))
        memo[id(self)] = res
        return res

    def _array_dunder(self, dtype=None, copy=None):
        arr = self.__getattribute__(self._VALUE_ATTR)
        if copy is True:
            return np.array(arr, dtype=dtype, copy=True)
        return np.asarray(arr, dtype=dtype)

    ExplicitTPM._validate_probabilities = _validate_probabilities
    ExplicitTPM._validate_shape = _validate_shape
    ExplicitTPM.is_state_by_state = _is_state_by_state
    ExplicitTPM.conditionally_independent = _conditionally_independent
    ExplicitTPM.marginalize_out = _marginalize_out
    ExplicitTPM.condition_tpm = _condition_tpm
    ExplicitTPM.expand_tpm = _expand_tpm
    ExplicitTPM.infer_edge = _infer_edge
    ExplicitTPM.__copy__ = _tpm_copy
    ExplicitTPM.__deepcopy__ = _tpm_deepcopy
    ArrayLike.__array__ = _array_dunder
    ArrayLike._TYPE_CLOSED_FUNCTIONS = orig_tcf + (np.copy,)
    try:
        yield
    finally:
        ExplicitTPM._validate_probabilities = orig_val_prob
        ExplicitTPM._validate_shape = orig_val_shape
        ExplicitTPM.is_state_by_state = orig_is_sbs
        ExplicitTPM.conditionally_independent = orig_ci
        ExplicitTPM.marginalize_out = orig_marg
        ExplicitTPM.condition_tpm = orig_cond
        ExplicitTPM.expand_tpm = orig_expand
        ExplicitTPM.infer_edge = orig_infer_edge
        if orig_copy is None:
            delattr(ExplicitTPM, "__copy__")
        else:
            ExplicitTPM.__copy__ = orig_copy
        if orig_deepcopy is None:
            delattr(ExplicitTPM, "__deepcopy__")
        else:
            ExplicitTPM.__deepcopy__ = orig_deepcopy
        ArrayLike.__array__ = orig_array
        ArrayLike._TYPE_CLOSED_FUNCTIONS = orig_tcf


@contextlib.contextmanager
def patch_direction():
    orig_flip = Direction.flip
    orig_format = Direction.__format__

    def _flip(self):
        if self is Direction.CAUSE:
            return Direction.EFFECT
        if self is Direction.EFFECT:
            return Direction.CAUSE
        raise ValueError(f"Cannot flip direction {self!r}; expected CAUSE or EFFECT.")

    def _format(self, spec):
        if spec and spec[-1] in ("b", "c", "d", "o", "x", "X", "n"):
            return int.__format__(self, spec)
        return format(self.name, spec)

    Direction.flip = _flip
    Direction.__format__ = _format
    try:
        yield
    finally:
        Direction.flip = orig_flip
        Direction.__format__ = orig_format


@contextlib.contextmanager
def patch_connectivity():
    orig_subadj = connectivity.subadjacency
    orig_bc = connectivity.apply_boundary_conditions_to_cm
    orig_in = connectivity.get_inputs_from_cm
    orig_out = connectivity.get_outputs_from_cm
    orig_csn = connectivity.causally_significant_nodes
    orig_block_cm = connectivity.block_cm
    orig_block_red = connectivity.block_reducible
    orig_conn = connectivity._connected
    orig_full = connectivity.is_full

    def _subadjacency(cm, source, target=None):
        cm = np.asarray(cm)
        if target is None:
            target = source
        return cm[np.ix_(source, target)]

    def _apply_bc(external_indices, cm):
        cm = np.array(cm, copy=True)
        idx = list(external_indices)
        if idx:
            cm[idx, :] = 0
            cm[:, idx] = 0
        return cm

    def _get_inputs(index, cm):
        cm = np.asarray(cm)
        return tuple(i for i in range(cm.shape[0]) if cm[i, index])

    def _get_outputs(index, cm):
        cm = np.asarray(cm)
        return tuple(i for i in range(cm.shape[1]) if cm[index, i])

    def _causally_sig(cm):
        cm = np.asarray(cm)
        if cm.size == 0:
            return ()
        has_in = np.any(cm != 0, axis=0)
        has_out = np.any(cm != 0, axis=1)
        return tuple(int(i) for i in np.where(np.logical_and(has_in, has_out))[0])

    def _block_cm(cm):
        b = (np.asarray(cm) != 0).astype(int)
        if b.size == 0:
            return True
        if np.any(b.sum(1) == 0) or np.any(b.sum(0) == 0):
            return True
        if b.shape[0] <= 1 or b.shape[1] <= 1:
            return False
        if np.all(b.sum(1) == 1) and b.shape[1] > 1:
            # Only block-reducible if there is >1 connected component in bipartite graph
            # (e.g., [[1,0],[1,0]] already caught by b.sum(0)==0; [[1,0],[0,1]] has 2 components)
            pass
        # Bipartite connected components via BFS on rows/cols
        visited_r = {0}
        visited_c = set()
        frontier_r = [0]
        while frontier_r:
            r = frontier_r.pop()
            for c in np.where(b[r] != 0)[0]:
                c = int(c)
                if c not in visited_c:
                    visited_c.add(c)
                    for r2 in np.where(b[:, c] != 0)[0]:
                        r2 = int(r2)
                        if r2 not in visited_r:
                            visited_r.add(r2)
                            frontier_r.append(r2)
        return len(visited_r) < b.shape[0] or len(visited_c) < b.shape[1]

    def _block_reducible(cm, nodes1, nodes2):
        cm = np.asarray(cm)
        if not nodes1 or not nodes2:
            return True
        sub = cm[np.ix_(nodes1, nodes2)]
        b = sub != 0
        if not b.any(axis=0).all() or not b.any(axis=1).all():
            return True
        if len(nodes1) > 1 and len(nodes2) > 1:
            return _block_cm(sub)
        return False

    def _connected(cm, nodes, connection):
        cm = np.asarray(cm)
        if nodes is not None:
            cm = _subadjacency(cm, nodes)
        if cm.shape[0] == 0:
            return False
        num_components, _ = connectivity.connected_components(cm != 0, connection=connection)
        return num_components < 2

    def _is_full(cm, nodes1, nodes2):
        cm = np.asarray(cm)
        if not nodes1 or not nodes2:
            return True
        sub = _subadjacency(cm, nodes1, nodes2)
        b = sub != 0
        return bool(b.any(axis=0).all() and b.any(axis=1).all())

    connectivity.subadjacency = _subadjacency
    connectivity.apply_boundary_conditions_to_cm = _apply_bc
    connectivity.get_inputs_from_cm = _get_inputs
    connectivity.get_outputs_from_cm = _get_outputs
    connectivity.causally_significant_nodes = _causally_sig
    connectivity.block_cm = _block_cm
    connectivity.block_reducible = _block_reducible
    connectivity._connected = _connected
    connectivity.is_full = _is_full
    try:
        yield
    finally:
        connectivity.subadjacency = orig_subadj
        connectivity.apply_boundary_conditions_to_cm = orig_bc
        connectivity.get_inputs_from_cm = orig_in
        connectivity.get_outputs_from_cm = orig_out
        connectivity.causally_significant_nodes = orig_csn
        connectivity.block_cm = orig_block_cm
        connectivity.block_reducible = orig_block_red
        connectivity._connected = orig_conn
        connectivity.is_full = orig_full


@contextlib.contextmanager
def patch_utils():
    orig_np_hash = utils.np_hash
    orig_is_nonpos = utils.is_nonpositive
    orig_combs = utils.combs
    orig_comb_idx = utils.comb_indices
    orig_powerset = utils.powerset
    orig_all_same = utils.all_same
    orig_all_extrema = utils.all_extrema
    orig_all_min = utils.all_minima
    orig_all_max = utils.all_maxima
    orig_all_eq = utils.all_are_equal
    orig_all_id = utils.all_are_identical

    def _np_hash(a):
        if a is None:
            return hash(None)
        arr = np.ascontiguousarray(a)
        if np.issubdtype(arr.dtype, np.floating):
            arr = arr + 0.0  # canonicalize -0.0 -> +0.0
        h = hashlib.sha1()
        h.update(str(arr.shape).encode("ascii"))
        h.update(b"|")
        h.update(arr.dtype.str.encode("ascii"))
        h.update(b"|")
        h.update(arr.tobytes())
        return int(h.hexdigest(), 16)

    def _is_nonpositive(x):
        return not utils.is_positive(x)

    def _combs(a, r):
        a = np.asarray(a)
        if r < 0:
            raise ValueError(f"r must be non-negative, got {r}")
        if r == 0:
            return np.empty((1, 0), dtype=a.dtype)
        data_type = np.dtype([("", a.dtype)] * r)
        b = np.fromiter(combinations(a, r), data_type)
        return b.view(a.dtype).reshape(-1, r)

    def _comb_indices(n, k):
        if k < 0:
            raise ValueError(f"k must be non-negative, got {k}")
        if k == 0:
            return np.empty((1, 0), dtype=int)
        count = utils.comb(n, k, exact=True)
        indices = np.fromiter(
            chain.from_iterable(combinations(range(n), k)), int, count=(count * k)
        )
        return indices.reshape(-1, k)

    def _powerset(iterable, nonempty=False, reverse=False, min_size=0, max_size=None):
        iterable = list(iterable)
        if min_size < 0:
            raise ValueError(f"min_size must be non-negative, got {min_size}")
        if nonempty and min_size <= 0:
            min_size = 1
        if max_size is None:
            max_size = len(iterable)
        seq_sizes = list(range(min_size, max_size + 1))
        if reverse:
            seq_sizes = list(reversed(seq_sizes))
            return chain.from_iterable(
                reversed(list(combinations(iterable, r))) for r in seq_sizes
            )
        return chain.from_iterable(combinations(iterable, r) for r in seq_sizes)

    from toolz import curry
    import operator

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

    utils.np_hash = _np_hash
    utils.is_nonpositive = _is_nonpositive
    utils.combs = _combs
    utils.comb_indices = _comb_indices
    utils.powerset = _powerset
    utils.all_same = _all_same
    utils.all_extrema = _all_extrema
    utils.all_minima = _all_extrema(operator.lt)
    utils.all_maxima = _all_extrema(operator.gt)
    utils.all_are_equal = _all_same(utils.eq)
    utils.all_are_identical = _all_same(operator.is_)
    try:
        yield
    finally:
        utils.np_hash = orig_np_hash
        utils.is_nonpositive = orig_is_nonpos
        utils.combs = orig_combs
        utils.comb_indices = orig_comb_idx
        utils.powerset = orig_powerset
        utils.all_same = orig_all_same
        utils.all_extrema = orig_all_extrema
        utils.all_minima = orig_all_min
        utils.all_maxima = orig_all_max
        utils.all_are_equal = orig_all_eq
        utils.all_are_identical = orig_all_id


@contextlib.contextmanager
def all_patches():
    with patch_convert(), patch_tpm(), patch_direction(), patch_connectivity(), patch_utils():
        yield


# ---------------------------------------------------------------------------
# Defect probes D1-D11
# ---------------------------------------------------------------------------
def run_probes() -> Dict[str, Dict[str, Any]]:
    res: Dict[str, Dict[str, Any]] = {}

    # D1: convert.py rectangular/non-pow2 SBS, reverse_bits, empty state
    d1: Dict[str, Any] = {}
    rect_lt = np.array([[0.25, 0.25, 0.25, 0.25], [0.5, 0.5, 0.0, 0.0]])  # (2, 4): 1 prev -> 2 next
    try:
        out = convert.state_by_state2state_by_node(rect_lt)
        d1["rect_nprev_lt_nnext"] = {"status": "ok", "shape": list(out.shape)}
    except Exception as e:
        d1["rect_nprev_lt_nnext"] = {"status": "error", "exc": f"{type(e).__name__}: {e}"}

    rect_gt = np.array([[0.2, 0.8], [0.3, 0.7], [0.4, 0.6], [0.9, 0.1]])  # (4, 2): 2 prev -> 1 next
    try:
        out = convert.state_by_state2state_by_node(rect_gt)
        d1["rect_nprev_gt_nnext"] = {
            "status": "ok" if out.shape == (2, 2, 1) else "truncated",
            "shape": list(out.shape),
        }
    except Exception as e:
        d1["rect_nprev_gt_nnext"] = {"status": "error", "exc": f"{type(e).__name__}: {e}"}

    try:
        out = convert.be2le_state_by_state(rect_gt)
        d1["be2le_rect_4x2"] = {"status": "ok", "shape": list(out.shape)}
    except Exception as e:
        d1["be2le_rect_4x2"] = {"status": "error", "exc": f"{type(e).__name__}: {e}"}

    try:
        val = convert.reverse_bits(4, 2)  # 4 >= 2^2
        d1["reverse_bits_overflow"] = {"status": "silent_overflow", "returned": int(val)}
    except ValueError as e:
        d1["reverse_bits_overflow"] = {"status": "raised_ValueError", "exc": str(e)}

    try:
        val = convert.reverse_bits(-1, 2)
        d1["reverse_bits_negative"] = {"status": "returned", "returned": int(val)}
    except ValueError as e:
        d1["reverse_bits_negative"] = {"status": "raised_ValueError", "exc": str(e)}

    try:
        v_le = convert.state2le_index(())
        v_be = convert.state2be_index(())
        d1["empty_state_index"] = {"status": "ok", "le": v_le, "be": v_be}
    except Exception as e:
        d1["empty_state_index"] = {"status": "error", "exc": f"{type(e).__name__}: {e}"}

    d1_defects = sum([
        d1["rect_nprev_lt_nnext"]["status"] != "ok",
        d1["rect_nprev_gt_nnext"]["status"] != "ok",
        d1["be2le_rect_4x2"]["status"] != "ok",
        d1["reverse_bits_overflow"]["status"] == "silent_overflow",
        d1["empty_state_index"]["status"] != "ok",
    ])
    d1["reproduced"] = d1_defects > 0
    d1["defect_count"] = d1_defects
    res["D1"] = d1

    # D2: to_multidimensional singleton-axis collapse + SBN<->SBS round-trip precision
    d2: Dict[str, Any] = {}
    rng = np.random.default_rng(42)
    cond_sbn = rng.uniform(0.05, 0.95, size=(2, 1, 2, 3))
    md_out = convert.to_multidimensional(cond_sbn)
    d2["singleton_preserved"] = list(md_out.shape) == [2, 1, 2, 3]
    d2["input_shape"] = list(cond_sbn.shape)
    d2["output_shape"] = list(md_out.shape)

    # Round-trip float64 precision on near-boundary stochastic SBN
    near_sbn = np.array([
        [1e-12, 1.0 - 1e-12, 0.5],
        [0.0, 1.0, 1e-15],
        [0.3333333333333333, 0.6666666666666666, 0.1],
        [1.0, 0.0, 0.0],
        [0.5, 0.5, 0.5],
        [1e-9, 1e-9, 1.0 - 1e-9],
        [0.0, 0.0, 0.0],
        [1.0, 1.0, 1.0],
    ], dtype=float)
    rt_sbn = convert.state_by_state2state_by_node(convert.state_by_node2state_by_state(near_sbn))
    max_sbn_rt_err = float(np.max(np.abs(convert.to_multidimensional(near_sbn) - rt_sbn)))
    d2["sbn_roundtrip_max_err"] = max_sbn_rt_err

    # Conditionally dependent SBS round-trip loss (XOR-correlated next state)
    dep_sbs = np.array([
        [0.5, 0.0, 0.0, 0.5],
        [0.5, 0.0, 0.0, 0.5],
        [0.0, 0.5, 0.5, 0.0],
        [0.0, 0.5, 0.5, 0.0],
    ], dtype=float)
    rt_dep = convert.state_by_node2state_by_state(convert.state_by_state2state_by_node(dep_sbs))
    d2["cond_dep_roundtrip_max_err"] = float(np.max(np.abs(dep_sbs - rt_dep)))
    d2["reproduced"] = not d2["singleton_preserved"]
    res["D2"] = d2

    # D3: ExplicitTPM._validate_probabilities rtol loophole & non-pow2 square shape
    d3: Dict[str, Any] = {}
    bad_sum_sbs = np.array([
        [0.5, 0.500009],
        [0.5, 0.499991],
    ], dtype=float)
    try:
        ExplicitTPM(bad_sum_sbs, validate=False)._validate_probabilities()
        d3["validate_prob_1_plus_9e_6"] = "silently_accepted"
    except ValueError as e:
        d3["validate_prob_1_plus_9e_6"] = f"rejected: {e}"

    non_pow2_3x3 = np.array([
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        [0.0, 0.0, 1.0],
    ], dtype=float)
    t3 = ExplicitTPM(non_pow2_3x3, validate=False)
    d3["is_sbs_on_3x3"] = bool(t3.is_state_by_state())
    d3["num_units_on_3x3"] = int(t3.number_of_units)
    try:
        ExplicitTPM(non_pow2_3x3, validate=True)
        d3["validate_3x3"] = "silently_accepted"
    except Exception as e:
        d3["validate_3x3"] = f"{type(e).__name__}: {e}"

    d3["reproduced"] = (
        d3["validate_prob_1_plus_9e_6"] == "silently_accepted"
        or d3["is_sbs_on_3x3"]
    )
    res["D3"] = d3

    # D4: ExplicitTPM.conditionally_independent tolerance vs config.PRECISION & singleton crash
    d4: Dict[str, Any] = {}
    # Construct a 4x4 SBS with tiny 5e-8 drift from exact product (within PRECISION=6 -> 1e-6, outside 1e-8)
    base_sbn = np.array([[0.5, 0.5], [0.5, 0.5], [0.5, 0.5], [0.5, 0.5]])
    sbs_drift = convert.state_by_node2state_by_state(base_sbn)
    sbs_drift[0, 0] += 5e-8
    sbs_drift[0, 3] += 5e-8
    sbs_drift[0, 1] -= 5e-8
    sbs_drift[0, 2] -= 5e-8
    sbs_drift_5e9 = convert.state_by_node2state_by_state(base_sbn)
    sbs_drift_5e9[0, 0] += 5e-9
    sbs_drift_5e9[0, 3] += 5e-9
    sbs_drift_5e9[0, 1] -= 5e-9
    sbs_drift_5e9[0, 2] -= 5e-9
    d4["default_precision"] = int(config.PRECISION)
    try:
        ExplicitTPM(sbs_drift_5e9).conditionally_independent()
        d4["drift_5e_9_at_prec12"] = "false_positive_accepted"
    except exceptions.ConditionallyDependentError:
        d4["drift_5e_9_at_prec12"] = "rejected"
    old_prec = config.PRECISION
    try:
        config.PRECISION = 6
        try:
            ExplicitTPM(sbs_drift).conditionally_independent()
            d4["drift_5e_8_at_prec6"] = "accepted"
        except exceptions.ConditionallyDependentError:
            d4["drift_5e_8_at_prec6"] = "false_negative_rejected"
    finally:
        config.PRECISION = old_prec

    # Singleton-axis multidimensional SBN
    t_full = ExplicitTPM(np.full((2, 2, 2, 3), 0.5))
    t_cond = t_full.condition_tpm({0: 1})
    try:
        t_cond.conditionally_independent()
        d4["singleton_ci"] = "ok"
    except Exception as e:
        d4["singleton_ci"] = f"{type(e).__name__}: {e}"

    d4["reproduced"] = (
        d4["drift_5e_9_at_prec12"] == "false_positive_accepted"
        or d4["drift_5e_8_at_prec6"] == "false_negative_rejected"
        or d4["singleton_ci"] != "ok"
    )
    res["D4"] = d4

    # D5: marginalize_out(()), condition_tpm on 2D SBN & negative state, expand_tpm on 2D SBN
    d5: Dict[str, Any] = {}
    t_md = ExplicitTPM(np.full((2, 2, 2), 0.5))
    try:
        m0 = t_md.marginalize_out(())
        d5["marginalize_empty"] = {"status": "ok", "shape": list(m0.shape)}
    except Exception as e:
        d5["marginalize_empty"] = {"status": "error", "exc": f"{type(e).__name__}: {e}"}

    t_2d = ExplicitTPM(np.array([[0.1, 0.2], [0.3, 0.4], [0.5, 0.6], [0.7, 0.8]]))
    try:
        c2d = t_2d.condition_tpm({1: 0})
        d5["condition_2d_sbn"] = {"status": "ok", "shape": list(c2d.shape)}
    except Exception as e:
        d5["condition_2d_sbn"] = {"status": "error", "exc": f"{type(e).__name__}: {e}"}

    try:
        c_neg = t_md.condition_tpm({0: -1})
        d5["condition_negative_state"] = {"status": "silently_accepted", "shape": list(c_neg.shape)}
    except ValueError as e:
        d5["condition_negative_state"] = {"status": "rejected", "exc": str(e)}

    try:
        e2d = t_2d.expand_tpm()
        d5["expand_2d_sbn"] = {"status": "ok", "shape": list(e2d.shape)}
    except Exception as e:
        d5["expand_2d_sbn"] = {"status": "error", "exc": f"{type(e).__name__}: {e}"}

    d5["reproduced"] = any([
        d5["marginalize_empty"]["status"] != "ok",
        d5["condition_2d_sbn"]["status"] != "ok",
        d5["condition_negative_state"]["status"] == "silently_accepted",
        d5["expand_2d_sbn"]["status"] != "ok",
    ])
    res["D5"] = d5

    # D6: ExplicitTPM subclass stripping under copy/deepcopy/np.copy, NumPy 2.x __array__, infer_edge
    d6: Dict[str, Any] = {}
    t_ex = ExplicitTPM(np.full((2, 2, 2), 0.5))
    c1 = copy.copy(t_ex)
    c2 = copy.deepcopy(t_ex)
    try:
        c3 = np.copy(t_ex)
        d6["np_copy"] = {"status": "ok", "type": type(c3).__name__, "preserves_type": isinstance(c3, ExplicitTPM)}
    except Exception as e:
        d6["np_copy"] = {"status": "error", "exc": f"{type(e).__name__}: {e}", "preserves_type": False}
    u1 = t_ex + 0.0
    d6["copy_preserves_type"] = isinstance(c1, ExplicitTPM)
    d6["deepcopy_preserves_type"] = isinstance(c2, ExplicitTPM)
    d6["np_copy_preserves_type"] = d6["np_copy"]["preserves_type"]
    d6["ufunc_preserves_type"] = isinstance(u1, ExplicitTPM)
    d6["copy_type"] = type(c1).__name__
    d6["deepcopy_type"] = type(c2).__name__

    try:
        arr_cp = np.array(t_ex, copy=True)
        d6["np_array_copy_kwarg"] = {"status": "ok", "shape": list(arr_cp.shape)}
    except Exception as e:
        d6["np_array_copy_kwarg"] = {"status": "error", "exc": f"{type(e).__name__}: {e}"}

    # Phantom edge from 1e-16 float noise in infer_cm
    const_sbn = np.full((2, 2, 2), 0.5)
    const_sbn[1, 0, 1] += 1e-16
    cm_inferred = ExplicitTPM(const_sbn).infer_cm()
    d6["phantom_edges_1e_16"] = int(cm_inferred.sum())

    d6["reproduced"] = (
        not d6["copy_preserves_type"]
        or not d6["deepcopy_preserves_type"]
        or not d6["np_copy_preserves_type"]
        or d6["np_array_copy_kwarg"]["status"] != "ok"
        or d6["phantom_edges_1e_16"] > 0
    )
    res["D6"] = d6

    # D7: Direction enum flip, __format__, order, jsonify round-trip, int collision
    d7: Dict[str, Any] = {}
    try:
        flipped = Direction.BIDIRECTIONAL.flip()
        d7["bidirectional_flip"] = {"status": "silent_return", "returned": repr(flipped)}
    except ValueError as e:
        d7["bidirectional_flip"] = {"status": "raised_ValueError", "exc": str(e)}

    try:
        fmt_d = f"{Direction.CAUSE:d}"
        fmt_s = f"{Direction.CAUSE:>8}"
        d7["format_specs"] = {"status": "ok", "d": fmt_d, "s": fmt_s}
    except Exception as e:
        d7["format_specs"] = {"status": "error", "exc": f"{type(e).__name__}: {e}"}

    try:
        Direction.BIDIRECTIONAL.order((0,), (1,))
        d7["bidirectional_order"] = "returned"
    except ValueError as e:
        d7["bidirectional_order"] = f"raised_ValueError: {e}"

    j_str = jsonify.dumps(Direction.CAUSE)
    j_back = jsonify.loads(j_str)
    d7["jsonify_roundtrip_ok"] = (j_back is Direction.CAUSE)
    d7["jsonify_payload"] = j_str
    d7["int_hash_collision"] = (hash(Direction.CAUSE) == hash(0) and Direction.CAUSE == 0)

    d7["reproduced"] = (
        d7["bidirectional_flip"]["status"] == "silent_return"
        or d7["format_specs"]["status"] != "ok"
    )
    res["D7"] = d7

    # D8: connectivity.py ArrayLike list inputs & rectangular get_outputs_from_cm
    d8: Dict[str, Any] = {}
    cm_list = [[0, 1], [1, 0]]
    list_errors: Dict[str, str] = {}
    for fname, fn in [
        ("subadjacency", lambda: connectivity.subadjacency(cm_list, (0, 1))),
        ("apply_boundary_conditions_to_cm", lambda: connectivity.apply_boundary_conditions_to_cm((0,), cm_list)),
        ("get_inputs_from_cm", lambda: connectivity.get_inputs_from_cm(0, cm_list)),
        ("get_outputs_from_cm", lambda: connectivity.get_outputs_from_cm(0, cm_list)),
        ("causally_significant_nodes", lambda: connectivity.causally_significant_nodes(cm_list)),
    ]:
        try:
            fn()
            list_errors[fname] = "ok"
        except Exception as e:
            list_errors[fname] = f"{type(e).__name__}: {e}"
    d8["list_arraylike"] = list_errors

    rect_cm = np.array([[0, 1, 1], [1, 0, 1]])  # 2x3 rectangular
    try:
        outs = connectivity.get_outputs_from_cm(0, rect_cm)
        d8["rect_get_outputs"] = {"status": "ok" if outs == (1, 2) else "truncated", "returned": list(outs)}
    except Exception as e:
        d8["rect_get_outputs"] = {"status": "error", "exc": f"{type(e).__name__}: {e}"}

    d8["reproduced"] = (
        any(v != "ok" for v in list_errors.values())
        or d8["rect_get_outputs"]["status"] != "ok"
    )
    res["D8"] = d8

    # D9: block_cm false positives, empty is_strong/is_weak, signed CM cancellation
    d9: Dict[str, Any] = {}
    d9["block_cm_1x2_ones"] = bool(connectivity.block_cm(np.array([[1, 1]])))
    d9["block_cm_2x1_ones"] = bool(connectivity.block_cm(np.array([[1], [1]])))
    d9["block_cm_1x1_one"] = bool(connectivity.block_cm(np.array([[1]])))
    d9["block_cm_float_stochastic_2x2"] = bool(connectivity.block_cm(np.array([[0.5, 0.5], [0.5, 0.5]])))
    d9["is_strong_empty_0x0"] = bool(connectivity.is_strong(np.zeros((0, 0))))
    d9["is_weak_empty_0x0"] = bool(connectivity.is_weak(np.zeros((0, 0))))

    signed_cm = np.array([[1.0, -1.0], [-1.0, 1.0]])
    d9["causally_sig_signed"] = list(connectivity.causally_significant_nodes(signed_cm))
    d9["is_full_signed"] = bool(connectivity.is_full(signed_cm, (0, 1), (0, 1)))

    d9["reproduced"] = any([
        d9["block_cm_1x2_ones"],
        d9["block_cm_2x1_ones"],
        d9["block_cm_1x1_one"],
        d9["block_cm_float_stochastic_2x2"],
        d9["is_strong_empty_0x0"],
        d9["is_weak_empty_0x0"],
        len(d9["causally_sig_signed"]) != 2,
        not d9["is_full_signed"],
    ])
    res["D9"] = d9

    # D10: utils.py np_hash, is_positive/is_nonpositive, combs/comb_indices, all_states
    d10: Dict[str, Any] = {}
    h_neg0 = utils.np_hashable(np.array([-0.0]))
    h_pos0 = utils.np_hashable(np.array([0.0]))
    d10["neg0_eq_pos0"] = bool(h_neg0 == h_pos0)
    d10["neg0_hash_eq_pos0_hash"] = bool(hash(h_neg0) == hash(h_pos0))
    d10["shape_collision_2x2_vs_4"] = bool(
        utils.np_hash(np.zeros((2, 2), dtype=np.int32))
        == utils.np_hash(np.zeros((4,), dtype=np.int32))
    )
    d10["dtype_collision_f64_vs_i32"] = bool(
        utils.np_hash(np.zeros((1,), dtype=np.float64))
        == utils.np_hash(np.zeros((2,), dtype=np.int32))
    )

    x_tiny = 10.0 ** (-(config.PRECISION + 1))  # 1e-13 at default PRECISION=12
    d10["x_tiny"] = x_tiny
    d10["is_positive_xtiny"] = bool(utils.is_positive(x_tiny))
    d10["is_nonpositive_xtiny"] = bool(utils.is_nonpositive(x_tiny))
    d10["pos_nonpos_complementary"] = (d10["is_positive_xtiny"] != d10["is_nonpositive_xtiny"])

    c0 = utils.combs(np.array([1, 2, 3], dtype=int), 0)
    d10["combs_r0_shape"] = list(c0.shape)
    d10["combs_r0_dtype"] = str(c0.dtype)
    try:
        ci0 = utils.comb_indices(3, 0)
        d10["comb_indices_k0"] = {"status": "ok", "shape": list(ci0.shape)}
    except Exception as e:
        d10["comb_indices_k0"] = {"status": "error", "exc": f"{type(e).__name__}: {e}"}

    d10["all_states_0"] = list(utils.all_states(0))
    d10["reproduced"] = any([
        d10["neg0_eq_pos0"] and not d10["neg0_hash_eq_pos0_hash"],
        d10["shape_collision_2x2_vs_4"],
        d10["dtype_collision_f64_vs_i32"],
        not d10["pos_nonpos_complementary"],
        d10["combs_r0_shape"] != [1, 0],
        d10["comb_indices_k0"]["status"] != "ok",
    ])
    res["D10"] = d10

    # D11: utils.py powerset(reverse=True), min_size<0, all_same/all_extrema on list
    d11: Dict[str, Any] = {}
    ps_rev = list(utils.powerset([1, 2, 3], reverse=True))
    d11["powerset_reverse_first"] = list(ps_rev[0])
    d11["powerset_reverse_preserves_order"] = (ps_rev[0] == (1, 2, 3))

    try:
        list(utils.powerset([1, 2], min_size=-1))
        d11["powerset_neg_min_size"] = "accepted"
    except ValueError as e:
        d11["powerset_neg_min_size"] = f"raised_ValueError: {e}"

    try:
        v_same = utils.all_same(lambda a, b: a == b, [1, 1, 1])
        d11["all_same_list"] = {"status": "ok", "returned": bool(v_same)}
    except Exception as e:
        d11["all_same_list"] = {"status": "error", "exc": f"{type(e).__name__}: {e}"}

    try:
        v_max = utils.all_maxima([1, 3, 2, 3])
        d11["all_maxima_list"] = {"status": "ok", "returned": list(v_max)}
    except Exception as e:
        d11["all_maxima_list"] = {"status": "error", "exc": f"{type(e).__name__}: {e}"}

    d11["reproduced"] = any([
        not d11["powerset_reverse_preserves_order"],
        d11["all_same_list"]["status"] != "ok",
        d11["all_maxima_list"]["status"] != "ok",
    ])
    res["D11"] = d11

    return res


# ---------------------------------------------------------------------------
# Controls C1 & C2: Exact IIT 4.0 sia() parity unpatched vs all_patches()
# ---------------------------------------------------------------------------
def build_ring_sbn(n: int, rule: str, eps: float = 0.05) -> Tuple[np.ndarray, np.ndarray]:
    """Build n-node directed ring + self/neighbor coupling SBN TPM and CM."""
    cm = np.zeros((n, n), dtype=int)
    for i in range(n):
        cm[(i - 1) % n, i] = 1
        cm[(i + 1) % n, i] = 1
        if n >= 4:
            cm[i, i] = 1
    tpm = np.zeros((2**n, n), dtype=float)
    for idx, state in enumerate(utils.all_states(n)):
        for j in range(n):
            parents = [i for i in range(n) if cm[i, j]]
            vals = [state[i] for i in parents]
            if rule == "XOR":
                out = int(sum(vals) % 2)
            elif rule == "AND":
                out = int(all(v == 1 for v in vals))
            elif rule == "MAJ":
                out = int(sum(vals) >= (len(vals) / 2.0))
            else:
                raise ValueError(rule)
            tpm[idx, j] = (1.0 - eps) if out else eps
    return tpm, cm


def run_sia_parity(n: int, rules: Tuple[str, ...], eps: float = 0.05, quick: bool = False) -> Dict[str, Any]:
    states = list(utils.all_states(n))
    if quick and n == 4:
        states = states[:4]
    max_delta = 0.0
    cut_mismatches = 0
    total_evals = 0
    for rule in rules:
        tpm_arr, cm = build_ring_sbn(n, rule, eps=eps)
        net_u = pyphi.Network(tpm_arr, cm=cm)
        unpatched_vals = []
        for st in states:
            sub = pyphi.Subsystem(net_u, st)
            sia = pyphi.new_big_phi.sia(sub)
            unpatched_vals.append((float(sia.phi), repr(sia.partition)))

        with all_patches():
            net_p = pyphi.Network(tpm_arr, cm=cm)
            patched_vals = []
            for st in states:
                sub = pyphi.Subsystem(net_p, st)
                sia = pyphi.new_big_phi.sia(sub)
                patched_vals.append((float(sia.phi), repr(sia.partition)))

        for (pu, cu), (pp, cp) in zip(unpatched_vals, patched_vals):
            total_evals += 1
            diff = abs(pu - pp)
            if diff > max_delta:
                max_delta = diff
            if cu != cp:
                cut_mismatches += 1

    return {
        "n": n,
        "rules": list(rules),
        "states_per_rule": len(states),
        "total_evals": total_evals,
        "max_abs_delta_phi": max_delta,
        "cut_mismatches": cut_mismatches,
        "pass": (max_delta == 0.0 and cut_mismatches == 0),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="Fast CI verification (< 45s)")
    parser.add_argument("--write-results", action="store_true", help="Write JSON/CSV artifacts to results/")
    args = parser.parse_args()

    t0 = time.perf_counter()
    manifest_before = pyphi_sha256_manifest()

    unpatched = run_probes()
    with all_patches():
        patched = run_probes()
    post_restore = run_probes()

    reproduced_ids = [k for k, v in unpatched.items() if v["reproduced"]]
    fixed_ids = [k for k in reproduced_ids if not patched[k]["reproduced"]]
    restored_clean = all(
        unpatched[k]["reproduced"] == post_restore[k]["reproduced"] for k in unpatched
    )

    c1 = run_sia_parity(3, ("XOR", "AND", "MAJ"), eps=0.05, quick=args.quick)
    c2 = run_sia_parity(4, ("XOR", "AND", "MAJ"), eps=0.05, quick=args.quick)

    manifest_after = pyphi_sha256_manifest()
    changed_files = [
        k for k in manifest_before if manifest_before[k] != manifest_after.get(k)
    ]
    c3 = {
        "pyphi_py_files": len(manifest_before),
        "modified_files": len(changed_files),
        "changed_list": changed_files,
        "pass": len(changed_files) == 0 and len(manifest_before) == 77,
    }

    elapsed = round(time.perf_counter() - t0, 3)

    summary = {
        "study": "pyphi_tpm_conversion_direction_audit",
        "pyphi_version": pyphi.jsonify.PYPHI_VERSION,
        "numpy_version": np.__version__,
        "quick": args.quick,
        "elapsed_s": elapsed,
        "probes_total": len(unpatched),
        "probes_reproduced": len(reproduced_ids),
        "reproduced_ids": reproduced_ids,
        "probes_fixed_in_memory": len(fixed_ids),
        "fixed_ids": fixed_ids,
        "unpatch_restored_clean": restored_clean,
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "unpatched": unpatched,
        "patched": patched,
    }

    if args.write_results:
        out_dir = Path(__file__).resolve().parent / "results"
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "audit_results.json").write_text(json.dumps(summary, indent=2) + "\n")
        (out_dir / "pyphi_sha256_manifest.json").write_text(
            json.dumps(manifest_after, indent=2) + "\n"
        )
        with (out_dir / "defect_summary.csv").open("w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["defect_id", "module", "reproduced_unpatched", "fixed_in_memory", "restored_on_exit"])
            mod_map = {
                "D1": "pyphi/convert.py",
                "D2": "pyphi/convert.py",
                "D3": "pyphi/tpm.py",
                "D4": "pyphi/tpm.py",
                "D5": "pyphi/tpm.py",
                "D6": "pyphi/tpm.py + data_structures/array_like.py",
                "D7": "pyphi/direction.py",
                "D8": "pyphi/connectivity.py",
                "D9": "pyphi/connectivity.py",
                "D10": "pyphi/utils.py",
                "D11": "pyphi/utils.py",
            }
            for k in sorted(unpatched.keys(), key=lambda s: int(s[1:])):
                w.writerow([
                    k,
                    mod_map[k],
                    unpatched[k]["reproduced"],
                    (k in fixed_ids),
                    (unpatched[k]["reproduced"] == post_restore[k]["reproduced"]),
                ])

    print(f"PROBES REPRODUCED: {len(reproduced_ids)}/{len(unpatched)} ({', '.join(reproduced_ids)})")
    print(f"PROBES FIXED IN MEMORY: {len(fixed_ids)}/{len(reproduced_ids)} ({', '.join(fixed_ids)})")
    print(f"UNPATCH RESTORED CLEAN: {restored_clean}")
    print(
        f"C1 (n=3 sia parity): evals={c1['total_evals']} max_abs_delta_phi={c1['max_abs_delta_phi']:.1f} "
        f"cut_mismatches={c1['cut_mismatches']} PASS={c1['pass']}"
    )
    print(
        f"C2 (n=4 sia parity): evals={c2['total_evals']} max_abs_delta_phi={c2['max_abs_delta_phi']:.1f} "
        f"cut_mismatches={c2['cut_mismatches']} PASS={c2['pass']}"
    )
    print(
        f"C3 (disk integrity): modified={c3['modified_files']}/{c3['pyphi_py_files']} PASS={c3['pass']}"
    )
    print(f"ELAPSED: {elapsed:.2f}s")
    assert c1["pass"] and c2["pass"] and c3["pass"] and restored_clean, "Control failure!"


if __name__ == "__main__":
    main()
