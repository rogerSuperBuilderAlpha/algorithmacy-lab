"""Reversible in-memory monkey-patch prototypes for discovered PyPhi 4.0 bugs.

NEVER modifies site-packages/pyphi on disk. Every patch is a strict context manager
that restores original functions/methods on exit.
"""

from __future__ import annotations

from contextlib import contextmanager

import pyphi
from pyphi import (
    connectivity,
    new_big_phi,
    partition as pyphi_partition,
    relations as pyphi_relations,
    tpm as pyphi_tpm,
)


@contextmanager
def patch_general_partition_filter():
    """PATCH-01: Fix dead branch 'if partitions == "GENERAL":' in new_big_phi.sia().

    Upstream file: pyphi/new_big_phi/__init__.py:351-365
    Bug: 'if partitions == "GENERAL":' is nested inside 'if partitions is None:',
    making it unreachable dead code. It should check 'partition_scheme == "GENERAL"'.
    """
    orig_sia = new_big_phi.sia

    def fixed_sia(
        subsystem,
        repertoire_distance=None,
        directions=None,
        partition_scheme=None,
        partitions=None,
        system_state=None,
        **kwargs,
    ):
        scheme = pyphi.conf.fallback(partition_scheme, pyphi.config.SYSTEM_PARTITION_TYPE)
        if partitions is None and scheme == "GENERAL":
            def is_disconnecting_partition(part):
                return (
                    not connectivity.is_strong(subsystem.apply_cut(part).proper_cm)
                ) or len(subsystem) == 1

            partitions = pyphi_partition.system_partitions(
                subsystem.node_indices,
                node_labels=subsystem.node_labels,
                partition_scheme=scheme,
                filter_func=is_disconnecting_partition,
            )
        return orig_sia(
            subsystem,
            repertoire_distance=repertoire_distance,
            directions=directions,
            partition_scheme=partition_scheme,
            partitions=partitions,
            system_state=system_state,
            **kwargs,
        )

    new_big_phi.sia = fixed_sia
    new_big_phi._sia = fixed_sia
    try:
        yield
    finally:
        new_big_phi.sia = orig_sia
        new_big_phi._sia = orig_sia


@contextmanager
def patch_analytical_relations_and_phistructure_eq():
    """PATCH-02: Fix AnalyticalRelations value equality/hashing/to_json and PhiStructure.__eq__ type guard.

    Upstream files:
      - pyphi/relations.py:258-315 (AnalyticalRelations lacks __eq__, __hash__, overrides to_json)
      - pyphi/new_big_phi/__init__.py:471-480 (PhiStructure.__eq__ crashes on non-PhiStructure)
    """
    AR = pyphi_relations.AnalyticalRelations
    PS = new_big_phi.PhiStructure

    orig_ar_eq = AR.__eq__
    orig_ar_hash = AR.__hash__
    orig_ar_to_json = AR.to_json if "to_json" in AR.__dict__ else None
    orig_ps_eq = PS.__eq__

    def ar_eq(self, other):
        if not isinstance(other, AR):
            return NotImplemented
        return self.distinctions == other.distinctions

    def ar_hash(self):
        return hash((AR, self.distinctions))

    def ar_to_json(self):
        return {
            "distinctions": self.distinctions,
            "num_relations": self.num_relations(),
            "sum_phi": self.sum_phi(),
        }

    def ps_eq(self, other):
        if not isinstance(other, PS):
            return False
        return (
            self.sia == other.sia
            and self.distinctions == other.distinctions
            and self.relations == other.relations
        )

    AR.__eq__ = ar_eq
    AR.__hash__ = ar_hash
    AR.to_json = ar_to_json
    PS.__eq__ = ps_eq
    try:
        yield
    finally:
        AR.__eq__ = orig_ar_eq
        AR.__hash__ = orig_ar_hash
        if orig_ar_to_json is None:
            delattr(AR, "to_json")
        else:
            AR.to_json = orig_ar_to_json
        PS.__eq__ = orig_ps_eq


@contextmanager
def patch_concrete_relations_init():
    """PATCH-03: Fix ConcreteRelations(frozenset, Relations) missing cache initialization.

    Upstream file: pyphi/relations.py:225-248
    Bug: ConcreteRelations inherits from frozenset first; frozenset.__init__ does not
    call Relations.__init__, so _sum_phi_cached and _num_relations_cached are unset,
    causing AttributeError on .sum_phi() and .num_relations().
    """
    CR = pyphi_relations.ConcreteRelations
    orig_new = CR.__new__ if "__new__" in CR.__dict__ else None

    def cr_new(cls, iterable=()):
        self = frozenset.__new__(cls, iterable)
        self._num_relations_cached = None
        self._sum_phi_cached = None
        return self

    CR.__new__ = cr_new
    try:
        yield
    finally:
        if orig_new is None:
            delattr(CR, "__new__")
        else:
            CR.__new__ = orig_new


@contextmanager
def patch_relation_face_json_and_ordering():
    """PATCH-04: Fix RelationFace.to_json/from_json missing phi and ordering methods.

    Upstream file: pyphi/relations.py:25-95
    Bug:
      1. @total_ordering is applied to __lt__ method instead of class RelationFace.
      2. to_json() omits 'phi', and from_json() calls cls(data['relata']) without phi=,
         raising ValueError('phi keyword argument is required').
    """
    RF = pyphi_relations.RelationFace
    orig_to_json = RF.to_json
    orig_from_json = RF.from_json
    orig_le = RF.__le__ if "__le__" in RF.__dict__ else None
    orig_gt = RF.__gt__ if "__gt__" in RF.__dict__ else None
    orig_ge = RF.__ge__ if "__ge__" in RF.__dict__ else None

    def to_json(self):
        return {"relata": list(self), "phi": float(self.phi)}

    @classmethod
    def from_json(cls, data):
        return cls(data["relata"], phi=data["phi"])

    RF.to_json = to_json
    RF.from_json = from_json
    RF.__le__ = lambda self, other: self.phi <= other.phi
    RF.__gt__ = lambda self, other: self.phi > other.phi
    RF.__ge__ = lambda self, other: self.phi >= other.phi
    try:
        yield
    finally:
        RF.to_json = orig_to_json
        RF.from_json = orig_from_json
        for attr, orig in (("__le__", orig_le), ("__gt__", orig_gt), ("__ge__", orig_ge)):
            if orig is None:
                delattr(RF, attr)
            else:
                setattr(RF, attr, orig)


@contextmanager
def patch_all_relations_shortcircuit():
    """PATCH-05: Avoid calling graphillion.setset when len(distinctions) < min_degree.

    Upstream file: pyphi/relations.py:185-205
    Bug: all_relations() unconditionally calls _combinations_with_nonempty_congruent_overlap()
    (and thus graphillion.setset) even when len(distinctions) < min_degree (0 or 1),
    where no multi-distinction combinations can exist.
    """
    orig_all = pyphi_relations.all_relations

    def fixed_all_relations(distinctions, min_degree=2, max_degree=None, **kwargs):
        distinctions = distinctions.unflatten()
        yield from pyphi_relations._self_relations(distinctions)
        if len(distinctions) < min_degree:
            return
        yield from (
            r for r in orig_all(distinctions, min_degree=min_degree, max_degree=max_degree, **kwargs)
            if not r.is_self_relation
        )

    pyphi_relations.all_relations = fixed_all_relations
    try:
        yield
    finally:
        pyphi_relations.all_relations = orig_all


@contextmanager
def patch_condition_tpm_validate_flag():
    """PATCH-06: Honor config.VALIDATE_SUBSYSTEM_STATES in tpm.backward_tpm().

    Upstream files: pyphi/tpm.py:675-705; pyphi/subsystem.py:110-115
    Bug: subsystem.__init__ calls _backward_tpm() for proper subsystems with background
    nodes; backward_tpm() raises StateUnreachableError unconditionally at line 699 when
    normalization == 0.0, ignoring config.VALIDATE_SUBSYSTEM_STATES = False.
    """
    import numpy as np
    from pyphi import subsystem as pyphi_subsystem

    orig_btpm = pyphi_tpm.backward_tpm
    orig_sub_btpm = pyphi_subsystem._backward_tpm

    def fixed_backward_tpm(forward_tpm, current_state, system_indices, remove_background=False):
        try:
            return orig_btpm(
                forward_tpm, current_state, system_indices, remove_background=remove_background
            )
        except pyphi.exceptions.StateUnreachableError:
            if pyphi.config.VALIDATE_SUBSYSTEM_STATES:
                raise
            all_indices = tuple(range(forward_tpm.number_of_units))
            sys_idx = tuple(sorted(system_indices))
            bg_idx = tuple(sorted(set(all_indices) - set(sys_idx)))
            # Uniform marginalization over background units when state has 0 incoming mass
            btpm = forward_tpm.tpm.mean(axis=bg_idx, keepdims=True)
            if remove_background:
                btpm = btpm[..., list(sys_idx)]
            return pyphi_tpm.ExplicitTPM(btpm)

    pyphi_tpm.backward_tpm = fixed_backward_tpm
    pyphi_subsystem._backward_tpm = fixed_backward_tpm
    try:
        yield
    finally:
        pyphi_tpm.backward_tpm = orig_btpm
        pyphi_subsystem._backward_tpm = orig_sub_btpm
