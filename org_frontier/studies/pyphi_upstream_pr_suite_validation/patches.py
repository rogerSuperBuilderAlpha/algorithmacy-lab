"""Strictly in-memory, reversible monkey-patches for PyPhi 4.0 upstream PR validation.

CRITICAL: Never writes to site-packages/pyphi/ on disk. Every patch is applied via
context managers that restore exact original Python object references on exit.
"""

from __future__ import annotations

import contextlib
import hashlib
import itertools
from pathlib import Path
from typing import Any, Dict, Iterable, Iterator, List, Optional, Tuple

import numpy as np
import pyphi
from pyphi import conf, connectivity, exceptions, new_big_phi, parallel, subsystem as subsystem_mod, tpm as tpm_mod, utils, validate
from pyphi.conf import config, fallback
from pyphi.data_structures import PyPhiFloat
from pyphi.direction import Direction
from pyphi.models.subsystem import SystemStateSpecification
from pyphi.partition import system_partitions


def hash_pyphi_site_packages() -> Dict[str, str]:
    """Compute SHA-256 of every .py file under installed site-packages/pyphi."""
    root = Path(pyphi.__file__).resolve().parent
    digests: Dict[str, str] = {}
    for p in sorted(root.rglob("*.py")):
        rel = str(p.relative_to(root))
        digests[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return digests


def compare_digests(before: Dict[str, str], after: Dict[str, str]) -> Dict[str, Any]:
    modified = [k for k in before if k in after and before[k] != after[k]]
    added = [k for k in after if k not in before]
    removed = [k for k in before if k not in after]
    return {
        "n_files_before": len(before),
        "n_files_after": len(after),
        "n_modified": len(modified),
        "n_added": len(added),
        "n_removed": len(removed),
        "intact": (len(modified) == 0 and len(added) == 0 and len(removed) == 0),
        "modified_files": modified,
        "added_files": added,
        "removed_files": removed,
    }


def snapshot_patch_targets() -> Dict[str, Any]:
    """Capture original object identities of every symbol patched by PR-1..PR-6."""
    return {
        "new_big_phi.integration_value": new_big_phi.integration_value,
        "new_big_phi.evaluate_partition": new_big_phi.evaluate_partition,
        "new_big_phi.sia": new_big_phi.sia,
        "new_big_phi._sia": new_big_phi._sia,
        "new_big_phi.maximal_complex": new_big_phi.maximal_complex,
        "has_maximal_complexes": hasattr(new_big_phi, "maximal_complexes"),
        "StateUnreachableError.__reduce__": exceptions.StateUnreachableError.__dict__.get("__reduce__"),
        "tpm.backward_tpm": tpm_mod.backward_tpm,
        "subsystem._backward_tpm": subsystem_mod._backward_tpm,
        "ExplicitTPM.infer_edge": tpm_mod.ExplicitTPM.infer_edge,
        "ExplicitTPM.infer_cm": tpm_mod.ExplicitTPM.infer_cm,
        "parallel.shortcircuit": parallel.shortcircuit,
        "config.PRECISION": int(config.PRECISION),
    }


def verify_restored(before: Dict[str, Any]) -> Dict[str, Any]:
    after = snapshot_patch_targets()
    mismatches = []
    for k, v0 in before.items():
        v1 = after[k]
        if k in ("has_maximal_complexes", "config.PRECISION"):
            if v0 != v1:
                mismatches.append(k)
        else:
            if v0 is not v1:
                mismatches.append(k)
    return {"restored": len(mismatches) == 0, "mismatches": mismatches}


# ---------------------------------------------------------------------------
# PR-1: Hoist subsystem.apply_cut(partition) out of CAUSE/EFFECT loop
# Target: pyphi/new_big_phi/__init__.py:199-250
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_pr1_apply_cut_hoist() -> Iterator[None]:
    orig_iv = new_big_phi.integration_value
    orig_ep = new_big_phi.evaluate_partition

    def integration_value_hoisted(
        direction: Direction,
        subsystem: subsystem_mod.Subsystem,
        partition,
        system_state: SystemStateSpecification,
        repertoire_distance: Optional[str] = None,
        cut_subsystem: Optional[subsystem_mod.Subsystem] = None,
    ):
        repertoire_distance = fallback(repertoire_distance, config.REPERTOIRE_DISTANCE)
        if cut_subsystem is None:
            cut_subsystem = subsystem.apply_cut(partition)
        if repertoire_distance == "GENERALIZED_INTRINSIC_DIFFERENCE":
            partitioned_repertoire = cut_subsystem.forward_repertoire(
                direction,
                subsystem.node_indices,
                subsystem.node_indices,
                system_state[direction].state,
            ).squeeze()[system_state[direction].state]
        else:
            partitioned_repertoire = cut_subsystem.repertoire(
                direction, subsystem.node_indices, subsystem.node_indices
            )
        return subsystem.evaluate_partition(
            direction,
            subsystem.node_indices,
            subsystem.node_indices,
            partition,
            partitioned_repertoire=partitioned_repertoire,
            repertoire_distance=repertoire_distance,
            state=system_state[direction],
        )

    def evaluate_partition_hoisted(
        partition,
        subsystem: subsystem_mod.Subsystem,
        system_state: SystemStateSpecification,
        repertoire_distance: Optional[str] = None,
        directions: Optional[Iterable[Direction]] = None,
    ):
        directions = fallback(directions, Direction.both())
        directions = tuple(directions)
        validate.directions(directions)
        cut_subsystem = subsystem.apply_cut(partition)
        integration = {
            direction: integration_value_hoisted(
                direction,
                subsystem,
                partition,
                system_state,
                repertoire_distance=repertoire_distance,
                cut_subsystem=cut_subsystem,
            )
            for direction in directions
        }
        phi = min(integration[direction].phi for direction in directions)
        norm = new_big_phi.normalization_factor(partition)
        normalized_phi = phi * norm
        return new_big_phi.SystemIrreducibilityAnalysis(
            phi=phi,
            normalized_phi=normalized_phi,
            cause=integration.get(Direction.CAUSE),
            effect=integration.get(Direction.EFFECT),
            partition=partition,
            system_state=system_state,
            current_state=subsystem.proper_state,
            node_indices=subsystem.node_indices,
            node_labels=subsystem.node_labels,
        )

    new_big_phi.integration_value = integration_value_hoisted
    new_big_phi.evaluate_partition = evaluate_partition_hoisted
    try:
        yield
    finally:
        new_big_phi.integration_value = orig_iv
        new_big_phi.evaluate_partition = orig_ep


# ---------------------------------------------------------------------------
# PR-2: StateUnreachableError.__reduce__ for pickle / multiprocessing.Pool
# Target: pyphi/exceptions.py:13-19
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_pr2_state_unreachable_reduce() -> Iterator[None]:
    had_own = "__reduce__" in exceptions.StateUnreachableError.__dict__
    orig_reduce = exceptions.StateUnreachableError.__dict__.get("__reduce__")

    def _reduce(self):
        return (type(self), (self.state,))

    exceptions.StateUnreachableError.__reduce__ = _reduce  # type: ignore[method-assign]
    try:
        yield
    finally:
        if had_own:
            exceptions.StateUnreachableError.__reduce__ = orig_reduce  # type: ignore[method-assign]
        else:
            delattr(exceptions.StateUnreachableError, "__reduce__")


# ---------------------------------------------------------------------------
# PR-3: Guard zero-normalization in backward_tpm when VALIDATE_SUBSYSTEM_STATES=False
# Target: pyphi/subsystem.py:110-113, pyphi/tpm.py:697-699
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_pr3_backward_tpm_guard() -> Iterator[None]:
    orig_tpm_bt = tpm_mod.backward_tpm
    orig_sub_bt = subsystem_mod._backward_tpm

    def backward_tpm_guarded(
        forward_tpm,
        current_state,
        system_indices,
        remove_background: bool = False,
    ):
        all_indices = tuple(range(forward_tpm.number_of_units))
        background_indices = tuple(sorted(set(all_indices) - set(system_indices)))
        if not set(system_indices).issubset(set(all_indices)):
            raise ValueError(
                "system_indices must be a subset of `range(forward_tpm.number_of_units)`"
            )
        pr_current_state = tpm_mod.probability_of_current_state(forward_tpm, current_state)
        pr_current_state_given_only_background = pr_current_state.sum(
            axis=tuple(system_indices), keepdims=True
        )
        normalization = np.sum(pr_current_state)
        if normalization == 0.0:
            if config.VALIDATE_SUBSYSTEM_STATES:
                raise exceptions.StateUnreachableError(current_state)
            # Safe unvalidated fallback: marginalize background uniformly
            if background_indices:
                bt = forward_tpm.mean(axis=background_indices, keepdims=True)
            else:
                bt = np.array(forward_tpm, copy=True)
            if remove_background:
                bt = bt[..., list(system_indices)]
            return tpm_mod.ExplicitTPM(bt)
        backward_tpm = (
            forward_tpm * pr_current_state_given_only_background / normalization
        ).sum(axis=background_indices, keepdims=True)
        if remove_background:
            backward_tpm = backward_tpm[..., list(system_indices)]
        return tpm_mod.ExplicitTPM(backward_tpm)

    tpm_mod.backward_tpm = backward_tpm_guarded
    subsystem_mod._backward_tpm = backward_tpm_guarded
    try:
        yield
    finally:
        tpm_mod.backward_tpm = orig_tpm_bt
        subsystem_mod._backward_tpm = orig_sub_bt


# ---------------------------------------------------------------------------
# PR-4: Tolerance-aware ExplicitTPM.infer_edge / infer_cm(atol=1e-12)
# Target: pyphi/tpm.py:446-488
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_pr4_infer_cm_atol(default_atol: float = 1e-12) -> Iterator[None]:
    orig_infer_edge = tpm_mod.ExplicitTPM.infer_edge
    orig_infer_cm = tpm_mod.ExplicitTPM.infer_cm

    def infer_edge_tol(self, a, b, contexts, atol: float = default_atol):
        def a_in_context(context):
            a_off = context[:a] + (0,) + context[a:]
            a_on = context[:a] + (1,) + context[a:]
            return (a_off, a_on)

        tpm_md = self.to_multidimensional_state_by_node()
        for context in contexts:
            a_off, a_on = a_in_context(context)
            if not np.isclose(tpm_md[a_off][b], tpm_md[a_on][b], atol=atol, rtol=0.0):
                return True
        return False

    def infer_cm_tol(self, atol: float = default_atol):
        tpm_md = self.to_multidimensional_state_by_node()
        network_size = tpm_md.shape[-1]
        all_contexts = tuple(utils.all_states(network_size - 1))
        cm = np.empty((network_size, network_size), dtype=int)
        for a, b in np.ndindex(cm.shape):
            cm[a][b] = self.infer_edge(a, b, all_contexts, atol=atol)
        return cm

    tpm_mod.ExplicitTPM.infer_edge = infer_edge_tol  # type: ignore[method-assign]
    tpm_mod.ExplicitTPM.infer_cm = infer_cm_tol  # type: ignore[method-assign]
    try:
        yield
    finally:
        tpm_mod.ExplicitTPM.infer_edge = orig_infer_edge  # type: ignore[method-assign]
        tpm_mod.ExplicitTPM.infer_cm = orig_infer_cm  # type: ignore[method-assign]


# ---------------------------------------------------------------------------
# PR-5: Clamped early-exit SHORTCIRCUIT_SIA + canonical maximal_complexes()
# Target: pyphi/new_big_phi/__init__.py:345-413, 578-583
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_pr5_clamped_sia_and_canonical_mc() -> Iterator[None]:
    orig_sia = new_big_phi.sia
    orig__sia = new_big_phi._sia
    orig_mc = new_big_phi.maximal_complex
    had_mcs = hasattr(new_big_phi, "maximal_complexes")
    orig_mcs = getattr(new_big_phi, "maximal_complexes", None)

    def sia_clamped(*args, **kwargs):
        res = orig_sia(*args, **kwargs)
        if config.SHORTCIRCUIT_SIA and not utils.is_positive(res.phi):
            res.phi = PyPhiFloat(0.0)
            res.normalized_phi = PyPhiFloat(0.0)
        return res

    def maximal_complexes_canonical(network, state, **kwargs):
        irreducible = list(new_big_phi.irreducible_complexes(network, state, **kwargs))
        if not irreducible:
            return ()
        best_phi = max(c.phi for c in irreducible)
        tied = [c for c in irreducible if c.phi == best_phi]
        tied.sort(key=lambda c: tuple(c.node_indices))
        return tuple(tied)

    def maximal_complex_canonical(network, state, **kwargs):
        tied = maximal_complexes_canonical(network, state, **kwargs)
        if not tied:
            return new_big_phi.NullSystemIrreducibilityAnalysis(
                node_indices=(),
                node_labels=network.node_labels,
            )
        winner = tied[0]
        winner.set_ties(list(tied))
        return winner

    new_big_phi.sia = sia_clamped
    new_big_phi._sia = sia_clamped
    new_big_phi.maximal_complexes = maximal_complexes_canonical  # type: ignore[attr-defined]
    new_big_phi.maximal_complex = maximal_complex_canonical
    try:
        yield
    finally:
        new_big_phi.sia = orig_sia
        new_big_phi._sia = orig__sia
        new_big_phi.maximal_complex = orig_mc
        if had_mcs:
            new_big_phi.maximal_complexes = orig_mcs  # type: ignore[attr-defined]
        elif hasattr(new_big_phi, "maximal_complexes"):
            delattr(new_big_phi, "maximal_complexes")


# ---------------------------------------------------------------------------
# PR-6: Critical Bug Bundle
#   - PYPHI-COL-06: canonical all-ties system_state selection in sia()
#   - PYPHI-SHOCK-03: PRECISION=9 (eliminates q=0.9999 false-positive Phi>0)
#   - PYPHI-ERG-01: guard shortcircuit_func=None in pyphi.parallel.shortcircuit()
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def patch_pr6_critical_bundle(precision: int = 9, resolve_system_state_ties: bool = True) -> Iterator[None]:
    orig_sia = new_big_phi.sia
    orig__sia = new_big_phi._sia
    orig_sc = parallel.shortcircuit
    orig_precision = int(config.PRECISION)

    def shortcircuit_guarded(
        items,
        shortcircuit_func=parallel.false,
        shortcircuit_callback=None,
        shortcircuit_callback_args=None,
    ):
        if shortcircuit_func is None:
            shortcircuit_func = parallel.false
        for result in items:
            yield result
            if shortcircuit_func(result):
                if shortcircuit_callback is not None:
                    shortcircuit_callback(fallback(shortcircuit_callback_args, items))
                return

    def sia_canonical_system_state(
        subsystem: subsystem_mod.Subsystem,
        repertoire_distance: Optional[str] = None,
        directions: Optional[Iterable[Direction]] = None,
        partition_scheme: Optional[str] = None,
        partitions: Optional[Iterable] = None,
        system_state: Optional[SystemStateSpecification] = None,
        **kwargs,
    ):
        # Fast path: opt-in tie resolution disabled, explicit system_state, or degenerate subsystem
        if (not resolve_system_state_ties) or system_state is not None or not subsystem or not connectivity.is_strong(subsystem.cm, subsystem.node_indices):
            return orig_sia(
                subsystem,
                repertoire_distance=repertoire_distance,
                directions=directions,
                partition_scheme=partition_scheme,
                partitions=partitions,
                system_state=system_state,
                **kwargs,
            )
        if len(subsystem.cut_indices) == 1:
            return orig_sia(
                subsystem,
                repertoire_distance=repertoire_distance,
                directions=directions,
                partition_scheme=partition_scheme,
                partitions=partitions,
                system_state=system_state,
                **kwargs,
            )

        base_ss = new_big_phi.system_intrinsic_information(subsystem, directions=directions)
        c_ties = list(base_ss.cause.ties) if base_ss.cause is not None else [None]
        e_ties = list(base_ss.effect.ties) if base_ss.effect is not None else [None]

        # Single untied (cause, effect) pair -> zero overhead path
        if len(c_ties) == 1 and len(e_ties) == 1:
            return orig_sia(
                subsystem,
                repertoire_distance=repertoire_distance,
                directions=directions,
                partition_scheme=partition_scheme,
                partitions=partitions,
                system_state=base_ss,
                **kwargs,
            )

        # Evaluate all tied (cause, effect) specifications and maximize Phi canonically
        candidates = []
        part_list = list(partitions) if partitions is not None else None
        for c_spec, e_spec in itertools.product(c_ties, e_ties):
            ss = SystemStateSpecification(cause=c_spec, effect=e_spec)
            res = orig_sia(
                subsystem,
                repertoire_distance=repertoire_distance,
                directions=directions,
                partition_scheme=partition_scheme,
                partitions=part_list,
                system_state=ss,
                **kwargs,
            )
            candidates.append(res)

        best_phi = max(r.phi for r in candidates)
        best_ties = [r for r in candidates if r.phi == best_phi]
        winner = best_ties[0]
        winner.set_ties(best_ties)
        return winner

    parallel.shortcircuit = shortcircuit_guarded
    new_big_phi.sia = sia_canonical_system_state
    new_big_phi._sia = sia_canonical_system_state
    config.PRECISION = precision
    try:
        yield
    finally:
        parallel.shortcircuit = orig_sc
        new_big_phi.sia = orig_sia
        new_big_phi._sia = orig__sia
        config.PRECISION = orig_precision


@contextlib.contextmanager
def patch_combined_stack(precision: int = 9, infer_cm_atol: float = 1e-12, resolve_system_state_ties: bool = False) -> Iterator[None]:
    """Activate PR-1 + PR-2 + PR-3 + PR-4 + PR-5 + PR-6 simultaneously."""
    with (
        patch_pr1_apply_cut_hoist(),
        patch_pr2_state_unreachable_reduce(),
        patch_pr3_backward_tpm_guard(),
        patch_pr4_infer_cm_atol(default_atol=infer_cm_atol),
        patch_pr5_clamped_sia_and_canonical_mc(),
        patch_pr6_critical_bundle(precision=precision, resolve_system_state_ties=resolve_system_state_ties),
    ):
        yield
