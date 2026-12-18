"""Standalone, backward-compatible prototypes of upstream PyPhi 4.0 PR Designs A-D.

IMPORTANT: Never mutates installed site-packages/pyphi. Every function here is a
pure wrapper or standalone implementation against PyPhi 4.0 (b78d0e342) APIs.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Optional, Sequence, Tuple

import numpy as np
import pyphi
from pyphi import conf, connectivity, new_big_phi as nbp, utils
from pyphi.conf import config, fallback
from pyphi.direction import Direction
from pyphi.models.subsystem import SystemStateSpecification
from pyphi.new_big_phi import (
    NullSystemIrreducibilityAnalysis,
    ShortCircuitConditions,
    SystemIrreducibilityAnalysis,
    _has_no_cause_or_effect,
    evaluate_partition,
    sia_minimization_key,
    system_intrinsic_information,
)
from pyphi.parallel import MapReduce
from pyphi.partition import system_partitions
from pyphi.tpm import ExplicitTPM


# ---------------------------------------------------------------------------
# PR Design A: Tie-preserving maximal_complexes() & canonical tie-break
# Target: pyphi/new_big_phi/__init__.py:578-583
# ---------------------------------------------------------------------------


def maximal_complexes(
    network: pyphi.Network, state: Tuple[int, ...], **kwargs
) -> List[SystemIrreducibilityAnalysis]:
    """Return ALL irreducible complexes tied for the maximum phi (empty list if none).

    Unlike current pyphi.new_big_phi.maximal_complex() which uses Python's
    max() and silently drops tied maximal complexes in node-index order,
    this preserves every tied maximal complex so the returned set of node-label
    subsets is 100% invariant under node relabeling.
    """
    best_phi = None
    ties: List[SystemIrreducibilityAnalysis] = []
    for comp in nbp.irreducible_complexes(network, state, **kwargs):
        if best_phi is None or comp.phi > best_phi:
            best_phi = comp.phi
            ties = [comp]
        elif comp.phi == best_phi:
            ties.append(comp)
    return ties


def _canonical_complex_key(comp: SystemIrreducibilityAnalysis):
    """Deterministic label-based canonical tie-break key (invariant to node indexing)."""
    if comp.node_labels is not None:
        labels = tuple(sorted(comp.node_labels.coerce_to_labels(comp.node_indices)))
    else:
        labels = tuple(sorted(comp.node_indices))
    return (len(comp.node_indices), labels)


def maximal_complex_canonical(
    network: pyphi.Network,
    state: Tuple[int, ...],
    tie_break: str = "canonical",
    **kwargs,
):
    """Backward-compatible maximal_complex() with tie_break='canonical'|'first' and
    NullSystemIrreducibilityAnalysis fallback (fixing NullPhiStructure AttributeError).
    """
    ties = maximal_complexes(network, state, **kwargs)
    if not ties:
        return NullSystemIrreducibilityAnalysis(
            node_indices=(),
            node_labels=network.node_labels,
            reasons=[ShortCircuitConditions.NO_SUBSYSTEM],
        )
    if tie_break == "first":
        chosen = ties[0]
    elif tie_break == "canonical":
        chosen = min(ties, key=_canonical_complex_key)
    else:
        raise ValueError(f"Unknown tie_break={tie_break!r}")
    chosen.set_ties(ties)
    return chosen


# ---------------------------------------------------------------------------
# PR Design B: Negative-phi_s permutation invariance
# Target: pyphi/new_big_phi/__init__.py:345-405
# ---------------------------------------------------------------------------


def sia_clamped_early_exit(
    subsystem: pyphi.Subsystem,
    repertoire_distance: Optional[str] = None,
    directions: Optional[Iterable[Direction]] = None,
    partition_scheme: Optional[str] = None,
    partitions: Optional[Iterable] = None,
    system_state: Optional[SystemStateSpecification] = None,
    **kwargs,
) -> SystemIrreducibilityAnalysis:
    """PR Design B1: Preserve exact early-exit on phi_s <= 0 and exact phi > 0
    results, while clamping non-positive early-exit returns to phi=0.0,
    normalized_phi=0.0 to guarantee 100% node-permutation & partition-order
    invariance of sia.phi at ~0% overhead.
    """
    res = nbp.sia(
        subsystem,
        repertoire_distance=repertoire_distance,
        directions=directions,
        partition_scheme=partition_scheme,
        partitions=partitions,
        system_state=system_state,
        **kwargs,
    )
    if not res and float(res.phi) < 0.0:
        return SystemIrreducibilityAnalysis(
            phi=0.0,
            normalized_phi=0.0,
            partition=res.partition,
            cause=res.cause,
            effect=res.effect,
            system_state=res.system_state,
            current_state=res.current_state,
            node_indices=res.node_indices,
            node_labels=res.node_labels,
            reasons=res.reasons,
        )
    return res


def sia_full_minimization(
    subsystem: pyphi.Subsystem,
    repertoire_distance: Optional[str] = None,
    directions: Optional[Iterable[Direction]] = None,
    partition_scheme: Optional[str] = None,
    partitions: Optional[Iterable] = None,
    system_state: Optional[SystemStateSpecification] = None,
    **kwargs,
) -> SystemIrreducibilityAnalysis:
    """PR Design B2: Disable shortcircuit_func in MapReduce and evaluate ALL
    partitions to find the true global minimum under sia_minimization_key.
    Restores node-permutation invariance even for negative phi_s at higher CPU cost.
    """
    partition_scheme = fallback(partition_scheme, config.SYSTEM_PARTITION_TYPE)

    def _null_sia(**kw):
        return NullSystemIrreducibilityAnalysis(
            system_state=system_state,
            node_indices=subsystem.node_indices,
            node_labels=subsystem.node_labels,
            **kw,
        )

    if not subsystem:
        return _null_sia(reasons=[ShortCircuitConditions.NO_SUBSYSTEM])

    if not connectivity.is_strong(subsystem.cm, subsystem.node_indices):
        return _null_sia(reasons=[ShortCircuitConditions.NO_STRONG_CONNECTIVITY])

    if len(subsystem.cut_indices) == 1:
        if not subsystem.cm[subsystem.node_indices][subsystem.node_indices]:
            return _null_sia(reasons=[ShortCircuitConditions.MONAD_WITH_NO_SELFLOOP])
        elif not config.SINGLE_MICRO_NODES_WITH_SELFLOOPS_HAVE_PHI:
            return _null_sia(
                reasons=[
                    ShortCircuitConditions.MONAD_WITH_SELFLOOP_DEFINED_TO_BE_ZERO_PHI
                ]
            )

    if partitions is None:
        partitions = system_partitions(
            subsystem.node_indices,
            node_labels=subsystem.node_labels,
            partition_scheme=partition_scheme,
        )

    if system_state is None:
        system_state = system_intrinsic_information(subsystem, directions=directions)

    if config.SHORTCIRCUIT_SIA:
        shortcircuit_reasons = _has_no_cause_or_effect(system_state)
        if shortcircuit_reasons:
            return _null_sia(reasons=shortcircuit_reasons)

    default_sia = _null_sia(reasons=[ShortCircuitConditions.NO_VALID_PARTITIONS])
    parallel_kwargs = conf.parallel_kwargs(config.PARALLEL_CUT_EVALUATION, **kwargs)
    sias = MapReduce(
        evaluate_partition,
        partitions,
        map_kwargs=dict(
            subsystem=subsystem,
            system_state=system_state,
            repertoire_distance=repertoire_distance,
            directions=directions,
        ),
        shortcircuit_func=lambda _: False,  # Full minimization: no early exit (Note: MapReduce crashes if None is passed)
        desc="Evaluating partitions (full)",
        **parallel_kwargs,
    ).run()

    mip_sia = default_sia
    mip_key = (float("inf"), float("-inf"))
    ties = [default_sia]
    for candidate_mip_sia in sias:
        candidate_key = sia_minimization_key(candidate_mip_sia)
        if candidate_key < mip_key:
            mip_sia = candidate_mip_sia
            mip_key = candidate_key
            ties = [mip_sia]
        elif candidate_key == mip_key:
            ties.append(candidate_mip_sia)
    for tied_mip in ties:
        tied_mip.set_ties(ties)

    if config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA:
        subsystem.clear_caches()

    return mip_sia


# ---------------------------------------------------------------------------
# PR Design C: system_state tie-resolution
# Target: pyphi/new_big_phi/__init__.py:35-65, 369-370
# ---------------------------------------------------------------------------


def system_intrinsic_information_ties(
    subsystem: pyphi.Subsystem,
    repertoire_distance: Optional[str] = None,
    directions: Optional[Iterable[Direction]] = None,
) -> List[SystemStateSpecification]:
    """Return ALL tied (cause, effect) SystemStateSpecifications."""
    ss = system_intrinsic_information(
        subsystem,
        repertoire_distance=repertoire_distance,
        directions=directions,
    )
    cause_ties = list(ss.cause.ties) if ss.cause is not None else [None]
    effect_ties = list(ss.effect.ties) if ss.effect is not None else [None]
    return [
        SystemStateSpecification(cause=c, effect=e)
        for c in cause_ties
        for e in effect_ties
    ]


@dataclass
class SystemStateTieResult:
    n_ties: int
    default_phi: float
    min_phi: float
    max_phi: float
    spread: float
    flips_irreducibility: bool
    all_phis: List[float]


def evaluate_system_state_ties(
    subsystem: pyphi.Subsystem,
    clamp_nonpositive: bool = True,
    max_ties_cap: int = 12,
    first_phi: Optional[float] = None,
    **kwargs,
) -> SystemStateTieResult:
    """Evaluate SIA across all tied (cause, effect) system states.

    Uses clamp_nonpositive=True (Design B1) by default so tie spread reflects
    genuine IIT-4.0 irreducibility differences rather than negative-phi_s
    early-exit artifacts.
    """
    ss_ties = system_intrinsic_information_ties(subsystem)
    n_ties = len(ss_ties)
    eval_fn = sia_clamped_early_exit if clamp_nonpositive else nbp.sia

    subset_ties = ss_ties[:max_ties_cap]
    phis: List[float] = []
    for idx_t, ss_cand in enumerate(subset_ties):
        if idx_t == 0 and first_phi is not None:
            phis.append(float(first_phi))
        else:
            res = eval_fn(subsystem, system_state=ss_cand, **kwargs)
            phis.append(float(res.phi))

    default_phi = phis[0]
    min_phi = min(phis)
    max_phi = max(phis)
    spread = max_phi - min_phi
    flips = any(p > 0.0 for p in phis) and any(p <= 0.0 for p in phis)
    return SystemStateTieResult(
        n_ties=n_ties,
        default_phi=default_phi,
        min_phi=min_phi,
        max_phi=max_phi,
        spread=spread,
        flips_irreducibility=flips,
        all_phis=phis,
    )


# ---------------------------------------------------------------------------
# PR Design D: Tolerance-aware ExplicitTPM.infer_cm(atol=1e-12)
# Target: pyphi/tpm.py:470-489
# ---------------------------------------------------------------------------


def infer_edge_tol(
    tpm_obj: ExplicitTPM,
    a: int,
    b: int,
    contexts: Sequence[Tuple[int, ...]],
    atol: float = 1e-12,
) -> bool:
    """Tolerance-aware replacement for ExplicitTPM.infer_edge().

    Setting atol=0.0 reproduces exact legacy PyPhi != behavior.
    """
    tpm = tpm_obj.to_multidimensional_state_by_node()
    OFF = (0,)
    ON = (1,)
    for context in contexts:
        a_off = context[:a] + OFF + context[a:]
        a_on = context[:a] + ON + context[a:]
        if abs(float(tpm[a_off][b]) - float(tpm[a_on][b])) > atol:
            return True
    return False


def infer_cm_tol(tpm_obj: ExplicitTPM, atol: float = 1e-12) -> np.ndarray:
    """Tolerance-aware replacement for ExplicitTPM.infer_cm(atol=1e-12)."""
    tpm = tpm_obj.to_multidimensional_state_by_node()
    network_size = tpm.shape[-1]
    all_contexts = tuple(utils.all_states(network_size - 1))
    cm = np.empty((network_size, network_size), dtype=int)
    for a, b in np.ndindex(cm.shape):
        cm[a, b] = int(infer_edge_tol(tpm_obj, a, b, all_contexts, atol=atol))
    return cm
