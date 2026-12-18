"""Reversible in-memory context-manager patches for PYPHI-MDLT-01..11.

NEVER modifies site-packages/pyphi/ on disk. Every patch restores the exact
original attribute/descriptor on exit.
"""

from __future__ import annotations

import contextlib
import itertools
import math
from collections.abc import Iterable, Mapping, Sequence
from copy import deepcopy
from numbers import Real
from typing import Any

import numpy as np
import pandas as pd

import pyphi
from pyphi import (
    compositional_state as cs_mod,
    convert,
    dynamics as dyn_mod,
    examples as ex_mod,
    labels as labels_mod,
    macro as macro_mod,
    network_generator as ng_mod,
    resolve_ties as rt_mod,
    utils,
    validate,
)
from pyphi.conf import config
from pyphi.data_structures import (
    array_like as al_mod,
    deepchainmap as dcm_mod,
    hashable_ordered_set as hos_mod,
    pyphi_float as pf_mod,
)
from pyphi.direction import Direction
from pyphi.network import Network
from pyphi.network_generator import unit_functions as uf_mod, utils as ngu_mod
from pyphi.tpm import ExplicitTPM

_MISSING = object()


@contextlib.contextmanager
def _patch_attr(target: Any, name: str, value: Any):
    """Reversibly patch an attribute on a module or class (preserving descriptors)."""
    if isinstance(target, type):
        had_own = name in target.__dict__
        original = target.__dict__.get(name, _MISSING)
    else:
        had_own = hasattr(target, name)
        original = getattr(target, name, _MISSING)

    setattr(target, name, value)
    try:
        yield
    finally:
        if had_own:
            setattr(target, name, original)
        else:
            delattr(target, name)


# ---------------------------------------------------------------------------
# PYPHI-MDLT-01: pyphi/macro.py
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_mdlt_01():
    orig_node_labels = macro_mod.SystemAttrs.node_labels
    orig_run_tpm = macro_mod.run_tpm

    def fixed_node_labels(self):
        if not self.node_indices:
            return labels_mod.NodeLabels((), ())
        assert list(self.node_indices)[0] == 0
        labels = list("m{}".format(i) for i in self.node_indices)
        return labels_mod.NodeLabels(labels, self.node_indices)

    def fixed_partitions_list(N):
        if not isinstance(N, (int, np.integer)) or isinstance(N, bool) or N < 0:
            raise ValueError(f"N must be a non-negative integer, got {N!r}")
        if N < macro_mod._NUM_PRECOMPUTED_PARTITION_LISTS:
            return list(macro_mod._partition_lists[N])
        raise ValueError(
            "Partition lists not yet available for system with {} "
            "nodes or more".format(macro_mod._NUM_PRECOMPUTED_PARTITION_LISTS)
        )

    def fixed_run_tpm(system, direction, steps, blackbox):
        if not isinstance(steps, (int, np.integer)) or isinstance(steps, bool) or steps < 1:
            raise ValueError(f"steps must be a positive integer >= 1, got {steps!r}")
        return orig_run_tpm(system, direction, steps, blackbox)

    def fixed_all_macro_systems(
        network, state, do_blackbox=False, do_coarse_grain=False, time_scales=None
    ):
        if time_scales is None:
            time_scales = [1]

        def blackboxes(system):
            if not do_blackbox:
                return [None]
            return macro_mod.all_blackboxes(system)

        def coarse_grains(blackbox, system):
            if not do_coarse_grain:
                return [None]
            if blackbox is None:
                return macro_mod.all_coarse_grains(system)
            return macro_mod.all_coarse_grains_for_blackbox(blackbox)

        for system in utils.powerset(network.node_indices, nonempty=True):
            for time_scale in time_scales:
                for blackbox in blackboxes(system):
                    for coarse_grain in coarse_grains(blackbox, system):
                        if time_scale != 1 and blackbox is None:
                            continue
                        try:
                            yield macro_mod.MacroSubsystem(
                                network,
                                state,
                                system,
                                time_scale=time_scale,
                                blackbox=blackbox,
                                coarse_grain=coarse_grain,
                            )
                        except (
                            macro_mod.StateUnreachableError,
                            macro_mod.ConditionallyDependentError,
                        ):
                            continue

    with contextlib.ExitStack() as stack:
        stack.enter_context(_patch_attr(macro_mod.SystemAttrs, "node_labels", property(fixed_node_labels)))
        stack.enter_context(_patch_attr(macro_mod, "_partitions_list", fixed_partitions_list))
        stack.enter_context(_patch_attr(macro_mod, "run_tpm", fixed_run_tpm))
        stack.enter_context(_patch_attr(macro_mod, "all_macro_systems", fixed_all_macro_systems))
        yield


# ---------------------------------------------------------------------------
# PYPHI-MDLT-02: pyphi/dynamics.py
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_mdlt_02():
    def fixed_sim_pandas(rng, tpm, state):
        state_probabilities = tpm.loc[state]
        probs = np.asarray(state_probabilities.to_numpy(), dtype=float)
        total = probs.sum()
        if total <= 0:
            raise ValueError("State transition probabilities must sum to a positive value")
        probs = probs / total
        idx = int(rng.choice(len(probs), p=probs))
        return state_probabilities.index[idx]

    def fixed_simulate(
        tpm,
        initial_state=None,
        timesteps=100,
        clamp=None,
        rng=None,
    ):
        if isinstance(tpm, pd.DataFrame):
            N = len(tpm.index[0])
            simulate_one_timestep = dyn_mod.simulate_one_timestep_from_pandas_state_by_state
        else:
            tpm = ExplicitTPM(tpm)
            N = tpm.number_of_units
            simulate_one_timestep = dyn_mod.simulate_one_timestep_from_explicit_tpm_state_by_node

        if rng is None:
            rng = np.random.default_rng(seed=None)

        if clamp is None:
            clamp = dict()

        if initial_state is None:
            initial_state = tuple(int(x) for x in rng.integers(low=0, high=2, size=N))
        elif len(initial_state) != N:
            raise ValueError("initial_state must have length equal to the number of units")

        if isinstance(clamp, Mapping):
            if timesteps is None or timesteps < 0:
                raise ValueError("timesteps must be a non-negative integer")
            clamps = [clamp] * timesteps
        else:
            clamps = list(clamp)

        if not clamps:
            return []

        states = [dyn_mod.apply_clamp(clamps[0], initial_state)]
        for current_clamp in clamps[1:]:
            current_state = states[-1]
            next_state = simulate_one_timestep(rng, tpm, current_state)
            next_state = dyn_mod.apply_clamp(current_clamp, next_state)
            states.append(next_state)
        return states

    with contextlib.ExitStack() as stack:
        stack.enter_context(
            _patch_attr(
                dyn_mod,
                "simulate_one_timestep_from_pandas_state_by_state",
                fixed_sim_pandas,
            )
        )
        stack.enter_context(_patch_attr(dyn_mod, "simulate", fixed_simulate))
        yield


# ---------------------------------------------------------------------------
# PYPHI-MDLT-03: pyphi/compositional_state.py
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_mdlt_03():
    CS = cs_mod.CompositionalState

    def fixed_init(self, distinctions=None):
        self.data = dict()
        self.node_labels = None
        if distinctions is not None:
            self.node_labels = distinctions.subsystem.node_labels
            self.update(distinctions)

    def fixed_mechanisms(self):
        mechs = set()
        for both_directions in self.values():
            for mechanisms in both_directions.values():
                mechs.update(mechanisms)
        return mechs

    def fixed_mechanism_has_conflicts(self, mechanism):
        mechanism = self._to_indices(mechanism)
        for purview in self.conflicted_purviews():
            for mechanisms in self[purview].values():
                if len(mechanisms) > 1 and mechanism in mechanisms:
                    return True
        return False

    def fixed_resolve_conflicts(self, func=None):
        resolved = deepcopy(self)
        conflicted_mechanisms = resolved.conflicted_mechanisms()
        while conflicted_mechanisms:
            conflicted_mechanisms = sorted(
                conflicted_mechanisms,
                key=resolved.number_of_conflicts,
                reverse=True,
            )
            most_conflicted = conflicted_mechanisms[0]
            removed = False
            if func is not None:
                for mechanism in conflicted_mechanisms:
                    if func(mechanism):
                        resolved.remove(mechanism)
                        removed = True
                        break
            if not removed:
                resolved.remove(most_conflicted)
            conflicted_mechanisms = resolved.conflicted_mechanisms()
        return resolved

    def fixed_conflicts_with(self, mechanism, cause_purview, effect_purview):
        mechanism = self._to_indices(mechanism)
        purview = {
            Direction.CAUSE: self._to_indices(cause_purview),
            Direction.EFFECT: self._to_indices(effect_purview),
        }
        result = any(
            (
                purview[direction] in self
                and direction in self[purview[direction]]
                and mechanism not in self[purview[direction]][direction]
            )
            for direction in cs_mod.DIRECTIONS
        )
        if not result:
            if self.has_conflicts():
                raise ValueError(
                    "Cannot check conflict with a CompositionalState that already has conflicts!"
                )
        return result

    @classmethod
    def fixed_nonconflicting_consistent_ces_set(cls, distinction_set, reference=None):
        distinction_set = list(distinction_set)
        if not all(
            isinstance(distinctions, cs_mod.CauseEffectStructure)
            and not isinstance(distinctions, cs_mod.FlatCauseEffectStructure)
            for distinctions in distinction_set
        ):
            raise ValueError(
                "The given CESs must contain only CauseEffectStructures (not Flat)"
            )
        if not distinction_set:
            return []
        if reference is None:
            reference = cls(distinction_set[0]).resolve_conflicts()
        return [
            cls(distinctions)
            .resolve_conflicts_consistently(reference)
            .filter(distinctions)
            for distinctions in distinction_set
        ]

    with contextlib.ExitStack() as stack:
        stack.enter_context(_patch_attr(CS, "__init__", fixed_init))
        stack.enter_context(_patch_attr(CS, "mechanisms", fixed_mechanisms))
        stack.enter_context(_patch_attr(CS, "_mechanism_has_conflicts", fixed_mechanism_has_conflicts))
        stack.enter_context(_patch_attr(CS, "resolve_conflicts", fixed_resolve_conflicts))
        stack.enter_context(_patch_attr(CS, "conflicts_with", fixed_conflicts_with))
        stack.enter_context(
            _patch_attr(
                CS,
                "nonconflicting_consistent_ces_set",
                fixed_nonconflicting_consistent_ces_set,
            )
        )
        yield


# ---------------------------------------------------------------------------
# PYPHI-MDLT-04: pyphi/labels.py
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_mdlt_04():
    NL = labels_mod.NodeLabels

    def fixed_coerce_to_indices(self, nodes):
        if nodes is None:
            return self.node_indices
        nodes = tuple(nodes)
        if all(isinstance(node, str) for node in nodes):
            indices = self.labels2indices(nodes)
        else:
            indices = map(int, nodes)
        return tuple(sorted(set(indices)))

    def fixed_coerce_to_labels(self, nodes):
        if nodes is None:
            return self.labels
        nodes = tuple(nodes)
        if all(
            isinstance(node, (int, np.integer)) and not isinstance(node, bool)
            for node in nodes
        ):
            labels = self.indices2labels(tuple(int(n) for n in nodes))
        else:
            labels = nodes
        return tuple(labels)

    with contextlib.ExitStack() as stack:
        stack.enter_context(_patch_attr(NL, "coerce_to_indices", fixed_coerce_to_indices))
        stack.enter_context(_patch_attr(NL, "coerce_to_labels", fixed_coerce_to_labels))
        yield


# ---------------------------------------------------------------------------
# PYPHI-MDLT-05: pyphi/resolve_ties.py
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_mdlt_05():
    reg = rt_mod.phi_object_tie_resolution_strategies.store
    orig_neg_phi = reg["NEGATIVE_PHI"]
    orig_neg_norm_phi = reg["NEGATIVE_NORMALIZED_PHI"]

    def fixed_neg_phi(m):
        val = m.phi
        return pf_mod.PyPhiFloat(-float(val)) if isinstance(val, pf_mod.PyPhiFloat) else -val

    def fixed_neg_norm_phi(m):
        val = m.normalized_phi
        return pf_mod.PyPhiFloat(-float(val)) if isinstance(val, pf_mod.PyPhiFloat) else -val

    def fixed_resolve(objects, strategy, operation, default=rt_mod.NO_DEFAULT):
        is_none_strategy = strategy == "NONE" or (
            isinstance(strategy, Sequence)
            and not isinstance(strategy, str)
            and len(strategy) == 1
            and strategy[0] == "NONE"
        )
        if is_none_strategy:
            yield from rt_mod.iter_with_default(objects, default=default)
            return
        sort_key = rt_mod._strategies_to_key_function(strategy)
        objects, to_transform = itertools.tee(objects)
        values = list(map(sort_key, to_transform))
        extremum = operation(values, default=default)
        ties = (obj for obj, value in zip(objects, values) if value == extremum)
        yield from rt_mod.iter_with_default(ties, default=default)

    reg["NEGATIVE_PHI"] = fixed_neg_phi
    reg["NEGATIVE_NORMALIZED_PHI"] = fixed_neg_norm_phi
    try:
        with _patch_attr(rt_mod, "resolve", fixed_resolve):
            yield
    finally:
        reg["NEGATIVE_PHI"] = orig_neg_phi
        reg["NEGATIVE_NORMALIZED_PHI"] = orig_neg_norm_phi


# ---------------------------------------------------------------------------
# PYPHI-MDLT-06: pyphi/network_generator/__init__.py
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_mdlt_06():
    def fixed_build_tpm(unit_functions, weights, **kwargs):
        weights = np.asarray(weights)
        if weights.ndim != 2 or weights.shape[0] != weights.shape[1]:
            raise ValueError("weights must be a square matrix")

        N = weights.shape[0]

        if isinstance(unit_functions, Iterable) and not isinstance(unit_functions, (str, bytes)):
            unit_functions = list(unit_functions)
            if len(unit_functions) != N:
                raise ValueError(
                    "Number of unit functions must match number of nodes in weight matrix"
                )
        else:
            unit_functions = [unit_functions] * N

        tpm = np.zeros([2] * N + [N])
        for state in utils.all_states(N):
            for element, func in enumerate(unit_functions):
                if isinstance(func, str):
                    func = ng_mod.UNIT_FUNCTIONS[func]
                tpm[state + (element,)] = func(element, weights, state, **kwargs)
        return tpm

    def fixed_build_network(unit_functions, weights, node_labels=None, **kwargs):
        weights = np.asarray(weights)
        if weights.ndim != 2 or weights.shape[0] != weights.shape[1]:
            raise ValueError("weights must be a square matrix")
        N = weights.shape[0]
        if node_labels is None:
            if N <= len(ng_mod.string.ascii_uppercase):
                node_labels = ng_mod.string.ascii_uppercase[:N]
            else:
                node_labels = labels_mod.default_labels(range(N))
        tpm = ng_mod.build_tpm(unit_functions, weights, **kwargs)
        cm = (weights != 0).astype(int)
        return Network(tpm, cm=cm, node_labels=node_labels)

    with contextlib.ExitStack() as stack:
        stack.enter_context(_patch_attr(ng_mod, "build_tpm", fixed_build_tpm))
        stack.enter_context(_patch_attr(ng_mod, "build_network", fixed_build_network))
        yield


# ---------------------------------------------------------------------------
# PYPHI-MDLT-07: pyphi/network_generator/unit_functions.py & utils.py
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_mdlt_07():
    from toolz import curry

    @curry
    def fixed_boolean_function(element, weights, state, on_inputs=(), **kwargs):
        weights = np.asarray(weights)
        if np.any((weights != 1) & (weights != 0)):
            raise NotImplementedError("weights must be 0 or 1")
        if not on_inputs:
            return False
        lengths = set(map(len, on_inputs))
        if len(lengths) != 1:
            raise ValueError("on_inputs must all be the same length")
        inputs = tuple(ngu_mod.weighted_inputs(element, weights, state))
        expected_len = next(iter(lengths))
        if len(inputs) != expected_len:
            raise ValueError("nonzero input weights and on_input lengths must match")
        return inputs in on_inputs

    def fixed_to_topological_ordering(element, weights, state, layers):
        topo_input_weights = []
        topo_state = []
        layer_sizes = set()
        for layer in layers:
            layer_sizes.add(len(layer))
            if len(layer_sizes) > 1:
                raise NotImplementedError(
                    "cannot use topological ordering with different layer sizes"
                )
            layer = sorted(layer)
            layer_input_weights = weights[layer]
            layer_state = state[layer]
            topo_input_weights.extend(np.roll(layer_input_weights, -element))
            topo_state.extend(np.roll(layer_state, -element))
        return np.array(topo_input_weights), np.array(topo_state)

    orig_reg_bool = ng_mod.UNIT_FUNCTIONS["boolean"]
    ng_mod.UNIT_FUNCTIONS["boolean"] = fixed_boolean_function
    try:
        with contextlib.ExitStack() as stack:
            stack.enter_context(_patch_attr(uf_mod, "boolean_function", fixed_boolean_function))
            stack.enter_context(
                _patch_attr(ngu_mod, "to_topological_ordering", fixed_to_topological_ordering)
            )
            yield
    finally:
        ng_mod.UNIT_FUNCTIONS["boolean"] = orig_reg_bool


# ---------------------------------------------------------------------------
# PYPHI-MDLT-08: pyphi/examples.py
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_mdlt_08():
    def fixed_basic_network(cm=True):
        tpm = np.array([
            [0, 0, 0],
            [0, 0, 1],
            [1, 0, 1],
            [1, 0, 0],
            [1, 1, 0],
            [1, 1, 1],
            [1, 1, 1],
            [1, 1, 0],
        ])
        if cm is True:
            cm_arr = np.array([
                [0, 0, 1],
                [1, 0, 1],
                [1, 1, 0],
            ])
        elif cm is False or cm is None:
            cm_arr = None
        else:
            cm_arr = np.asarray(cm)
        return Network(tpm, cm=cm_arr, node_labels=ex_mod.LABELS[: tpm.shape[1]])

    orig_reg = ex_mod.EXAMPLES["network"]["basic"]
    ex_mod.EXAMPLES["network"]["basic"] = fixed_basic_network
    try:
        with _patch_attr(ex_mod, "basic_network", fixed_basic_network):
            yield
    finally:
        ex_mod.EXAMPLES["network"]["basic"] = orig_reg


# ---------------------------------------------------------------------------
# PYPHI-MDLT-09: pyphi/data_structures/hashable_ordered_set.py
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_mdlt_09():
    HOS = hos_mod.HashableOrderedSet
    OrderedSet = hos_mod.OrderedSet

    def fixed_eq(self, other):
        return OrderedSet.__eq__(self, other)

    with _patch_attr(HOS, "__eq__", fixed_eq):
        yield


# ---------------------------------------------------------------------------
# PYPHI-MDLT-10: pyphi/data_structures/pyphi_float.py
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_mdlt_10():
    PF = pf_mod.PyPhiFloat

    def _is_real(other):
        return isinstance(other, (Real, np.number)) and not isinstance(other, (complex, np.complexfloating))

    def fixed_eq(self, other):
        if not _is_real(other):
            return False
        return utils.eq(float(self), float(other))

    def fixed_ne(self, other):
        if not _is_real(other):
            return True
        return not utils.eq(float(self), float(other))

    def fixed_lt(self, other):
        if not _is_real(other):
            return NotImplemented
        return float.__lt__(self, float(other)) and not utils.eq(float(self), float(other))

    def fixed_gt(self, other):
        if not _is_real(other):
            return NotImplemented
        return float.__gt__(self, float(other)) and not utils.eq(float(self), float(other))

    def fixed_le(self, other):
        if not _is_real(other):
            return NotImplemented
        return float.__le__(self, float(other)) or utils.eq(float(self), float(other))

    def fixed_ge(self, other):
        if not _is_real(other):
            return NotImplemented
        return float.__ge__(self, float(other)) or utils.eq(float(self), float(other))

    def fixed_neg(self):
        return type(self)(float.__neg__(self))

    def fixed_pos(self):
        return type(self)(float.__pos__(self))

    def fixed_abs(self):
        return type(self)(float.__abs__(self))

    def fixed_hash(self):
        # Tolerance-based equality is non-transitive across finite reals;
        # a constant hash for finite values is the unique hash preserving
        # (a == b) => (hash(a) == hash(b)) across all rounding boundaries.
        val = float(self)
        if not math.isfinite(val):
            return float.__hash__(val)
        return 0

    with contextlib.ExitStack() as stack:
        stack.enter_context(_patch_attr(PF, "__eq__", fixed_eq))
        stack.enter_context(_patch_attr(PF, "__ne__", fixed_ne))
        stack.enter_context(_patch_attr(PF, "__lt__", fixed_lt))
        stack.enter_context(_patch_attr(PF, "__gt__", fixed_gt))
        stack.enter_context(_patch_attr(PF, "__le__", fixed_le))
        stack.enter_context(_patch_attr(PF, "__ge__", fixed_ge))
        stack.enter_context(_patch_attr(PF, "__neg__", fixed_neg))
        stack.enter_context(_patch_attr(PF, "__pos__", fixed_pos))
        stack.enter_context(_patch_attr(PF, "__abs__", fixed_abs))
        stack.enter_context(_patch_attr(PF, "__hash__", fixed_hash))
        yield


# ---------------------------------------------------------------------------
# PYPHI-MDLT-11: pyphi/data_structures/array_like.py & deepchainmap.py
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_mdlt_11():
    AL = al_mod.ArrayLike
    DCM = dcm_mod.DeepChainMap

    def _unwrap_recursive(obj, value_attr):
        if isinstance(obj, AL):
            return getattr(obj, obj._VALUE_ATTR)
        if isinstance(obj, tuple):
            return tuple(_unwrap_recursive(x, value_attr) for x in obj)
        if isinstance(obj, list):
            return [_unwrap_recursive(x, value_attr) for x in obj]
        return obj

    def fixed_array_function(self, func, types, args, kwargs):
        if func not in self._TYPE_CLOSED_FUNCTIONS:
            return NotImplemented
        if not all(issubclass(t, AL) for t in types):
            return NotImplemented
        updated_args = [_unwrap_recursive(arg, self._VALUE_ATTR) for arg in args]
        updated_kwargs = {
            k: _unwrap_recursive(v, self._VALUE_ATTR) for k, v in kwargs.items()
        }
        result = func(*updated_args, **updated_kwargs)
        if isinstance(result, np.ndarray):
            return type(self)(result)
        return result

    def fixed_array(self, dtype=None, copy=None):
        arr = np.asarray(self.__getattribute__(self._VALUE_ATTR), dtype=dtype)
        if copy is True:
            return arr.copy()
        return arr

    def fixed_depth_first_update(target, source):
        for key, val in source.items():
            if not isinstance(val, Mapping):
                target[key] = val
                continue
            if key not in target or not isinstance(target[key], Mapping):
                target[key] = {}
            fixed_depth_first_update(target[key], val)

    def fixed_dcm_getitem(self, key):
        submaps = [mapping for mapping in self.maps if key in mapping]
        if not submaps:
            return self.__missing__(key)
        if isinstance(submaps[0][key], Mapping):
            mapping_vals = [
                submap[key] for submap in submaps if isinstance(submap[key], Mapping)
            ]
            return self.SUBMAPPING_TYPE(*mapping_vals)
        return super(DCM, self).__getitem__(key)

    with contextlib.ExitStack() as stack:
        stack.enter_context(_patch_attr(AL, "__array_function__", fixed_array_function))
        stack.enter_context(_patch_attr(AL, "__array__", fixed_array))
        stack.enter_context(_patch_attr(dcm_mod, "_depth_first_update", fixed_depth_first_update))
        stack.enter_context(_patch_attr(DCM, "__getitem__", fixed_dcm_getitem))
        yield


PATCH_REGISTRY = {
    "PYPHI-MDLT-01": patch_mdlt_01,
    "PYPHI-MDLT-02": patch_mdlt_02,
    "PYPHI-MDLT-03": patch_mdlt_03,
    "PYPHI-MDLT-04": patch_mdlt_04,
    "PYPHI-MDLT-05": patch_mdlt_05,
    "PYPHI-MDLT-06": patch_mdlt_06,
    "PYPHI-MDLT-07": patch_mdlt_07,
    "PYPHI-MDLT-08": patch_mdlt_08,
    "PYPHI-MDLT-09": patch_mdlt_09,
    "PYPHI-MDLT-10": patch_mdlt_10,
    "PYPHI-MDLT-11": patch_mdlt_11,
}

# Exact (target, attr_name) pairs modified across all 11 patches for C2 teardown audit
PATCHED_TARGETS = [
    (macro_mod.SystemAttrs, "node_labels"),
    (macro_mod, "_partitions_list"),
    (macro_mod, "run_tpm"),
    (macro_mod, "all_macro_systems"),
    (dyn_mod, "simulate_one_timestep_from_pandas_state_by_state"),
    (dyn_mod, "simulate"),
    (cs_mod.CompositionalState, "__init__"),
    (cs_mod.CompositionalState, "mechanisms"),
    (cs_mod.CompositionalState, "_mechanism_has_conflicts"),
    (cs_mod.CompositionalState, "resolve_conflicts"),
    (cs_mod.CompositionalState, "conflicts_with"),
    (cs_mod.CompositionalState, "nonconflicting_consistent_ces_set"),
    (labels_mod.NodeLabels, "coerce_to_indices"),
    (labels_mod.NodeLabels, "coerce_to_labels"),
    (rt_mod, "resolve"),
    (ng_mod, "build_tpm"),
    (ng_mod, "build_network"),
    (uf_mod, "boolean_function"),
    (ngu_mod, "to_topological_ordering"),
    (ex_mod, "basic_network"),
    (hos_mod.HashableOrderedSet, "__eq__"),
    (pf_mod.PyPhiFloat, "__eq__"),
    (pf_mod.PyPhiFloat, "__ne__"),
    (pf_mod.PyPhiFloat, "__lt__"),
    (pf_mod.PyPhiFloat, "__gt__"),
    (pf_mod.PyPhiFloat, "__le__"),
    (pf_mod.PyPhiFloat, "__ge__"),
    (pf_mod.PyPhiFloat, "__neg__"),
    (pf_mod.PyPhiFloat, "__pos__"),
    (pf_mod.PyPhiFloat, "__abs__"),
    (pf_mod.PyPhiFloat, "__hash__"),
    (al_mod.ArrayLike, "__array_function__"),
    (al_mod.ArrayLike, "__array__"),
    (dcm_mod, "_depth_first_update"),
    (dcm_mod.DeepChainMap, "__getitem__"),
]


def snapshot_targets():
    """Return exact descriptor/object identity snapshot of all patched targets."""
    snap = {}
    for target, name in PATCHED_TARGETS:
        if isinstance(target, type):
            snap[(target, name)] = target.__dict__.get(name, _MISSING)
        else:
            snap[(target, name)] = getattr(target, name, _MISSING)
    # Also snapshot mutable registry dicts patched in-memory
    snap[("rt_store", "NEGATIVE_PHI")] = rt_mod.phi_object_tie_resolution_strategies.store["NEGATIVE_PHI"]
    snap[("rt_store", "NEGATIVE_NORMALIZED_PHI")] = rt_mod.phi_object_tie_resolution_strategies.store["NEGATIVE_NORMALIZED_PHI"]
    snap[("ng_uf", "boolean")] = ng_mod.UNIT_FUNCTIONS["boolean"]
    snap[("ex_reg", "basic")] = ex_mod.EXAMPLES["network"]["basic"]
    return snap


def compare_snapshots(before: dict, after: dict) -> list[str]:
    mismatches = []
    for key in before:
        if before[key] is not after[key]:
            mismatches.append(f"{key}: restored object identity mismatch")
    return mismatches


@contextlib.contextmanager
def all_patches():
    """Enter all 11 reversible in-memory patches simultaneously."""
    with contextlib.ExitStack() as stack:
        for patch_cm in PATCH_REGISTRY.values():
            stack.enter_context(patch_cm())
        yield
