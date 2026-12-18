"""Reversible in-memory context-manager patches for PyPhi 4.0 (b78d0e342).

Targets:
  - pyphi.new_big_phi (__init__.py)
  - pyphi.partition
  - pyphi.subsystem
  - pyphi.distribution
  - pyphi.relations
  - pyphi.metrics.distribution
  - pyphi.metrics.ces

NEVER modifies site-packages/pyphi/ on disk. Every patch restores exact
original attributes on context exit.
"""

from contextlib import ExitStack, contextmanager
from functools import cached_property
import itertools
from itertools import product

import numpy as np

import pyphi
from pyphi import (
    connectivity,
    distribution,
    metrics,
    new_big_phi,
    partition as pyphi_partition,
    relations as pyphi_relations,
    subsystem as pyphi_subsystem,
    utils,
)
from pyphi.conf import config, fallback
from pyphi.data_structures import PyPhiFloat
from pyphi.direction import Direction
from pyphi.models.cuts import Part
from pyphi.models.subsystem import StateSpecification, SystemStateSpecification


@contextmanager
def patch_spr_01():
    """PYPHI-SPR-01: Fix dead-code 'if partitions == "GENERAL":' in new_big_phi.sia().

    Checks partition_scheme == "GENERAL" instead of partitions == "GENERAL"
    when partitions is None, restoring the is_disconnecting_partition filter.
    """
    orig_sia = new_big_phi.sia
    orig__sia = new_big_phi._sia

    def fixed_sia(
        subsystem,
        repertoire_distance=None,
        directions=None,
        partition_scheme=None,
        partitions=None,
        system_state=None,
        **kwargs,
    ):
        resolved_scheme = fallback(partition_scheme, config.SYSTEM_PARTITION_TYPE)
        if partitions is None and resolved_scheme == "GENERAL" and subsystem:
            if connectivity.is_strong(subsystem.cm, subsystem.node_indices):
                def is_disconnecting_partition(part):
                    return (
                        not connectivity.is_strong(subsystem.apply_cut(part).proper_cm)
                    ) or len(subsystem) == 1

                partitions = pyphi_partition.system_partitions(
                    subsystem.node_indices,
                    node_labels=subsystem.node_labels,
                    partition_scheme=resolved_scheme,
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
        new_big_phi._sia = orig__sia


@contextmanager
def patch_spr_02():
    """PYPHI-SPR-02: Fix ±1e308 overflow in pointwise_mutual_information_vector
    and clamp negative raw GID phi in new_big_phi.evaluate_partition().
    """
    md = metrics.distribution
    orig_pmi_vec = md.pointwise_mutual_information_vector
    orig_eval_part = new_big_phi.evaluate_partition

    @md.np_suppress()
    def fixed_pmi_vec(p, q):
        p_arr = np.asarray(p, dtype=float)
        q_arr = np.asarray(q, dtype=float)
        return np.where(
            (p_arr == 0.0) | (q_arr == 0.0),
            0.0,
            np.log2(p_arr / q_arr),
        )

    def fixed_eval_part(
        partition,
        subsystem,
        system_state,
        repertoire_distance=None,
        directions=None,
    ):
        res = orig_eval_part(
            partition,
            subsystem,
            system_state,
            repertoire_distance=repertoire_distance,
            directions=directions,
        )
        if float(res.phi) < 0.0:
            res.phi = PyPhiFloat(0.0)
            res.normalized_phi = PyPhiFloat(0.0)
        return res

    md.pointwise_mutual_information_vector = fixed_pmi_vec
    new_big_phi.evaluate_partition = fixed_eval_part
    try:
        yield
    finally:
        md.pointwise_mutual_information_vector = orig_pmi_vec
        new_big_phi.evaluate_partition = orig_eval_part


@contextmanager
def patch_spr_03():
    """PYPHI-SPR-03: Fix float-noise tie detection in Subsystem.intrinsic_information
    and make new_big_phi.sia() invariant to state-tie ordering under node relabeling.
    """
    orig_ii = pyphi_subsystem.Subsystem.intrinsic_information
    orig_sia = new_big_phi.sia
    orig__sia = new_big_phi._sia

    def fixed_ii(
        self,
        direction,
        mechanism,
        purview,
        repertoire_distance=None,
        states=None,
    ):
        rd = fallback(repertoire_distance, config.REPERTOIRE_DISTANCE_INFORMATION)
        if rd != "GENERALIZED_INTRINSIC_DIFFERENCE":
            return orig_ii(
                self,
                direction,
                mechanism,
                purview,
                repertoire_distance=repertoire_distance,
                states=states,
            )
        if states is None:
            states = utils.all_states(len(purview))
        selectivity_repertoire = self.repertoire(direction, mechanism, purview)
        repertoire = self.forward_repertoire(direction, mechanism, purview, None)
        unconstrained_repertoire = self.unconstrained_forward_repertoire(
            direction, mechanism, purview
        )
        gid = metrics.distribution.generalized_intrinsic_difference(
            repertoire, unconstrained_repertoire, selectivity_repertoire
        ).squeeze()
        state_to_information = {state: PyPhiFloat(gid[state]) for state in states}
        max_information = max(state_to_information.values())
        ties = [
            StateSpecification(
                direction=direction,
                purview=purview,
                state=state,
                intrinsic_information=information,
                repertoire=repertoire,
                unconstrained_repertoire=unconstrained_repertoire,
            )
            for state, information in state_to_information.items()
            if information == max_information
        ]
        for tie in ties:
            tie.set_ties(ties)
        return ties[0]

    def fixed_sia(
        subsystem,
        repertoire_distance=None,
        directions=None,
        partition_scheme=None,
        partitions=None,
        system_state=None,
        **kwargs,
    ):
        if system_state is None and subsystem and connectivity.is_strong(
            subsystem.cm, subsystem.node_indices
        ):
            ss = new_big_phi.system_intrinsic_information(
                subsystem, directions=directions
            )
            cause_ties = ss.cause.ties if ss.cause is not None else [None]
            effect_ties = ss.effect.ties if ss.effect is not None else [None]
            if len(cause_ties) * len(effect_ties) > 1:
                parts_list = list(partitions) if partitions is not None else None
                best = None
                for c_tie in cause_ties:
                    for e_tie in effect_ties:
                        cand_ss = SystemStateSpecification(cause=c_tie, effect=e_tie)
                        cand = orig_sia(
                            subsystem,
                            repertoire_distance=repertoire_distance,
                            directions=directions,
                            partition_scheme=partition_scheme,
                            partitions=parts_list,
                            system_state=cand_ss,
                            **kwargs,
                        )
                        if best is None or (float(cand.phi), float(cand.normalized_phi)) > (
                            float(best.phi),
                            float(best.normalized_phi),
                        ):
                            best = cand
                return best
            system_state = ss
        return orig_sia(
            subsystem,
            repertoire_distance=repertoire_distance,
            directions=directions,
            partition_scheme=partition_scheme,
            partitions=partitions,
            system_state=system_state,
            **kwargs,
        )

    pyphi_subsystem.Subsystem.intrinsic_information = fixed_ii
    new_big_phi.sia = fixed_sia
    new_big_phi._sia = fixed_sia
    try:
        yield
    finally:
        pyphi_subsystem.Subsystem.intrinsic_information = orig_ii
        new_big_phi.sia = orig_sia
        new_big_phi._sia = orig__sia


@contextmanager
def patch_spr_04():
    """PYPHI-SPR-04: Fix maximal_complex() default type, PhiStructure inherited
    attributes (node_indices, node_labels), and deterministic tie-breaking.
    """
    orig_inherited = list(new_big_phi.PhiStructure._SIA_INHERITED_ATTRIBUTES)
    orig_mc = new_big_phi.maximal_complex

    new_big_phi.PhiStructure._SIA_INHERITED_ATTRIBUTES = orig_inherited + [
        a for a in ("node_indices", "node_labels") if a not in orig_inherited
    ]

    def fixed_maximal_complex(network, state, **kwargs):
        candidates = list(new_big_phi.irreducible_complexes(network, state, **kwargs))
        if not candidates:
            return new_big_phi.NullSystemIrreducibilityAnalysis(
                node_indices=(),
                node_labels=network.node_labels,
            )
        def _mc_key(s):
            labels = (
                tuple(sorted(s.node_labels.coerce_to_labels(s.node_indices)))
                if s.node_labels is not None and s.node_indices is not None
                else tuple(s.node_indices or ())
            )
            return (
                PyPhiFloat(s.phi),
                len(s.node_indices) if s.node_indices is not None else 0,
                labels,
            )

        return max(candidates, key=_mc_key)

    new_big_phi.maximal_complex = fixed_maximal_complex
    try:
        yield
    finally:
        new_big_phi.PhiStructure._SIA_INHERITED_ATTRIBUTES = orig_inherited
        new_big_phi.maximal_complex = orig_mc


@contextmanager
def patch_spr_05():
    """PYPHI-SPR-05: Fix SIA.to_json() KeyError on _ties, NullSIA._repr_columns()
    append-vs-extend and node_labels=None crashes, and SIA._repr_columns() enum reasons.
    """
    SIA = new_big_phi.SystemIrreducibilityAnalysis
    NullSIA = new_big_phi.NullSystemIrreducibilityAnalysis
    orig_to_json = SIA.to_json
    orig_sia_repr = SIA._repr_columns
    orig_null_repr = NullSIA._repr_columns

    def fixed_to_json(self):
        new_big_phi.warn_about_tie_serialization(
            self.__class__.__name__, serialize=True
        )
        dct = self.__dict__.copy()
        dct.pop("_ties", None)
        return dct

    def fixed_sia_repr(self):
        if self.node_labels is not None:
            subsystem_label = ",".join(
                self.node_labels.coerce_to_labels(self.node_indices)
            )
        elif self.node_indices is not None:
            subsystem_label = ",".join(map(str, self.node_indices))
        else:
            subsystem_label = None
        columns = [
            ("Subsystem", subsystem_label),
            ("Current state", new_big_phi.fmt.state(self.current_state)),
            (f"           {new_big_phi.fmt.SMALL_PHI}_s", self.phi),
            (f"Normalized {new_big_phi.fmt.SMALL_PHI}_s", self.normalized_phi),
        ]
        if self.system_state is not None:
            columns.extend(self.system_state._repr_columns())
        columns.extend([("#(tied MIPs)", len(self.ties) - 1), ("Partition", "")])
        if self.reasons:
            columns.append(
                (
                    "Reasons",
                    ", ".join(
                        r.name if hasattr(r, "name") else str(r) for r in self.reasons
                    ),
                )
            )
        return columns

    def fixed_null_repr(self):
        if self.node_labels is not None and self.node_indices is not None:
            subsystem_label = ",".join(
                self.node_labels.coerce_to_labels(self.node_indices)
            )
        elif self.node_indices is not None:
            subsystem_label = ",".join(map(str, self.node_indices))
        else:
            subsystem_label = None
        columns = [
            ("Subsystem", subsystem_label),
            (f"           {new_big_phi.fmt.BIG_PHI}", self.phi),
        ]
        if self.system_state is not None:
            columns.extend(self.system_state._repr_columns())
        if self.reasons:
            columns.append(
                (
                    "Reasons",
                    ", ".join(
                        r.name if hasattr(r, "name") else str(r) for r in self.reasons
                    ),
                )
            )
        return columns

    SIA.to_json = fixed_to_json
    SIA._repr_columns = fixed_sia_repr
    NullSIA._repr_columns = fixed_null_repr
    try:
        yield
    finally:
        SIA.to_json = orig_to_json
        SIA._repr_columns = orig_sia_repr
        NullSIA._repr_columns = orig_null_repr


@contextmanager
def patch_spr_06():
    """PYPHI-SPR-06: Fix _cut_matrices(n, symmetric=True) transpose symmetry and
    complete_partition((), ()) StopIteration.
    """
    orig_cut_matrices = pyphi_partition._cut_matrices
    orig_complete = pyphi_partition.complete_partition

    def fixed_cut_matrices(n, symmetric=False):
        repeat = n**2 - n
        if symmetric:
            repeat = repeat // 2
        mid = repeat // 2
        rows, cols = np.triu_indices(n, k=1)
        for combination in itertools.islice(product([0, 1], repeat=repeat), 1, None):
            cm = np.zeros([n, n], dtype=int)
            if symmetric:
                cm[rows, cols] = combination
                cm[cols, rows] = combination
            else:
                cm[rows, cols] = combination[:mid]
                cm[np.tril_indices(n, k=-1)] = combination[mid:]
            yield cm

    def fixed_complete_partition(mechanism, purview):
        if not mechanism and not purview:
            return pyphi_partition.CompletePartition(Part((), ()), Part((), ()))
        return orig_complete(mechanism, purview)

    pyphi_partition._cut_matrices = fixed_cut_matrices
    pyphi_partition.complete_partition = fixed_complete_partition
    try:
        yield
    finally:
        pyphi_partition._cut_matrices = orig_cut_matrices
        pyphi_partition.complete_partition = orig_complete


@contextmanager
def patch_spr_07():
    """PYPHI-SPR-07: Forward repertoire_distance & direction in Subsystem.intrinsic_information
    else-branch, and accept **kwargs in Subsystem.distinction().
    """
    Sub = pyphi_subsystem.Subsystem
    orig_ii = Sub.intrinsic_information
    orig_distinction = Sub.distinction

    def fixed_ii(
        self,
        direction,
        mechanism,
        purview,
        repertoire_distance=None,
        states=None,
    ):
        rd = fallback(repertoire_distance, config.REPERTOIRE_DISTANCE_INFORMATION)
        if rd == "GENERALIZED_INTRINSIC_DIFFERENCE":
            return orig_ii(
                self,
                direction,
                mechanism,
                purview,
                repertoire_distance=repertoire_distance,
                states=states,
            )
        if states is None:
            states = utils.all_states(len(purview))
        repertoire = self.repertoire(direction, mechanism, purview)
        unconstrained_repertoire = self.unconstrained_repertoire(direction, purview)
        state_to_information = {
            state: PyPhiFloat(
                metrics.distribution.repertoire_distance(
                    repertoire,
                    unconstrained_repertoire,
                    direction=direction,
                    repertoire_distance=rd,
                    state=state,
                )
            )
            for state in states
        }
        max_information = max(state_to_information.values())
        ties = [
            StateSpecification(
                direction=direction,
                purview=purview,
                state=state,
                intrinsic_information=information,
                repertoire=repertoire,
                unconstrained_repertoire=unconstrained_repertoire,
            )
            for state, information in state_to_information.items()
            if information == max_information
        ]
        for tie in ties:
            tie.set_ties(ties)
        return ties[0]

    def fixed_distinction(self, mechanism, **kwargs):
        maximally_irreducible_cause = self.find_mice(
            Direction.CAUSE, mechanism, **kwargs
        )
        maximally_irreducible_effect = self.find_mice(
            Direction.EFFECT, mechanism, **kwargs
        )
        return pyphi_subsystem.Concept(
            mechanism=mechanism,
            cause=maximally_irreducible_cause,
            effect=maximally_irreducible_effect,
        )

    Sub.intrinsic_information = fixed_ii
    Sub.distinction = fixed_distinction
    try:
        yield
    finally:
        Sub.intrinsic_information = orig_ii
        Sub.distinction = orig_distinction


@contextmanager
def patch_spr_08():
    """PYPHI-SPR-08: Fix distribution.unflatten() swapped args & None guard,
    distribution.independent() float tolerance & 0-D guard, and purview_size(None).
    """
    orig_unflatten = distribution.unflatten
    orig_independent = distribution.independent
    orig_purview_size = distribution.purview_size

    def fixed_unflatten(repertoire, purview, N, big_endian=False):
        if repertoire is None:
            return None
        order = "C" if big_endian else "F"
        return repertoire.reshape(
            distribution.repertoire_shape(range(N), purview), order=order
        )

    def fixed_independent(repertoire):
        if repertoire.ndim == 0:
            return True
        marginals = [
            distribution.marginal(repertoire, i) for i in range(repertoire.ndim)
        ]
        joint = marginals[0]
        for m in marginals[1:]:
            joint = joint * m
        return bool(np.allclose(repertoire, joint, atol=10 ** (-config.PRECISION), rtol=0.0))

    def fixed_purview_size(repertoire):
        p = distribution.purview(repertoire)
        return 0 if p is None else len(p)

    distribution.unflatten = fixed_unflatten
    distribution.independent = fixed_independent
    distribution.purview_size = fixed_purview_size
    try:
        yield
    finally:
        distribution.unflatten = orig_unflatten
        distribution.independent = orig_independent
        distribution.purview_size = orig_purview_size


@contextmanager
def patch_spr_09():
    """PYPHI-SPR-09: Fix RelationFace JSON round-trip, phi-based ordering,
    empty-relata guards on RelationFace & Relation, and AnalyticalRelations.to_json().
    """
    RF = pyphi_relations.RelationFace
    Rel = pyphi_relations.Relation
    AR = pyphi_relations.AnalyticalRelations

    orig_rf_to_json = RF.to_json
    orig_rf_from_json = RF.__dict__["from_json"]
    orig_rf_lt = RF.__dict__["__lt__"]
    orig_rf_le = RF.__dict__.get("__le__")
    orig_rf_gt = RF.__dict__.get("__gt__")
    orig_rf_ge = RF.__dict__.get("__ge__")
    orig_rf_overlap = RF.__dict__["overlap"]
    orig_rf_congruent = RF.__dict__["congruent_overlap"]
    orig_rel_purview = Rel.__dict__["purview"]
    orig_rel_phi = Rel.__dict__["phi"]
    orig_ar_to_json = AR.__dict__.get("to_json")

    def fixed_rf_to_json(self):
        return {"relata": list(self), "phi": self.phi}

    @classmethod
    def fixed_rf_from_json(cls, data):
        return cls(data["relata"], phi=data["phi"])

    def fixed_rf_lt(self, other):
        return self.phi < other.phi

    def fixed_rf_le(self, other):
        return self.phi <= other.phi

    def fixed_rf_gt(self, other):
        return self.phi > other.phi

    def fixed_rf_ge(self, other):
        return self.phi >= other.phi

    @cached_property
    def fixed_rf_overlap(self):
        if len(self) == 0:
            return set()
        return set.intersection(*map(set, self.relata_purviews))

    fixed_rf_overlap.__set_name__(RF, "overlap")

    @cached_property
    def fixed_rf_congruent(self):
        if len(self) == 0:
            return set()
        return set.intersection(*self.relata_units)

    fixed_rf_congruent.__set_name__(RF, "congruent_overlap")

    @cached_property
    def fixed_rel_purview(self):
        if len(self) == 0:
            return set()
        if self.is_self_relation:
            distinction = next(iter(self))
            return distinction.cause.purview_units & distinction.effect.purview_units
        return set.intersection(*(distinction.purview_union for distinction in self))

    fixed_rel_purview.__set_name__(Rel, "purview")

    @cached_property
    def fixed_rel_phi(self):
        if len(self) == 0:
            return PyPhiFloat(0.0)
        return PyPhiFloat(
            len(self.purview) * min(self.distinction_phi_per_unique_purview_unit())
        )

    fixed_rel_phi.__set_name__(Rel, "phi")

    def fixed_ar_to_json(self):
        return {
            "sum_phi": float(self.sum_phi()),
            "num_relations": int(self.num_relations()),
            "distinctions": self.distinctions,
        }

    RF.to_json = fixed_rf_to_json
    RF.from_json = fixed_rf_from_json
    RF.__lt__ = fixed_rf_lt
    RF.__le__ = fixed_rf_le
    RF.__gt__ = fixed_rf_gt
    RF.__ge__ = fixed_rf_ge
    RF.overlap = fixed_rf_overlap
    RF.congruent_overlap = fixed_rf_congruent
    Rel.purview = fixed_rel_purview
    Rel.phi = fixed_rel_phi
    AR.to_json = fixed_ar_to_json
    try:
        yield
    finally:
        RF.to_json = orig_rf_to_json
        RF.from_json = orig_rf_from_json
        RF.__lt__ = orig_rf_lt
        if orig_rf_le is None:
            delattr(RF, "__le__")
        else:
            RF.__le__ = orig_rf_le
        if orig_rf_gt is None:
            delattr(RF, "__gt__")
        else:
            RF.__gt__ = orig_rf_gt
        if orig_rf_ge is None:
            delattr(RF, "__ge__")
        else:
            RF.__ge__ = orig_rf_ge
        RF.overlap = orig_rf_overlap
        RF.congruent_overlap = orig_rf_congruent
        Rel.purview = orig_rel_purview
        Rel.phi = orig_rel_phi
        if orig_ar_to_json is None:
            delattr(AR, "to_json")
        else:
            AR.to_json = orig_ar_to_json


@contextmanager
def patch_spr_10():
    """PYPHI-SPR-10: Fix psq2() & mp2q() len(p)->p.size & 0/0 NaN,
    intrinsic_difference() q==0->0 docstring spec, and _hamming_matrix(N < 0).
    """
    md = metrics.distribution
    orig_hamming = md._hamming_matrix
    orig_psq2 = md.psq2
    orig_mp2q = md.mp2q
    orig_id = md.intrinsic_difference
    orig_store_psq2 = md.measures.store["PSQ2"]
    orig_store_mp2q = md.measures.store["MP2Q"]
    orig_store_id = md.measures.store["ID"]

    def fixed_hamming(N):
        if N < 0:
            raise ValueError(f"N must be non-negative, got {N}")
        return orig_hamming(N)

    def fixed_psq2(p, q):
        p_arr = np.asarray(p, dtype=float)
        q_arr = np.asarray(q, dtype=float)
        fp = (p_arr * (-1.0 * md.entr(p_arr))).sum() / md._LN_OF_2 + (
            p_arr**2 * md.log2(p_arr.size)
        ).sum()
        fq = (q_arr * (-1.0 * md.entr(q_arr))).sum() / md._LN_OF_2 + (
            q_arr**2 * md.log2(q_arr.size)
        ).sum()
        return abs(fp - fq)

    @md.np_suppress()
    def fixed_mp2q(p, q):
        p_arr = np.asarray(p, dtype=float)
        q_arr = np.asarray(q, dtype=float)
        info = md.information_density(p_arr, q_arr)
        terms = np.where(p_arr == 0.0, 0.0, (p_arr / q_arr) * info)
        return float(np.sum(terms) / p_arr.size)

    @md.np_suppress()
    def fixed_id(p, q):
        p_arr = np.asarray(p, dtype=float)
        q_arr = np.asarray(q, dtype=float)
        terms = np.where((p_arr == 0.0) | (q_arr == 0.0), 0.0, p_arr * np.log2(p_arr / q_arr))
        return float(np.max(terms))

    md._hamming_matrix = fixed_hamming
    md.psq2 = fixed_psq2
    md.mp2q = fixed_mp2q
    md.intrinsic_difference = fixed_id
    md.measures.store["PSQ2"] = fixed_psq2
    md.measures.store["MP2Q"] = fixed_mp2q
    md.measures.store["ID"] = fixed_id
    try:
        yield
    finally:
        md._hamming_matrix = orig_hamming
        md.psq2 = orig_psq2
        md.mp2q = orig_mp2q
        md.intrinsic_difference = orig_id
        md.measures.store["PSQ2"] = orig_store_psq2
        md.measures.store["MP2Q"] = orig_store_mp2q
        md.measures.store["ID"] = orig_store_id


@contextmanager
def patch_spr_11():
    """PYPHI-SPR-11: Fix metrics.ces.emd() calling distribution.EMD.compute directly
    instead of _emd(), and fix negative null-concept mass when sum(d2) > sum(d1).
    """
    mces = metrics.ces
    orig__emd = mces._emd
    orig_emd = mces.emd
    orig_store_emd = mces.measures.store["EMD"]

    def fixed__emd(unique_C1, unique_C2):
        distances = np.array(
            [[mces.emd_concept_distance(i, j) for j in unique_C2] for i in unique_C1]
        )
        distances_to_null = np.array(
            [
                mces.emd_concept_distance(c, c.subsystem.null_concept)
                for ces in (unique_C1, unique_C2)
                for c in ces
            ]
        )
        N, M = len(unique_C1), len(unique_C2)
        distance_matrix = np.empty([N + M + 1] * 2)
        distance_matrix[:] = np.max(distances) + 1
        distance_matrix[:N, N:-1] = distances
        distance_matrix[N:-1, :N] = distances.T
        distance_matrix[-1, :-1] = distances_to_null
        distance_matrix[:-1, -1] = distances_to_null.T
        distance_matrix[-1, -1] = 0
        d1 = [c.phi for c in unique_C1] + [0] * M + [0]
        d2 = [0] * N + [c.phi for c in unique_C2] + [0]
        diff = sum(d1) - sum(d2)
        if diff >= 0:
            d2[-1] = diff
        else:
            d1[-1] = -diff
        assert utils.eq(sum(d1), sum(d2))
        return mces.distribution.EMD.compute(
            np.array(d1, dtype=float), np.array(d2, dtype=float), distance_matrix
        )

    def fixed_emd(C1, C2):
        concepts_only_in_C1 = [c1 for c1 in C1 if not any(c1.emd_eq(c2) for c2 in C2)]
        concepts_only_in_C2 = [c2 for c2 in C2 if not any(c2.emd_eq(c1) for c1 in C1)]
        if not concepts_only_in_C1 or not concepts_only_in_C2:
            dist = mces._emd_simple(C1, C2)
        else:
            dist = mces._emd(concepts_only_in_C1, concepts_only_in_C2)
        return round(dist, config.PRECISION)

    mces._emd = fixed__emd
    mces.emd = fixed_emd
    mces.measures.store["EMD"] = fixed_emd
    try:
        yield
    finally:
        mces._emd = orig__emd
        mces.emd = orig_emd
        mces.measures.store["EMD"] = orig_store_emd


PATCH_REGISTRY = {
    "PYPHI-SPR-01": patch_spr_01,
    "PYPHI-SPR-02": patch_spr_02,
    "PYPHI-SPR-03": patch_spr_03,
    "PYPHI-SPR-04": patch_spr_04,
    "PYPHI-SPR-05": patch_spr_05,
    "PYPHI-SPR-06": patch_spr_06,
    "PYPHI-SPR-07": patch_spr_07,
    "PYPHI-SPR-08": patch_spr_08,
    "PYPHI-SPR-09": patch_spr_09,
    "PYPHI-SPR-10": patch_spr_10,
    "PYPHI-SPR-11": patch_spr_11,
}


@contextmanager
def all_patches():
    """Apply all 11 reversible patches simultaneously and tear down cleanly."""
    with ExitStack() as stack:
        for patch_cm in PATCH_REGISTRY.values():
            stack.enter_context(patch_cm())
        yield
