"""Reversible in-memory context-manager patches for PyPhi 4.0 (b78d0e342) defects
PYPHI-ACV-01 through PYPHI-ACV-12.

NEVER modifies site-packages/pyphi/ on disk. Every context manager restores exact
original Python attributes on exit (clean teardown verified by Control C2).
"""

from __future__ import annotations

from contextlib import ExitStack, contextmanager
from itertools import zip_longest
import operator

import numpy as np
from toolz import curry

import pyphi
from pyphi import actual, exceptions, jsonify as _jsonify_mod, subsystem as _subsystem_mod, tpm as _tpm_mod, utils, validate
from pyphi.compute import subsystem as _comp_sub
from pyphi.conf import config
from pyphi.direction import Direction
from pyphi.models import cuts as _cuts_mod, fmt
from pyphi.models.actual_causation import AcRepertoireIrreducibilityAnalysis, _null_ac_ria
from pyphi.models import Concept
from pyphi.partition import mip_partitions


@contextmanager
def _patch_attr(obj, name: str, replacement):
    sentinel = object()
    had_own = name in getattr(obj, "__dict__", {})
    orig = obj.__dict__[name] if had_own else getattr(obj, name, sentinel)
    setattr(obj, name, replacement)
    try:
        yield
    finally:
        if had_own:
            setattr(obj, name, orig)
        elif orig is sentinel:
            delattr(obj, name)
        else:
            # Inherited attribute was shadowed on subclass: delete from subclass dict
            delattr(obj, name)


# ---------------------------------------------------------------------------
# PYPHI-ACV-01: backward_tpm ignores config.VALIDATE_SUBSYSTEM_STATES = False
# ---------------------------------------------------------------------------
@contextmanager
def patch_acv_01():
    orig_tpm_btpm = _tpm_mod.backward_tpm
    orig_sub_btpm = _subsystem_mod._backward_tpm

    def _patched_backward_tpm(
        forward_tpm,
        current_state,
        system_indices,
        remove_background: bool = False,
    ):
        all_indices = tuple(range(forward_tpm.number_of_units))
        system_indices = tuple(sorted(system_indices))
        background_indices = tuple(sorted(set(all_indices) - set(system_indices)))
        if not set(system_indices).issubset(set(all_indices)):
            raise ValueError(
                "system_indices must be a subset of `range(forward_tpm.number_of_units))`"
            )

        pr_current_state = _tpm_mod.probability_of_current_state(
            forward_tpm, current_state
        )
        pr_current_state_given_only_background = pr_current_state.sum(
            axis=tuple(system_indices), keepdims=True
        )
        normalization = np.sum(pr_current_state)
        if normalization == 0.0:
            if config.VALIDATE_SUBSYSTEM_STATES:
                raise exceptions.StateUnreachableError(current_state)
            # Uniform background marginalization when state validation is disabled
            if background_indices:
                btpm = forward_tpm.tpm.mean(axis=background_indices, keepdims=True)
            else:
                btpm = forward_tpm.tpm.copy()
        else:
            btpm = (
                forward_tpm * pr_current_state_given_only_background / normalization
            ).sum(axis=background_indices, keepdims=True)
        if remove_background:
            btpm = btpm[..., list(system_indices)]
        return _tpm_mod.ExplicitTPM(btpm)

    with (
        _patch_attr(_tpm_mod, "backward_tpm", _patched_backward_tpm),
        _patch_attr(_subsystem_mod, "_backward_tpm", _patched_backward_tpm),
    ):
        yield


# ---------------------------------------------------------------------------
# PYPHI-ACV-02: Transition.__init__ uses raw cause_indices for external_indices
# ---------------------------------------------------------------------------
@contextmanager
def patch_acv_02():
    orig_init = actual.Transition.__init__

    def _patched_init(
        self,
        network,
        before_state,
        after_state,
        cause_indices,
        effect_indices,
        cut=None,
        noise_background=False,
    ):
        coerce = network.node_labels.coerce_to_indices
        coerced_cause = coerce(cause_indices)
        coerced_effect = coerce(effect_indices)
        orig_init(
            self,
            network,
            before_state,
            after_state,
            coerced_cause,
            coerced_effect,
            cut=cut,
            noise_background=noise_background,
        )

    with _patch_attr(actual.Transition, "__init__", _patched_init):
        yield


# ---------------------------------------------------------------------------
# PYPHI-ACV-03: Transition drops noise_background in apply_cut/to_json/eq/hash
# ---------------------------------------------------------------------------
@contextmanager
def patch_acv_03():
    orig_init = actual.Transition.__init__

    def _patched_init(
        self,
        network,
        before_state,
        after_state,
        cause_indices,
        effect_indices,
        cut=None,
        noise_background=False,
    ):
        orig_init(
            self,
            network,
            before_state,
            after_state,
            cause_indices,
            effect_indices,
            cut=cut,
            noise_background=noise_background,
        )
        self.noise_background = bool(noise_background)

    def _patched_apply_cut(self, cut):
        return actual.Transition(
            self.network,
            self.before_state,
            self.after_state,
            self.cause_indices,
            self.effect_indices,
            cut,
            noise_background=self.noise_background,
        )

    def _patched_to_json(self):
        return {
            "network": self.network,
            "before_state": self.before_state,
            "after_state": self.after_state,
            "cause_indices": self.cause_indices,
            "effect_indices": self.effect_indices,
            "cut": self.cut,
            "noise_background": self.noise_background,
        }

    def _patched_eq(self, other):
        if not isinstance(other, actual.Transition):
            return False
        return (
            self.cause_indices == other.cause_indices
            and self.effect_indices == other.effect_indices
            and self.before_state == other.before_state
            and self.after_state == other.after_state
            and self.network == other.network
            and self.cut == other.cut
            and self.noise_background == other.noise_background
        )

    def _patched_hash(self):
        return hash(
            (
                self.cause_indices,
                self.effect_indices,
                self.before_state,
                self.after_state,
                self.network,
                self.cut,
                self.noise_background,
            )
        )

    with (
        _patch_attr(actual.Transition, "__init__", _patched_init),
        _patch_attr(actual.Transition, "apply_cut", _patched_apply_cut),
        _patch_attr(actual.Transition, "to_json", _patched_to_json),
        _patch_attr(actual.Transition, "__eq__", _patched_eq),
        _patch_attr(actual.Transition, "__hash__", _patched_hash),
    ):
        yield


# ---------------------------------------------------------------------------
# PYPHI-ACV-04: Transition.find_mip raises UnboundLocalError on empty mechanism
# ---------------------------------------------------------------------------
@contextmanager
def patch_acv_04():
    def _patched_find_mip(self, direction, mechanism, purview, allow_neg=False):
        if not mechanism or not purview:
            return _null_ac_ria(
                self.mechanism_state(direction), direction, mechanism, purview
            )

        alpha_min = float("inf")
        acria = _null_ac_ria(
            self.mechanism_state(direction), direction, mechanism, purview
        )
        probability = self.probability(direction, mechanism, purview)

        for partition in mip_partitions(mechanism, purview, self.node_labels):
            partitioned_probability = self.partitioned_probability(direction, partition)
            alpha = actual.probability_distance(probability, partitioned_probability)

            if utils.eq(alpha, 0) or (alpha < 0 and not allow_neg):
                return _null_ac_ria(
                    self.mechanism_state(direction),
                    direction,
                    mechanism,
                    purview,
                    partition,
                )

            if (abs(alpha_min) - abs(alpha)) > 10 ** (-config.PRECISION):
                alpha_min = alpha
                acria = AcRepertoireIrreducibilityAnalysis(
                    state=self.mechanism_state(direction),
                    direction=direction,
                    mechanism=mechanism,
                    purview=purview,
                    partition=partition,
                    probability=probability,
                    partitioned_probability=partitioned_probability,
                    node_labels=self.node_labels,
                    alpha=alpha_min,
                )
        return acria

    with _patch_attr(actual.Transition, "find_mip", _patched_find_mip):
        yield


# ---------------------------------------------------------------------------
# PYPHI-ACV-05: nice_true_ces crashes/truncates on asymmetric cause/effect counts
# ---------------------------------------------------------------------------
@contextmanager
def patch_acv_05():
    def _patched_nice_true_ces(tc):
        cause_list = []
        next_list = []
        cause = "<--"
        effect = "-->"
        for event in tc:
            if event.direction == Direction.CAUSE:
                cause_list.append(
                    [
                        "{0:.4f}".format(round(event.alpha, 4)),
                        event.mechanism,
                        cause,
                        event.purview,
                    ]
                )
            elif event.direction == Direction.EFFECT:
                next_list.append(
                    [
                        "{0:.4f}".format(round(event.alpha, 4)),
                        event.mechanism,
                        effect,
                        event.purview,
                    ]
                )
            else:
                validate.direction(event.direction)
        return list(zip_longest(cause_list, next_list, fillvalue=None))

    with _patch_attr(actual, "nice_true_ces", _patched_nice_true_ces):
        yield


# ---------------------------------------------------------------------------
# PYPHI-ACV-06: SystemPartition.__eq__ and __hash__ ignore direction
# ---------------------------------------------------------------------------
@contextmanager
def patch_acv_06():
    def _patched_eq(self, other):
        if type(self) is not type(other):
            return False
        return (
            self.direction == other.direction
            and self.from_nodes == other.from_nodes
            and self.to_nodes == other.to_nodes
        )

    def _patched_hash(self):
        return hash((self.direction, self.from_nodes, self.to_nodes))

    with (
        _patch_attr(_cuts_mod.SystemPartition, "__eq__", _patched_eq),
        _patch_attr(_cuts_mod.SystemPartition, "__hash__", _patched_hash),
    ):
        yield


# ---------------------------------------------------------------------------
# PYPHI-ACV-07: Cut.format() calls fmt.fmt_part(self) instead of fmt.fmt_cut
# ---------------------------------------------------------------------------
@contextmanager
def patch_acv_07():
    def _patched_format(self, node_labels=None):
        direction = getattr(self, "direction", None)
        if node_labels is not None:
            if isinstance(self, _cuts_mod.SystemPartition):
                target = _cuts_mod.SystemPartition(
                    self.direction,
                    self.from_nodes,
                    self.to_nodes,
                    node_labels=node_labels,
                )
            else:
                target = _cuts_mod.Cut(
                    self.from_nodes, self.to_nodes, node_labels=node_labels
                )
        else:
            target = self
        return fmt.fmt_cut(target, direction=direction)

    with _patch_attr(_cuts_mod.Cut, "format", _patched_format):
        yield


# ---------------------------------------------------------------------------
# PYPHI-ACV-08: CompleteGeneralKCut / CompleteGeneralSetPartition from_json
# ---------------------------------------------------------------------------
@contextmanager
def patch_acv_08():
    orig_loadable = _jsonify_mod._loadable_models

    def _patched_loadable():
        models_map = dict(orig_loadable())
        models_map["CompleteGeneralKCut"] = _cuts_mod.CompleteGeneralKCut
        models_map["CompleteGeneralSetPartition"] = _cuts_mod.CompleteGeneralSetPartition
        return models_map

    @classmethod
    def _patched_from_json(cls, data):
        return cls(
            node_indices=tuple(data["node_indices"]),
            node_labels=data.get("node_labels"),
        )

    with (
        _patch_attr(_cuts_mod.CompleteGeneralKCut, "from_json", _patched_from_json),
        _patch_attr(_jsonify_mod, "_loadable_models", _patched_loadable),
    ):
        yield


# ---------------------------------------------------------------------------
# PYPHI-ACV-09: Part.__eq__ AttributeError & ordering compares node_labels
# ---------------------------------------------------------------------------
@contextmanager
def patch_acv_09():
    def _patched_eq(self, other):
        if not isinstance(other, _cuts_mod.Part):
            return NotImplemented
        return (self.mechanism == other.mechanism) and (self.purview == other.purview)

    def _patched_lt(self, other):
        if not isinstance(other, _cuts_mod.Part):
            return NotImplemented
        return (self.mechanism, self.purview) < (other.mechanism, other.purview)

    def _patched_le(self, other):
        if not isinstance(other, _cuts_mod.Part):
            return NotImplemented
        return (self.mechanism, self.purview) <= (other.mechanism, other.purview)

    def _patched_gt(self, other):
        if not isinstance(other, _cuts_mod.Part):
            return NotImplemented
        return (self.mechanism, self.purview) > (other.mechanism, other.purview)

    def _patched_ge(self, other):
        if not isinstance(other, _cuts_mod.Part):
            return NotImplemented
        return (self.mechanism, self.purview) >= (other.mechanism, other.purview)

    with (
        _patch_attr(_cuts_mod.Part, "__eq__", _patched_eq),
        _patch_attr(_cuts_mod.Part, "__lt__", _patched_lt),
        _patch_attr(_cuts_mod.Part, "__le__", _patched_le),
        _patch_attr(_cuts_mod.Part, "__gt__", _patched_gt),
        _patch_attr(_cuts_mod.Part, "__ge__", _patched_ge),
    ):
        yield


# ---------------------------------------------------------------------------
# PYPHI-ACV-10: validate.coarse_grain overlap/empty & validate.time_scale bool
# ---------------------------------------------------------------------------
@contextmanager
def patch_acv_10():
    def _patched_time_scale(ts) -> None:
        if isinstance(ts, bool) or not isinstance(ts, int) or ts <= 0:
            raise ValueError("time scale must be a positive integer")

    def _patched_coarse_grain(cg) -> None:
        validate.partition(cg.partition)
        if len(cg.partition) != len(cg.grouping):
            raise ValueError("output and state groupings must be the same size")
        for part, group in zip(cg.partition, cg.grouping):
            if len(group) != 2:
                raise ValueError(
                    f"state grouping {group} must contain exactly two groups (OFF, ON)"
                )
            if not group[0] or not group[1]:
                raise ValueError(
                    f"state grouping {group} must have non-empty OFF and ON groups"
                )
            g0, g1 = set(group[0]), set(group[1])
            if g0 & g1:
                raise ValueError(
                    f"state grouping {group} has overlapping OFF and ON states: {g0 & g1}"
                )
            if set(range(len(part) + 1)) != (g0 | g1):
                raise ValueError(
                    "elements in output grouping {0} do not match "
                    "elements in state grouping {1}".format(part, group)
                )

    with (
        _patch_attr(validate, "time_scale", _patched_time_scale),
        _patch_attr(validate, "coarse_grain", _patched_coarse_grain),
    ):
        yield


# ---------------------------------------------------------------------------
# PYPHI-ACV-11: utils.all_same & utils.all_extrema fail on non-iterator iterables
# ---------------------------------------------------------------------------
@contextmanager
def patch_acv_11():
    @curry
    def _patched_all_same(comparison, seq):
        it = iter(seq)
        sentinel = object()
        first = next(it, sentinel)
        if first is sentinel:
            return True
        return all(comparison(first, other) for other in it)

    @curry
    def _patched_all_extrema(comparison, seq, default=utils.NO_DEFAULT):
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

    with (
        _patch_attr(utils, "all_same", _patched_all_same),
        _patch_attr(utils, "all_are_equal", _patched_all_same(utils.eq)),
        _patch_attr(utils, "all_are_identical", _patched_all_same(operator.is_)),
        _patch_attr(utils, "all_extrema", _patched_all_extrema),
        _patch_attr(utils, "all_minima", _patched_all_extrema(operator.lt)),
        _patch_attr(utils, "all_maxima", _patched_all_extrema(operator.gt)),
    ):
        yield


# ---------------------------------------------------------------------------
# PYPHI-ACV-12: sia_concept_style & ConceptStyleSystem.concept TypeError
# ---------------------------------------------------------------------------
@contextmanager
def patch_acv_12():
    def _patched_concept(
        self,
        mechanism,
        purviews=None,
        cause_purviews=None,
        effect_purviews=None,
        directions=None,
        progress=False,
        **kwargs,
    ):
        c_purv = cause_purviews if cause_purviews is not None else purviews
        e_purv = effect_purviews if effect_purviews is not None else purviews
        if c_purv is False:
            c_purv = None
        if e_purv is False:
            e_purv = None
        cause = self.cause_system.mic(mechanism, purviews=c_purv)
        effect = self.effect_system.mie(mechanism, purviews=e_purv)
        return Concept(mechanism=mechanism, cause=cause, effect=effect)

    def _patched_sia_concept_style(subsystem, **kwargs):
        unpartitioned_ces = _comp_sub._ces(subsystem, progress=kwargs.get("progress"))
        sia_cause = _comp_sub.directional_sia(
            subsystem, Direction.CAUSE, unpartitioned_ces, **kwargs
        )
        sia_effect = _comp_sub.directional_sia(
            subsystem, Direction.EFFECT, unpartitioned_ces, **kwargs
        )
        return _comp_sub.SystemIrreducibilityAnalysisConceptStyle(sia_cause, sia_effect)

    with (
        _patch_attr(_comp_sub.ConceptStyleSystem, "concept", _patched_concept),
        _patch_attr(_comp_sub, "sia_concept_style", _patched_sia_concept_style),
    ):
        yield


PATCH_REGISTRY = {
    "PYPHI-ACV-01": patch_acv_01,
    "PYPHI-ACV-02": patch_acv_02,
    "PYPHI-ACV-03": patch_acv_03,
    "PYPHI-ACV-04": patch_acv_04,
    "PYPHI-ACV-05": patch_acv_05,
    "PYPHI-ACV-06": patch_acv_06,
    "PYPHI-ACV-07": patch_acv_07,
    "PYPHI-ACV-08": patch_acv_08,
    "PYPHI-ACV-09": patch_acv_09,
    "PYPHI-ACV-10": patch_acv_10,
    "PYPHI-ACV-11": patch_acv_11,
    "PYPHI-ACV-12": patch_acv_12,
}


@contextmanager
def all_patches():
    """Apply all 12 reversible in-memory patches simultaneously."""
    with ExitStack() as stack:
        for patch_fn in PATCH_REGISTRY.values():
            stack.enter_context(patch_fn())
        yield
