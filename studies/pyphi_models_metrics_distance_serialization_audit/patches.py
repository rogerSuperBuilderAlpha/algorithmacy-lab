"""Reversible in-memory context-manager patches for PyPhi 4.0 defects.

CRITICAL RULE: site-packages/pyphi/ is NEVER modified on disk. Every patch
below mutates only in-memory Python module/class attributes inside a
`contextlib.contextmanager` and restores the exact original object references
in a `finally:` block.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from contextlib import ExitStack, contextmanager
from fractions import Fraction
import numpy as np

import pyphi
from pyphi import conf, distribution, jsonify, new_big_phi, relations, utils, validate
from pyphi.conf import config
from pyphi.direction import Direction
from pyphi.metrics import ces as mces
from pyphi.metrics import distribution as mdist
from pyphi.models import cmp, cuts, fmt, mechanism
from pyphi.models import subsystem as msub
from pyphi.compute import network as cnet
from pyphi.compute import subsystem as csub
from pyphi.parallel import MapReduce


@contextmanager
def _swap_attr(owner, attr: str, replacement):
    had_attr = hasattr(owner, attr)
    orig = getattr(owner, attr) if had_attr else None
    setattr(owner, attr, replacement)
    try:
        yield orig
    finally:
        if had_attr:
            setattr(owner, attr, orig)
        else:
            delattr(owner, attr)


# ---------------------------------------------------------------------------
# PATCH-01: pyphi/compute/subsystem.py (truthy dict parallel bug & CONCEPT_STYLE)
# ---------------------------------------------------------------------------
@contextmanager
def patch_01_compute_subsystem():
    """Fix truthy dict passed as parallel= in _ces/_sia_map_reduce and CONCEPT_STYLE kwargs."""

    def fixed_ces_helper(subsystem, **kwargs):
        pk = conf.parallel_kwargs(config.PARALLEL_CUT_EVALUATION, **kwargs)
        return csub.ces(subsystem, **pk)

    def fixed_sia_map_reduce(cuts_iter, subsystem, unpartitioned_ces, **kwargs):
        pk = conf.parallel_kwargs(config.PARALLEL_CUT_EVALUATION, **kwargs)
        return MapReduce(
            csub.evaluate_cut,
            cuts_iter,
            map_kwargs=dict(
                uncut_subsystem=subsystem,
                unpartitioned_ces=unpartitioned_ces,
            ),
            reduce_func=min,
            reduce_kwargs=dict(default=csub._null_sia(subsystem)),
            shortcircuit_func=utils.is_falsy,
            desc="Evaluating cuts",
            **pk,
        ).run()

    def fixed_concept_style_concept(
        self,
        mechanism_nodes,
        purviews=False,
        cause_purviews=False,
        effect_purviews=False,
        directions=None,
        progress=False,
    ):
        cause = self.cause_system.mic(
            mechanism_nodes, purviews=(cause_purviews or purviews)
        )
        effect = self.effect_system.mie(
            mechanism_nodes, purviews=(effect_purviews or purviews)
        )
        return csub.Concept(mechanism=mechanism_nodes, cause=cause, effect=effect)

    def fixed_sia_concept_style(subsystem, **kwargs):
        unpartitioned_ces = csub._ces(subsystem, **kwargs)
        sia_cause = csub.directional_sia(
            subsystem, Direction.CAUSE, unpartitioned_ces, **kwargs
        )
        sia_effect = csub.directional_sia(
            subsystem, Direction.EFFECT, unpartitioned_ces, **kwargs
        )
        return csub.SystemIrreducibilityAnalysisConceptStyle(sia_cause, sia_effect)

    with ExitStack() as stack:
        stack.enter_context(_swap_attr(csub, "_ces", fixed_ces_helper))
        stack.enter_context(_swap_attr(csub, "_sia_map_reduce", fixed_sia_map_reduce))
        stack.enter_context(
            _swap_attr(csub.ConceptStyleSystem, "concept", fixed_concept_style_concept)
        )
        stack.enter_context(
            _swap_attr(csub, "sia_concept_style", fixed_sia_concept_style)
        )
        yield


# ---------------------------------------------------------------------------
# PATCH-02: pyphi/metrics/ces.py (emd typo + negative null-concept mass)
# ---------------------------------------------------------------------------
@contextmanager
def patch_02_metrics_ces():
    """Fix ces.emd calling distribution.EMD.compute instead of _emd, and _emd mass sign."""

    def fixed_emd_internal(unique_C1, unique_C2):
        distances = np.array(
            [[mces.emd_concept_distance(i, j) for j in unique_C2] for i in unique_C1]
        )
        distances_to_null = np.array(
            [
                mces.emd_concept_distance(c, c.subsystem.null_concept)
                for ces_item in (unique_C1, unique_C2)
                for c in ces_item
            ]
        )
        N, M = len(unique_C1), len(unique_C2)
        distance_matrix = np.empty([N + M + 1] * 2)
        upper = max(float(np.max(distances)), float(np.max(distances_to_null))) + 1.0
        distance_matrix[:] = upper
        distance_matrix[:N, N:-1] = distances
        distance_matrix[N:-1, :N] = distances.T
        distance_matrix[-1, :-1] = distances_to_null
        distance_matrix[:-1, -1] = distances_to_null.T
        distance_matrix[-1, -1] = 0.0
        d1 = [c.phi for c in unique_C1] + [0.0] * M + [0.0]
        d2 = [0.0] * N + [c.phi for c in unique_C2] + [0.0]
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

    def fixed_emd_concept_distance(c1, c2):
        cause_purview = tuple(set(c1.cause.purview + c2.cause.purview))
        effect_purview = tuple(set(c1.effect.purview + c2.effect.purview))
        sub = getattr(c1, "subsystem", None) or getattr(c2, "subsystem", None)
        c1_c = sub.expand_cause_repertoire(c1.cause.repertoire, cause_purview)
        c2_c = sub.expand_cause_repertoire(c2.cause.repertoire, cause_purview)
        c1_e = sub.expand_effect_repertoire(c1.effect.repertoire, effect_purview)
        c2_e = sub.expand_effect_repertoire(c2.effect.repertoire, effect_purview)
        return mces.emd_ground_distance(c1_c, c2_c) + mces.emd_ground_distance(c1_e, c2_e)

    orig_reg = mces.measures.store["EMD"]
    with ExitStack() as stack:
        stack.enter_context(_swap_attr(mces, "emd_concept_distance", fixed_emd_concept_distance))
        stack.enter_context(_swap_attr(mces, "_emd", fixed_emd_internal))
        stack.enter_context(_swap_attr(mces, "emd", fixed_emd))
        mces.measures.store["EMD"] = fixed_emd
        try:
            yield
        finally:
            mces.measures.store["EMD"] = orig_reg


# ---------------------------------------------------------------------------
# PATCH-03: pyphi/distribution.py (unflatten swapped args + independent tolerance/0-d)
# ---------------------------------------------------------------------------
@contextmanager
def patch_03_distribution():
    """Fix distribution.unflatten argument order/None guard and independent() tolerance/0-d."""

    def fixed_unflatten(repertoire, purview, N, big_endian=False):
        if repertoire is None:
            return None
        order = "C" if big_endian else "F"
        repertoire = np.asarray(repertoire)
        return repertoire.reshape(
            distribution.repertoire_shape(range(N), purview), order=order
        )

    def fixed_independent(repertoire):
        repertoire = np.asarray(repertoire)
        if repertoire.ndim == 0:
            return True
        marginals = [
            distribution.marginal(repertoire, i) for i in range(repertoire.ndim)
        ]
        joint = marginals[0]
        for m in marginals[1:]:
            joint = joint * m
        return bool(np.allclose(repertoire, joint, rtol=1e-9, atol=1e-12))

    with ExitStack() as stack:
        stack.enter_context(_swap_attr(distribution, "unflatten", fixed_unflatten))
        stack.enter_context(_swap_attr(distribution, "independent", fixed_independent))
        yield


# ---------------------------------------------------------------------------
# PATCH-04: pyphi/metrics/distribution.py (psq2/mp2q size & shared-0, PMI/APMI/ID, l1 ArrayLike)
# ---------------------------------------------------------------------------
@contextmanager
def patch_04_metrics_distribution():
    """Fix psq2/mp2q n-D size & shared-0 NaN, PMI/APMI +-1.8e308, ID docstring, l1/hamming_emd list."""

    def fixed_l1(p, q) -> float:
        return float(np.abs(np.asarray(p) - np.asarray(q)).sum())

    def fixed_hamming_emd(p, q) -> float:
        p_arr, q_arr = np.asarray(p), np.asarray(q)
        N = p_arr.squeeze().ndim
        return mdist.EMD.compute(
            mdist.flatten(p_arr), mdist.flatten(q_arr), mdist._hamming_matrix(N)
        )

    def fixed_psq2(p, q) -> float:
        p_arr, q_arr = np.asarray(p, dtype=float), np.asarray(q, dtype=float)
        fp = (p_arr * (-1.0 * mdist.entr(p_arr))).sum() / mdist._LN_OF_2 + (
            p_arr**2 * np.log2(p_arr.size)
        ).sum()
        fq = (q_arr * (-1.0 * mdist.entr(q_arr))).sum() / mdist._LN_OF_2 + (
            q_arr**2 * np.log2(q_arr.size)
        ).sum()
        return float(abs(fp - fq))

    def fixed_mp2q(p, q) -> float:
        p_arr, q_arr = np.asarray(p, dtype=float), np.asarray(q, dtype=float)
        with np.errstate(divide="ignore", invalid="ignore"):
            info = mdist.information_density(p_arr, q_arr)
            ratio = np.where((p_arr == 0.0) & (q_arr == 0.0), 0.0, p_arr / q_arr)
            terms = np.where((p_arr == 0.0) & (q_arr == 0.0), 0.0, ratio * info)
        return float(np.sum(terms / p_arr.size))

    def fixed_intrinsic_difference(p, q) -> float:
        p_arr, q_arr = np.asarray(p, dtype=float), np.asarray(q, dtype=float)
        with np.errstate(divide="ignore", invalid="ignore"):
            vals = np.where(
                (p_arr == 0.0) | (q_arr == 0.0),
                0.0,
                p_arr * np.log2(p_arr / q_arr),
            )
        return float(np.max(vals))

    def fixed_pmi_vec(p, q) -> np.ndarray:
        p_arr, q_arr = np.asarray(p, dtype=float), np.asarray(q, dtype=float)
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.where(
                (p_arr == 0.0) | (q_arr == 0.0),
                0.0,
                np.log2(p_arr / q_arr),
            )

    def fixed_apmi(p, q, state) -> float:
        return float(np.abs(fixed_pmi_vec(p, q)).squeeze()[state])

    orig_reg = {
        k: mdist.measures.store[k]
        for k in ("L1", "PSQ2", "MP2Q", "ID", "APMI")
    }
    with ExitStack() as stack:
        stack.enter_context(_swap_attr(mdist, "l1", fixed_l1))
        stack.enter_context(_swap_attr(mdist, "hamming_emd", fixed_hamming_emd))
        stack.enter_context(_swap_attr(mdist, "psq2", fixed_psq2))
        stack.enter_context(_swap_attr(mdist, "mp2q", fixed_mp2q))
        stack.enter_context(
            _swap_attr(mdist, "intrinsic_difference", fixed_intrinsic_difference)
        )
        stack.enter_context(
            _swap_attr(mdist, "pointwise_mutual_information_vector", fixed_pmi_vec)
        )
        stack.enter_context(
            _swap_attr(mdist, "absolute_pointwise_mutual_information", fixed_apmi)
        )
        mdist.measures.store["L1"] = fixed_l1
        mdist.measures.store["PSQ2"] = fixed_psq2
        mdist.measures.store["MP2Q"] = fixed_mp2q
        mdist.measures.store["ID"] = fixed_intrinsic_difference
        mdist.measures.store["APMI"] = fixed_apmi
        try:
            yield
        finally:
            for k, v in orig_reg.items():
                mdist.measures.store[k] = v


# ---------------------------------------------------------------------------
# PATCH-05: pyphi/jsonify.py (missing models, SIA collision, NumPy scalars)
# ---------------------------------------------------------------------------
@contextmanager
def patch_05_jsonify_core():
    """Register missing models, disambiguate SIA 3.0 vs 4.0, and handle all NumPy scalars."""
    orig_loadable = jsonify._loadable_models
    orig_jsonify = jsonify.jsonify
    orig_push = jsonify._push_metadata

    def fixed_loadable_models():
        models = orig_loadable()
        models["SystemPartition"] = cuts.SystemPartition
        models["CompleteSystemPartition"] = cuts.CompleteSystemPartition
        models["CompleteGeneralKCut"] = cuts.CompleteGeneralKCut
        models["CompleteGeneralSetPartition"] = cuts.CompleteGeneralSetPartition
        models["NullPhiStructure"] = new_big_phi.NullPhiStructure
        models["NullSystemIrreducibilityAnalysis"] = (
            new_big_phi.NullSystemIrreducibilityAnalysis
        )
        # Disambiguate IIT 3.0 vs IIT 4.0 SystemIrreducibilityAnalysis via qualified key
        models["pyphi.models.subsystem.SystemIrreducibilityAnalysis"] = (
            msub.SystemIrreducibilityAnalysis
        )
        models["pyphi.new_big_phi.SystemIrreducibilityAnalysis"] = (
            new_big_phi.SystemIrreducibilityAnalysis
        )
        return models

    def fixed_push_metadata(dct, obj):
        cls = obj.__class__
        if cls is msub.SystemIrreducibilityAnalysis:
            class_name = "pyphi.models.subsystem.SystemIrreducibilityAnalysis"
        else:
            class_name = cls.__name__
        dct.update(
            {
                jsonify.CLASS_KEY: class_name,
                jsonify.VERSION_KEY: jsonify.PYPHI_VERSION,
                jsonify.ID_KEY: hash(obj),
            }
        )
        return dct

    def fixed_jsonify(obj):
        if isinstance(obj, np.bool_):
            return bool(obj)
        if isinstance(obj, np.integer):
            return int(obj)
        if isinstance(obj, np.floating):
            return float(obj)
        return orig_jsonify(obj)

    with ExitStack() as stack:
        stack.enter_context(_swap_attr(jsonify, "_loadable_models", fixed_loadable_models))
        stack.enter_context(_swap_attr(jsonify, "_push_metadata", fixed_push_metadata))
        stack.enter_context(_swap_attr(jsonify, "jsonify", fixed_jsonify))
        yield


# ---------------------------------------------------------------------------
# PATCH-06: Model JSON hooks (NullSIA _ties, SIA3 small_phi_time, GeneralKCut ndarray, AnalyticalRelations)
# ---------------------------------------------------------------------------
@contextmanager
def patch_06_model_json_hooks():
    """Fix NullSIA.to_json, SIA3.to_json/from_json, GeneralKCut.from_json, AnalyticalRelations.to_json."""

    def fixed_nbp_sia_to_json(self):
        new_big_phi.warn_about_tie_serialization(
            self.__class__.__name__, serialize=True
        )
        dct = self.__dict__.copy()
        dct.pop("_ties", None)
        return dct

    def fixed_sia3_to_json(self):
        return {attr: getattr(self, attr) for attr in msub._sia_attributes}

    @classmethod
    def fixed_sia3_from_json(cls, dct):
        dct = dict(dct)
        dct.pop("small_phi_time", None)
        return cls(**dct)

    @classmethod
    def fixed_gkc_from_json(cls, data):
        return cls(
            node_indices=data["node_indices"],
            cut_matrix=np.asarray(data["_cut_matrix"], dtype=int),
            node_labels=data["node_labels"],
        )

    @classmethod
    def fixed_null_sia_from_json(cls, dct):
        rem = {k: v for k, v in dct.items() if k not in ("phi", "partition", "cause", "effect")}
        return cls(**rem)

    @classmethod
    def fixed_null_ps_from_json(cls, dct):
        return cls()

    def fixed_analytical_to_json(self):
        return {"distinctions": self.distinctions}

    @classmethod
    def fixed_analytical_from_json(cls, dct):
        return cls(dct["distinctions"])

    with ExitStack() as stack:
        stack.enter_context(
            _swap_attr(
                new_big_phi.SystemIrreducibilityAnalysis,
                "to_json",
                fixed_nbp_sia_to_json,
            )
        )
        stack.enter_context(
            _swap_attr(msub.SystemIrreducibilityAnalysis, "to_json", fixed_sia3_to_json)
        )
        stack.enter_context(
            _swap_attr(
                msub.SystemIrreducibilityAnalysis, "from_json", fixed_sia3_from_json
            )
        )
        stack.enter_context(
            _swap_attr(cuts.GeneralKCut, "from_json", fixed_gkc_from_json)
        )
        stack.enter_context(
            _swap_attr(
                relations.AnalyticalRelations, "to_json", fixed_analytical_to_json
            )
        )
        stack.enter_context(
            _swap_attr(
                new_big_phi.NullSystemIrreducibilityAnalysis,
                "from_json",
                fixed_null_sia_from_json,
            )
        )
        stack.enter_context(
            _swap_attr(
                new_big_phi.NullPhiStructure,
                "from_json",
                fixed_null_ps_from_json,
            )
        )
        stack.enter_context(
            _swap_attr(
                relations.AnalyticalRelations, "from_json", fixed_analytical_from_json
            )
        )
        yield


# ---------------------------------------------------------------------------
# PATCH-07: pyphi/models/cuts.py (SystemPartition eq/hash direction + Cut.format)
# ---------------------------------------------------------------------------
@contextmanager
def patch_07_models_cuts():
    """Fix SystemPartition.__eq__/__hash__ to include direction and Cut.format() to call fmt_cut."""

    @cmp.sametype
    def fixed_sp_eq(self, other):
        return (
            self.direction == other.direction
            and self.from_nodes == other.from_nodes
            and self.to_nodes == other.to_nodes
        )

    def fixed_sp_hash(self):
        return hash((self.direction, self.from_nodes, self.to_nodes))

    def fixed_cut_format(self, node_labels=None):
        return fmt.fmt_cut(self)

    with ExitStack() as stack:
        stack.enter_context(_swap_attr(cuts.SystemPartition, "__eq__", fixed_sp_eq))
        stack.enter_context(_swap_attr(cuts.SystemPartition, "__hash__", fixed_sp_hash))
        stack.enter_context(_swap_attr(cuts.Cut, "format", fixed_cut_format))
        yield


# ---------------------------------------------------------------------------
# PATCH-08: pyphi/models/cmp.py (Orderable <=/>= consistency + numpy_aware_eq dict/set/gen)
# ---------------------------------------------------------------------------
@contextmanager
def patch_08_models_cmp():
    """Fix Orderable.__le__/__ge__ total preorder consistency and numpy_aware_eq dict/set/iter."""

    def fixed_le(self, other):
        if not cmp.general_eq(self, other, self.unorderable_unless_eq):
            raise TypeError(
                "Unorderable: the following attrs must be equal: {}".format(
                    self.unorderable_unless_eq
                )
            )
        return not (other.order_by() < self.order_by())

    def fixed_ge(self, other):
        if not cmp.general_eq(self, other, self.unorderable_unless_eq):
            raise TypeError(
                "Unorderable: the following attrs must be equal: {}".format(
                    self.unorderable_unless_eq
                )
            )
        return not (self.order_by() < other.order_by())

    def fixed_numpy_aware_eq(a, b):
        if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
            return np.array_equal(a, b)
        if isinstance(a, Mapping) and isinstance(b, Mapping):
            if a.keys() != b.keys():
                return False
            return all(fixed_numpy_aware_eq(a[k], b[k]) for k in a)
        if isinstance(a, (set, frozenset)) and isinstance(b, (set, frozenset)):
            return a == b
        if (
            isinstance(a, Iterable)
            and isinstance(b, Iterable)
            and not isinstance(a, (str, bytes))
            and not isinstance(b, (str, bytes))
        ):
            la, lb = list(a), list(b)
            if len(la) != len(lb):
                return False
            return all(fixed_numpy_aware_eq(x, y) for x, y in zip(la, lb))
        return a == b

    with ExitStack() as stack:
        stack.enter_context(_swap_attr(cmp.Orderable, "__le__", fixed_le))
        stack.enter_context(_swap_attr(cmp.Orderable, "__ge__", fixed_ge))
        stack.enter_context(_swap_attr(cmp, "numpy_aware_eq", fixed_numpy_aware_eq))
        yield


# ---------------------------------------------------------------------------
# PATCH-09: Hash-equality contracts (RIA & SIA3) + SIA3.__bool__ negative phi
# ---------------------------------------------------------------------------
@contextmanager
def patch_09_hash_and_bool():
    """Fix RIA/SIA3 __hash__ to satisfy a == b => hash(a) == hash(b), and SIA3.__bool__."""

    def fixed_ria_hash(self):
        return hash(
            (
                round(float(self.phi), config.PRECISION),
                self.direction,
                frozenset(self.mechanism) if self.mechanism is not None else None,
                frozenset(self.purview) if self.purview is not None else None,
                utils.np_hash(self.repertoire),
            )
        )

    def fixed_sia3_hash(self):
        return hash(
            (
                round(float(self.phi), config.PRECISION),
                self.ces,
                self.partitioned_ces,
                self.subsystem,
                self.cut_subsystem,
            )
        )

    def fixed_sia3_bool(self):
        return utils.is_positive(self.phi)

    with ExitStack() as stack:
        stack.enter_context(
            _swap_attr(
                mechanism.RepertoireIrreducibilityAnalysis, "__hash__", fixed_ria_hash
            )
        )
        stack.enter_context(
            _swap_attr(msub.SystemIrreducibilityAnalysis, "__hash__", fixed_sia3_hash)
        )
        stack.enter_context(
            _swap_attr(msub.SystemIrreducibilityAnalysis, "__bool__", fixed_sia3_bool)
        )
        yield


# ---------------------------------------------------------------------------
# PATCH-10: pyphi/models/subsystem.py (CES.__repr__) & pyphi/models/fmt.py (fmt_number, fmt_sia_4)
# ---------------------------------------------------------------------------
@contextmanager
def patch_10_repr_and_fmt():
    """Fix CauseEffectStructure.__repr__, fmt_number(NaN/inf), and fmt_sia_4()."""

    def fixed_ces_repr(self):
        return fmt.make_repr(self, ["concepts"])

    def fixed_fmt_number(p):
        try:
            formatted = format(p, f".{config.PRECISION}f")
        except (ValueError, TypeError):
            return str(p)
        if not config.PRINT_FRACTIONS:
            return formatted
        try:
            fraction = Fraction(p)
        except (ValueError, OverflowError, TypeError):
            return formatted
        nice = fraction.limit_denominator(128)
        return (
            str(nice)
            if (utils.eq(fraction, nice) and nice.denominator in fmt.NICE_DENOMINATORS)
            else formatted
        )

    def fixed_fmt_sia_4(sia, phi_structure=True, title="System irreducibility analysis"):
        lines = [
            (fmt.BIG_PHI, sia.phi),
            ("Normalized " + fmt.BIG_PHI, getattr(sia, "normalized_phi", 0)),
        ]
        body = "\n".join(fmt.align_columns(lines))
        part = sia.partition
        if isinstance(part, (fmt.NullCut, fmt.CompleteSystemPartition)) or not hasattr(
            part, "direction"
        ):
            cut_str = str(part)
        else:
            cut_str = fmt.fmt_cut(part, direction=part.direction, name=False)
        nodes = getattr(sia, "node_indices", None)
        labels_str = fmt.fmt_nodes(nodes, getattr(sia, "node_labels", None)) if nodes is not None else ""
        data = [labels_str, cut_str]
        if getattr(sia, "reasons", None):
            data.append("[trivially reducible]\n" + "\n".join(map(str, sia.reasons)))
        data.append("")
        for line in reversed(data):
            body = fmt.header(str(line), body)
        body = fmt.header(title, body, under_char=fmt.HEADER_BAR_2)
        return fmt.box(fmt.center(body))

    with ExitStack() as stack:
        stack.enter_context(
            _swap_attr(msub.CauseEffectStructure, "__repr__", fixed_ces_repr)
        )
        stack.enter_context(_swap_attr(fmt, "fmt_number", fixed_fmt_number))
        stack.enter_context(_swap_attr(fmt, "fmt_sia_4", fixed_fmt_sia_4))
        yield


# ---------------------------------------------------------------------------
# PATCH-11: pyphi/compute/network.py (total count on causally_significant_nodes)
# ---------------------------------------------------------------------------
@contextmanager
def patch_11_compute_network():
    """Fix total=2**len(causally_significant_nodes)-1 in all_complexes & major_complex."""

    def fixed_all_complexes(network, state, parallel_kwargs=None, **kwargs):
        pk = conf.parallel_kwargs(
            config.PARALLEL_COMPLEX_EVALUATION, **(parallel_kwargs or dict())
        )
        total = 2 ** len(network.causally_significant_nodes) - 1
        return cnet.MapReduce(
            cnet.sia,
            cnet.possible_complexes(network, state, **kwargs),
            total=total,
            map_kwargs=dict(progress=False),
            desc="Evaluating complexes",
            **pk,
        ).run()

    def fixed_major_complex(network, state, parallel_kwargs=None, **kwargs):
        empty_subsystem = cnet.Subsystem(network, state, ())
        default = cnet._null_sia(empty_subsystem)
        pk = conf.parallel_kwargs(
            config.PARALLEL_COMPLEX_EVALUATION, **(parallel_kwargs or dict())
        )
        total = 2 ** len(network.causally_significant_nodes) - 1
        return cnet.MapReduce(
            cnet.sia,
            cnet.possible_complexes(network, state, **kwargs),
            map_kwargs=dict(progress=False),
            reduce_func=max,
            reduce_kwargs=dict(default=default),
            total=total,
            desc="Evaluating complexes",
            **pk,
        ).run()

    with ExitStack() as stack:
        stack.enter_context(_swap_attr(cnet, "all_complexes", fixed_all_complexes))
        stack.enter_context(_swap_attr(cnet, "major_complex", fixed_major_complex))
        yield


ALL_PATCHES = [
    ("PATCH-01", "PYPHI-MMS-01", patch_01_compute_subsystem),
    ("PATCH-02", "PYPHI-MMS-02", patch_02_metrics_ces),
    ("PATCH-03", "PYPHI-MMS-03", patch_03_distribution),
    ("PATCH-04", "PYPHI-MMS-04", patch_04_metrics_distribution),
    ("PATCH-05", "PYPHI-MMS-05", patch_05_jsonify_core),
    ("PATCH-06", "PYPHI-MMS-06", patch_06_model_json_hooks),
    ("PATCH-07", "PYPHI-MMS-07", patch_07_models_cuts),
    ("PATCH-08", "PYPHI-MMS-08", patch_08_models_cmp),
    ("PATCH-09", "PYPHI-MMS-09", patch_09_hash_and_bool),
    ("PATCH-10", "PYPHI-MMS-10", patch_10_repr_and_fmt),
    ("PATCH-11", "PYPHI-MMS-11", patch_11_compute_network),
]


@contextmanager
def all_patches():
    """Apply all 11 reversible in-memory patches together."""
    with ExitStack() as stack:
        for _, _, fn in ALL_PATCHES:
            stack.enter_context(fn())
        yield
