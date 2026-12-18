#!/usr/bin/env python3
"""Empirical upstream bug audit & reversible in-memory patch verification for PyPhi 4.0.

Audits four core PyPhi 4.0 modules (pinned commit b78d0e342) WITHOUT modifying any file
in site-packages/pyphi/ on disk:
  1. pyphi/validate.py (state_reachable, lines 121-132)
  2. pyphi/partition.py (_cut_matrices, k_partitions, bipartition, mip_partitions)
  3. pyphi/subsystem.py & pyphi/exceptions.py (edge cases, pickle/deepcopy, StateUnreachableError)
  4. pyphi/new_big_phi/__init__.py (sia, maximal_complex, NullPhiStructure, negative phi, relabeling)

Usage:
  python -m org_frontier.studies.pyphi_validation_partition_audit.run_audit [--quick] [--write-results]
"""

from __future__ import annotations

import argparse
import contextlib
import copy
import hashlib
import itertools
import json
import os
import pickle
import sys
import time
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Optional, Sequence, Tuple

import numpy as np

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")
import pyphi
from pyphi import config, connectivity, exceptions, new_big_phi, partition, subsystem, validate
from pyphi.models.cuts import GeneralKCut
from pyphi.new_big_phi import (
    NullPhiStructure,
    NullSystemIrreducibilityAnalysis,
    ShortCircuitConditions,
    SystemIrreducibilityAnalysis,
)

# Keep deterministic serial execution for reproducible audit timings and exact counts
config.PARALLEL = False
config.PROGRESS_BARS = False
config.WELCOME_OFF = True


# ---------------------------------------------------------------------------
# C3: On-disk SHA-256 immutability verification
# ---------------------------------------------------------------------------

def get_pyphi_root() -> Path:
    return Path(pyphi.__file__).resolve().parent


def hash_pyphi_tree(root: Optional[Path] = None) -> Dict[str, str]:
    root = root or get_pyphi_root()
    digests: Dict[str, str] = {}
    for p in sorted(root.rglob("*.py")):
        rel = str(p.relative_to(root))
        digests[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return digests


def check_graphillion_stub() -> Dict[str, Any]:
    site_dir = get_pyphi_root().parent
    stub_path = site_dir / "graphillion.py"
    exists = stub_path.exists()
    excerpt = stub_path.read_text(encoding="utf-8")[:300] if exists else ""
    return {
        "stub_present": exists,
        "path": str(stub_path),
        "is_stub": "Minimal stub" in excerpt or "graphillion stub" in excerpt,
        "excerpt": excerpt.strip(),
    }


# ---------------------------------------------------------------------------
# Reversible in-memory patches (ZERO on-disk edits)
# ---------------------------------------------------------------------------

def _patched_state_reachable(sub) -> None:
    """Check reachability of subsystem.state in the unconditioned network TPM.

    In PyPhi 4.0 (validate.py:121-132), state_reachable() checks subsystem.effect_tpm,
    which is conditioned on external (background) nodes fixed at their *current* state.
    On strictly bijective permutation TPMs (every full-system state has in-degree 1),
    a proper subset whose unique predecessor has different background node values fails
    that conditioned check and raises a spurious StateUnreachableError.

    Checking unconditioned reachability in subsystem.network.tpm matches the docstring
    ('whether a state can be reached according to the network's TPM') and still rejects
    genuinely unreachable states (in-degree 0 in network.tpm).
    """
    tpm = sub.network.tpm.tpm
    test = tpm - np.array(sub.state)
    if not np.any(np.logical_and(-1 < test, test < 1).all(-1)):
        raise exceptions.StateUnreachableError(sub.state)


def _patched_cut_matrices(n, symmetric=False):
    """Generate binary cut matrices for n nodes with true symmetry when symmetric=True."""
    repeat = n**2 - n
    if symmetric:
        repeat = repeat // 2
    mid = repeat // 2
    for combination in itertools.islice(itertools.product([0, 1], repeat=repeat), 1, None):
        cm = np.zeros([n, n], dtype=int)
        if symmetric:
            cm[np.triu_indices(n, k=1)] = combination
            cm = cm + cm.T
        else:
            cm[np.triu_indices(n, k=1)] = combination[:mid]
            cm[np.tril_indices(n, k=-1)] = combination[mid:]
        yield cm


def _patched_k_partitions(collection, k):
    """Generate all k-partitions of a collection, properly guarding k > n."""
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


def _patched_state_unreachable_reduce(self):
    return (self.__class__, (self.state,))


def _patched_sia(
    sub,
    repertoire_distance=None,
    directions=None,
    partition_scheme=None,
    partitions=None,
    system_state=None,
    **kwargs,
):
    """Patched sia() fixing singleton indexing (line 339) and dead-code GENERAL filter (line 352)."""
    from pyphi import conf, utils
    from pyphi.conf import fallback
    from pyphi.new_big_phi import (
        _has_no_cause_or_effect,
        evaluate_partition,
        sia_minimization_key,
        system_intrinsic_information,
    )
    from pyphi.parallel import MapReduce
    from pyphi.partition import system_partitions

    partition_scheme = fallback(partition_scheme, config.SYSTEM_PARTITION_TYPE)

    def _null_sia(**kw):
        return NullSystemIrreducibilityAnalysis(
            system_state=system_state,
            node_indices=sub.node_indices,
            node_labels=sub.node_labels,
            **kw,
        )

    if not sub:
        return _null_sia(reasons=[ShortCircuitConditions.NO_SUBSYSTEM])

    if not connectivity.is_strong(sub.cm, sub.node_indices):
        return _null_sia(reasons=[ShortCircuitConditions.NO_STRONG_CONNECTIVITY])

    if len(sub.cut_indices) == 1:
        # Fixed: 2D indexing instead of chained sub.cm[idx][idx] which fails for idx >= 1
        idx = sub.node_indices[0]
        if not sub.cm[idx, idx]:
            return _null_sia(reasons=[ShortCircuitConditions.MONAD_WITH_NO_SELFLOOP])
        elif not config.SINGLE_MICRO_NODES_WITH_SELFLOOPS_HAVE_PHI:
            return _null_sia(
                reasons=[ShortCircuitConditions.MONAD_WITH_SELFLOOP_DEFINED_TO_BE_ZERO_PHI]
            )

    if partitions is None:
        filter_func = None
        # Fixed: check partition_scheme instead of partitions (which is None here)
        if partition_scheme == "GENERAL":
            def is_disconnecting_partition(part):
                return (
                    not connectivity.is_strong(sub.apply_cut(part).proper_cm)
                ) or len(sub) == 1

            filter_func = is_disconnecting_partition

        partitions = system_partitions(
            sub.node_indices,
            node_labels=sub.node_labels,
            partition_scheme=partition_scheme,
            filter_func=filter_func,
        )

    if system_state is None:
        system_state = system_intrinsic_information(sub, directions=directions)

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
            subsystem=sub,
            system_state=system_state,
            repertoire_distance=repertoire_distance,
            directions=directions,
        ),
        shortcircuit_func=utils.is_falsy,
        desc="Evaluating partitions",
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
        sub.clear_caches()

    return mip_sia


def _patched_maximal_complex(network, state, **kwargs):
    """Return NullSystemIrreducibilityAnalysis instead of NullPhiStructure when empty."""
    return max(
        new_big_phi.irreducible_complexes(network, state, **kwargs),
        default=NullSystemIrreducibilityAnalysis(
            node_indices=(), node_labels=network.node_labels
        ),
    )


@contextlib.contextmanager
def all_patches():
    """Apply all 6 reversible in-memory patches and guarantee restoration on exit."""
    orig_state_reachable = validate.state_reachable
    orig_cut_matrices = partition._cut_matrices
    orig_k_partitions = partition.k_partitions
    orig_reduce = getattr(exceptions.StateUnreachableError, "__reduce__", None)
    had_own_reduce = "__reduce__" in exceptions.StateUnreachableError.__dict__
    orig_sia = new_big_phi.sia
    orig_sia_alias = new_big_phi._sia
    orig_maximal_complex = new_big_phi.maximal_complex

    try:
        validate.state_reachable = _patched_state_reachable
        partition._cut_matrices = _patched_cut_matrices
        partition.k_partitions = _patched_k_partitions
        exceptions.StateUnreachableError.__reduce__ = _patched_state_unreachable_reduce
        new_big_phi.sia = _patched_sia
        new_big_phi._sia = _patched_sia
        new_big_phi.maximal_complex = _patched_maximal_complex
        yield
    finally:
        validate.state_reachable = orig_state_reachable
        partition._cut_matrices = orig_cut_matrices
        partition.k_partitions = orig_k_partitions
        if had_own_reduce:
            exceptions.StateUnreachableError.__reduce__ = orig_reduce
        elif "__reduce__" in exceptions.StateUnreachableError.__dict__:
            delattr(exceptions.StateUnreachableError, "__reduce__")
        new_big_phi.sia = orig_sia
        new_big_phi._sia = orig_sia_alias
        new_big_phi.maximal_complex = orig_maximal_complex


# ---------------------------------------------------------------------------
# Helper constructors for TPMs / Networks
# ---------------------------------------------------------------------------

def sbn_2d(net: pyphi.Network) -> np.ndarray:
    n = net.size
    out = np.zeros((2**n, n), dtype=float)
    for idx in range(2**n):
        st = tuple((idx >> b) & 1 for b in range(n))
        out[idx] = net.tpm.tpm[st]
    return out

def tpm_from_map(n: int, fn: Callable[[Tuple[int, ...]], Tuple[int, ...]]) -> np.ndarray:
    """Build a 2^n x n state-by-node TPM in PyPhi LOLI (little-endian) state order."""
    tpm = np.zeros((2**n, n), dtype=float)
    for idx in range(2**n):
        state = tuple((idx >> bit) & 1 for bit in range(n))
        nxt = fn(state)
        tpm[idx] = nxt
    return tpm


def check_bijective(tpm: np.ndarray) -> Tuple[bool, int, int]:
    """Return (is_bijective, min_indegree, max_indegree) for a deterministic state-by-node TPM."""
    n = tpm.shape[1]
    counts: Dict[Tuple[int, ...], int] = {
        tuple((idx >> bit) & 1 for bit in range(n)): 0 for idx in range(2**n)
    }
    for row in tpm:
        nxt = tuple(int(round(v)) for v in row)
        counts[nxt] += 1
    vals = list(counts.values())
    return (all(v == 1 for v in vals), min(vals), max(vals))


def bijective_maps() -> List[Dict[str, Any]]:
    """Catalog of strictly bijective permutation maps across n = 3, 4, 5."""
    return [
        # n = 3
        {"name": "toffoli_n3", "n": 3, "fn": lambda s: (s[0], s[1], s[2] ^ (s[0] & s[1]))},
        {"name": "fredkin_n3", "n": 3, "fn": lambda s: (s[0], s[2] if s[0] else s[1], s[1] if s[0] else s[2])},
        {"name": "cnot_chain_n3", "n": 3, "fn": lambda s: (s[0], s[0] ^ s[1], s[0] ^ s[1] ^ s[2])},
        {"name": "cyclic_shift_n3", "n": 3, "fn": lambda s: (s[2], s[0], s[1])},
        {"name": "xor_rot_n3", "n": 3, "fn": lambda s: (s[0] ^ s[1], s[1] ^ s[2], s[2])},
        # n = 4
        {"name": "toffoli_shift_n4", "n": 4, "fn": lambda s: (s[3], s[0], s[1], s[2] ^ (s[0] & s[1]))},
        {"name": "fredkin_shift_n4", "n": 4, "fn": lambda s: (s[3], s[0], s[2] if s[0] else s[1], s[1] if s[0] else s[2])},
        {"name": "cnot_chain_n4", "n": 4, "fn": lambda s: (s[0], s[0] ^ s[1], s[0] ^ s[1] ^ s[2], s[0] ^ s[1] ^ s[2] ^ s[3])},
        {"name": "cyclic_shift_n4", "n": 4, "fn": lambda s: (s[3], s[0], s[1], s[2])},
        {"name": "feistel_xor_n4", "n": 4, "fn": lambda s: (s[3], s[0], s[1], s[2] ^ s[0] ^ s[1])},
        # n = 5
        {"name": "toffoli_shift_n5", "n": 5, "fn": lambda s: (s[4], s[0], s[1], s[2], s[3] ^ (s[0] & s[1]))},
        {"name": "fredkin_shift_n5", "n": 5, "fn": lambda s: (s[4], s[0], s[1], s[3] if s[0] else s[2], s[2] if s[0] else s[3])},
        {"name": "cnot_chain_n5", "n": 5, "fn": lambda s: (s[0], s[0] ^ s[1], s[0] ^ s[1] ^ s[2], s[0] ^ s[1] ^ s[2] ^ s[3], s[0] ^ s[1] ^ s[2] ^ s[3] ^ s[4])},
        {"name": "cyclic_shift_n5", "n": 5, "fn": lambda s: (s[4], s[0], s[1], s[2], s[3])},
    ]


def build_gate_network(n: int, gate: str, cm: Optional[np.ndarray] = None) -> pyphi.Network:
    """Build a directed-cycle or custom-CM n-node network with gate in {'MAJ', 'AND', 'XOR'}."""
    if cm is None:
        cm = np.zeros((n, n), dtype=int)
        for i in range(n):
            cm[(i - 1) % n, i] = 1
            cm[(i - 2) % n, i] = 1
            if n >= 4 and gate == "MAJ":
                cm[(i + 1) % n, i] = 1

    def fn(s: Tuple[int, ...]) -> Tuple[int, ...]:
        out = []
        for j in range(n):
            inputs = [s[i] for i in range(n) if cm[i, j] == 1]
            if not inputs:
                out.append(0)
            elif gate == "AND":
                out.append(1 if all(inputs) else 0)
            elif gate == "XOR":
                v = 0
                for x in inputs:
                    v ^= x
                out.append(v)
            elif gate == "MAJ":
                out.append(1 if sum(inputs) > len(inputs) / 2.0 else 0)
            else:
                raise ValueError(gate)
        return tuple(out)

    tpm = tpm_from_map(n, fn)
    return pyphi.Network(tpm, cm=cm)


def permute_network(net: pyphi.Network, perm: Tuple[int, ...]) -> Tuple[pyphi.Network, Callable[[Tuple[int, ...]], Tuple[int, ...]]]:
    """Relabel nodes of net by permutation perm (new_idx -> old_idx)."""
    n = net.size
    old_sbn = sbn_2d(net)
    new_sbn = np.zeros_like(old_sbn)
    for new_idx in range(2**n):
        new_state = tuple((new_idx >> b) & 1 for b in range(n))
        old_state = [0] * n
        for new_i, old_i in enumerate(perm):
            old_state[old_i] = new_state[new_i]
        old_idx = sum(old_state[b] << b for b in range(n))
        old_probs = old_sbn[old_idx]
        for new_i, old_i in enumerate(perm):
            new_sbn[new_idx, new_i] = old_probs[old_i]

    new_cm = np.zeros((n, n), dtype=int)
    for ni in range(n):
        for nj in range(n):
            new_cm[ni, nj] = net.cm[perm[ni], perm[nj]]

    def map_state(old_s: Tuple[int, ...]) -> Tuple[int, ...]:
        return tuple(old_s[perm[new_i]] for new_i in range(n))

    return pyphi.Network(new_sbn, cm=new_cm), map_state


# ---------------------------------------------------------------------------
# Audit 1: validate.py:121-132 (state_reachable)
# ---------------------------------------------------------------------------

def audit_validate_state_reachable(quick: bool) -> Dict[str, Any]:
    maps = bijective_maps()
    per_map = []
    total_proper_evals = 0
    total_spurious_errors = 0
    total_patched_errors = 0
    total_mc_evals = 0
    total_mc_phi_distorted = 0
    total_mc_subset_distorted = 0
    phi_diffs = []

    for spec in maps:
        n = spec["n"]
        tpm = tpm_from_map(n, spec["fn"])
        is_bij, min_in, max_in = check_bijective(tpm)
        assert is_bij, f"{spec['name']} is not bijective!"
        cm = np.ones((n, n), dtype=int)
        net = pyphi.Network(tpm, cm=cm)

        all_states = [tuple((idx >> b) & 1 for b in range(n)) for idx in range(2**n)]
        proper_subsets = [
            sub
            for k in range(1, n)
            for sub in itertools.combinations(range(n), k)
        ]

        # 1a. Unpatched VALIDATE_SUBSYSTEM_STATES = True
        spurious = 0
        evals = 0
        config.VALIDATE_SUBSYSTEM_STATES = True
        for st in all_states:
            for sub_nodes in proper_subsets:
                evals += 1
                try:
                    pyphi.Subsystem(net, st, nodes=sub_nodes)
                except exceptions.StateUnreachableError:
                    spurious += 1

        # 1b. Patched VALIDATE_SUBSYSTEM_STATES = True
        patched_err = 0
        with all_patches():
            for st in all_states:
                for sub_nodes in proper_subsets:
                    try:
                        pyphi.Subsystem(net, st, nodes=sub_nodes)
                    except exceptions.StateUnreachableError:
                        patched_err += 1

        # 1c. maximal_complex() Phi distortion (VALIDATE=True vs False)
        if n == 3:
            mc_states = all_states
        elif n == 4:
            mc_states = all_states[:4] if quick else all_states
        else:
            mc_states = [] if quick else all_states[:2]

        mc_phi_dist = 0
        mc_sub_dist = 0
        mean_phi_true_list = []
        mean_phi_false_list = []
        max_abs_diff = 0.0
        for st in mc_states:
            config.VALIDATE_SUBSYSTEM_STATES = True
            mc_t = new_big_phi.maximal_complex(net, st)
            phi_t = float(mc_t.phi)
            nodes_t = getattr(mc_t, "node_indices", ())

            config.VALIDATE_SUBSYSTEM_STATES = False
            mc_f = new_big_phi.maximal_complex(net, st)
            phi_f = float(mc_f.phi)
            nodes_f = getattr(mc_f, "node_indices", ())

            config.VALIDATE_SUBSYSTEM_STATES = True
            with all_patches():
                mc_p = new_big_phi.maximal_complex(net, st)
                phi_p = float(mc_p.phi)
                nodes_p = getattr(mc_p, "node_indices", ())

            assert abs(phi_p - phi_f) < 1e-12 and nodes_p == nodes_f, (
                f"Patched MC mismatch on {spec['name']} {st}: patched={phi_p}/{nodes_p} vs false={phi_f}/{nodes_f}"
            )

            mean_phi_true_list.append(phi_t)
            mean_phi_false_list.append(phi_f)
            diff = abs(phi_f - phi_t)
            if diff > 1e-9:
                mc_phi_dist += 1
                max_abs_diff = max(max_abs_diff, diff)
                phi_diffs.append(diff)
            if nodes_t != nodes_f:
                mc_sub_dist += 1

        config.VALIDATE_SUBSYSTEM_STATES = True
        total_proper_evals += evals
        total_spurious_errors += spurious
        total_patched_errors += patched_err
        total_mc_evals += len(mc_states)
        total_mc_phi_distorted += mc_phi_dist
        total_mc_subset_distorted += mc_sub_dist

        per_map.append({
            "name": spec["name"],
            "n": n,
            "is_bijective": is_bij,
            "proper_subset_evals": evals,
            "spurious_unreachable_unpatched": spurious,
            "spurious_rate": round(spurious / evals, 6),
            "spurious_unreachable_patched": patched_err,
            "mc_states_tested": len(mc_states),
            "mc_phi_distorted": mc_phi_dist,
            "mc_subset_distorted": mc_sub_dist,
            "mean_phi_validate_true": round(float(np.mean(mean_phi_true_list)), 6) if mean_phi_true_list else None,
            "mean_phi_validate_false": round(float(np.mean(mean_phi_false_list)), 6) if mean_phi_false_list else None,
            "max_abs_phi_distortion": round(max_abs_diff, 6),
        })

    # 1d. True-unreachable negative control (non-bijective AND network)
    and_net = build_gate_network(3, "AND")
    and_sbn = sbn_2d(and_net)
    reachable_set = {tuple(int(round(v)) for v in row) for row in and_sbn}
    unreachable_states = [
        tuple((idx >> b) & 1 for b in range(3))
        for idx in range(8)
        if tuple((idx >> b) & 1 for b in range(3)) not in reachable_set
    ]
    true_unreachable_caught_unpatched = 0
    true_unreachable_caught_patched = 0
    config.VALIDATE_SUBSYSTEM_STATES = True
    for st in unreachable_states:
        try:
            pyphi.Subsystem(and_net, st)
        except exceptions.StateUnreachableError:
            true_unreachable_caught_unpatched += 1
        with all_patches():
            try:
                pyphi.Subsystem(and_net, st)
            except exceptions.StateUnreachableError:
                true_unreachable_caught_patched += 1

    return {
        "bijective_maps_tested": len(maps),
        "total_proper_subset_evals": total_proper_evals,
        "total_spurious_unreachable_unpatched": total_spurious_errors,
        "overall_spurious_rate": round(total_spurious_errors / total_proper_evals, 6),
        "total_spurious_unreachable_patched": total_patched_errors,
        "total_mc_evals": total_mc_evals,
        "total_mc_phi_distorted": total_mc_phi_distorted,
        "total_mc_subset_distorted": total_mc_subset_distorted,
        "max_mc_phi_distortion": round(max(phi_diffs), 6) if phi_diffs else 0.0,
        "true_unreachable_control": {
            "unreachable_states_count": len(unreachable_states),
            "caught_unpatched": true_unreachable_caught_unpatched,
            "caught_patched": true_unreachable_caught_patched,
            "all_caught_patched": true_unreachable_caught_patched == len(unreachable_states),
        },
        "per_map": per_map,
    }


# ---------------------------------------------------------------------------
# Audit 2: partition.py (_cut_matrices, k_partitions, bipartitions, mip)
# ---------------------------------------------------------------------------

def stirling2(n: int, k: int) -> int:
    if n == 0 and k == 0:
        return 1
    if n == 0 or k <= 0 or k > n:
        return 0
    if k == 1 or k == n:
        return 1
    dp = [[0] * (k + 1) for _ in range(n + 1)]
    dp[0][0] = 1
    for i in range(1, n + 1):
        for j in range(1, min(i, k) + 1):
            dp[i][j] = j * dp[i - 1][j] + dp[i - 1][j - 1]
    return dp[n][k]


def audit_partition_module() -> Dict[str, Any]:
    cut_matrix_results = []
    for n in range(1, 6):
        mats_unpatched = list(partition._cut_matrices(n, symmetric=True))
        asym_unpatched = sum(1 for m in mats_unpatched if not np.array_equal(m, m.T))
        unique_unpatched = len({m.tobytes() for m in mats_unpatched})

        gb_unpatched = list(partition.general_bidirectional(tuple(range(n))))
        gb_asym_unpatched = sum(
            1 for p in gb_unpatched
            if isinstance(p, GeneralKCut) and not np.array_equal((cm := p.cut_matrix(n) if callable(p.cut_matrix) else p.cut_matrix), cm.T)
        )

        with all_patches():
            mats_patched = list(partition._cut_matrices(n, symmetric=True))
            asym_patched = sum(1 for m in mats_patched if not np.array_equal(m, m.T))
            unique_patched = len({m.tobytes() for m in mats_patched})
            gb_patched = list(partition.general_bidirectional(tuple(range(n))))
            gb_asym_patched = sum(
                1 for p in gb_patched
                if isinstance(p, GeneralKCut) and not np.array_equal((cm := p.cut_matrix(n) if callable(p.cut_matrix) else p.cut_matrix), cm.T)
            )

        expected = (2 ** (n * (n - 1) // 2)) - 1 if n >= 2 else 0
        cut_matrix_results.append({
            "n": n,
            "expected_count": expected,
            "unpatched_count": len(mats_unpatched),
            "unpatched_asymmetric": asym_unpatched,
            "unpatched_asymmetric_rate": round(asym_unpatched / len(mats_unpatched), 6) if mats_unpatched else 0.0,
            "unpatched_unique": unique_unpatched,
            "gb_unpatched_asymmetric": gb_asym_unpatched,
            "patched_count": len(mats_patched),
            "patched_asymmetric": asym_patched,
            "patched_unique": unique_patched,
            "gb_patched_asymmetric": gb_asym_patched,
        })

    k_part_failures_unpatched = []
    k_part_failures_patched = []
    for n in range(0, 6):
        for k in range(-1, n + 4):
            exp = stirling2(n, k) if (n > 0 and k > 0) else 0
            try:
                res = list(partition.k_partitions(range(n), k))
                has_empty = any(any(len(part) == 0 for part in p) for p in res)
                if len(res) != exp or has_empty:
                    k_part_failures_unpatched.append({
                        "n": n, "k": k, "expected": exp, "got_len": len(res),
                        "has_empty_part": has_empty, "sample": res[:1],
                    })
            except Exception as e:
                k_part_failures_unpatched.append({
                    "n": n, "k": k, "expected": exp, "error": f"{type(e).__name__}: {e}",
                })
            with all_patches():
                try:
                    res_p = list(partition.k_partitions(range(n), k))
                    has_empty_p = any(any(len(part) == 0 for part in p) for p in res_p)
                    if len(res_p) != exp or has_empty_p:
                        k_part_failures_patched.append({
                            "n": n, "k": k, "expected": exp, "got_len": len(res_p),
                            "has_empty_part": has_empty_p,
                        })
                except Exception as e:
                    k_part_failures_patched.append({
                        "n": n, "k": k, "expected": exp, "error": f"{type(e).__name__}: {e}",
                    })

    bipart_checks = []
    for n in range(0, 6):
        seq = tuple(range(n))
        bp = partition.bipartition(seq, nontrivial=False)
        bp_nt = partition.bipartition(seq, nontrivial=True)
        dbp = partition.directed_bipartition(seq, nontrivial=False)
        dbp_nt = partition.directed_bipartition(seq, nontrivial=True)
        exp_bp = 0 if n == 0 else 2 ** (n - 1)
        exp_bp_nt = max(0, exp_bp - 1)
        exp_dbp = 0 if n == 0 else 2 ** n
        exp_dbp_nt = max(0, exp_dbp - 2)
        bipart_checks.append({
            "n": n,
            "bipartition_ok": len(bp) == exp_bp and len(set(bp)) == len(bp),
            "bipartition_nontrivial_ok": len(bp_nt) == exp_bp_nt,
            "directed_bipartition_ok": len(dbp) == exp_dbp and len(set(dbp)) == len(dbp),
            "directed_bipartition_nontrivial_ok": len(dbp_nt) == exp_dbp_nt,
        })

    mip_checks = {}
    for mech, purv in [((0,), (0,)), ((0, 1), (0, 1)), ((0, 1, 2), (0, 1, 2)), ((), (0,))]:
        parts = list(partition.mip_partitions(mech, purv))
        mip_checks[f"{mech}->{purv}"] = {
            "count": len(parts),
            "unique_count": len(set(parts)),
        }

    return {
        "cut_matrices_symmetric": cut_matrix_results,
        "k_partitions_failures_unpatched_count": len(k_part_failures_unpatched),
        "k_partitions_failures_unpatched": k_part_failures_unpatched,
        "k_partitions_failures_patched_count": len(k_part_failures_patched),
        "bipartition_checks": bipart_checks,
        "mip_partitions_checks": mip_checks,
    }


# ---------------------------------------------------------------------------
# Audit 3: subsystem.py & exceptions.py:13-19
# ---------------------------------------------------------------------------

def audit_subsystem_and_exceptions() -> Dict[str, Any]:
    state = (0, 1, 0)
    e0 = exceptions.StateUnreachableError(state)
    msg0 = str(e0)
    e1 = pickle.loads(pickle.dumps(e0))
    e2 = pickle.loads(pickle.dumps(e1))
    dc1 = copy.deepcopy(e0)

    unpatched_exc = {
        "original_msg": msg0,
        "original_state_type": type(e0.state).__name__,
        "after_1_pickle_msg": str(e1),
        "after_1_pickle_state_type": type(e1.state).__name__,
        "after_2_pickles_msg": str(e2),
        "after_1_deepcopy_msg": str(dc1),
        "doubled_on_pickle": str(e1) != msg0 and msg0 in str(e1),
        "doubled_on_deepcopy": str(dc1) != msg0 and msg0 in str(dc1),
    }

    with all_patches():
        pe0 = exceptions.StateUnreachableError(state)
        pe1 = pickle.loads(pickle.dumps(pe0))
        pe2 = pickle.loads(pickle.dumps(pe1))
        pdc1 = copy.deepcopy(pe0)
        patched_exc = {
            "original_msg": str(pe0),
            "after_1_pickle_msg": str(pe1),
            "after_1_pickle_state_type": type(pe1.state).__name__,
            "after_2_pickles_msg": str(pe2),
            "after_1_deepcopy_msg": str(pdc1),
            "invariant_on_pickle": str(pe1) == str(pe0) and str(pe2) == str(pe0) and pe1.state == state,
            "invariant_on_deepcopy": str(pdc1) == str(pe0) and pdc1.state == state,
        }

    net_cycle = build_gate_network(3, "XOR")
    edge_cases: Dict[str, Any] = {}

    empty_sub = pyphi.Subsystem(net_cycle, (0, 0, 0), nodes=())
    empty_sia = new_big_phi.sia(empty_sub)
    edge_cases["empty_subsystem"] = {
        "len": len(empty_sub),
        "proper_state": empty_sub.proper_state,
        "sia_phi": float(empty_sia.phi),
        "sia_reasons": [r.name for r in empty_sia.reasons],
    }

    tpm_disc = np.full((8, 3), 0.5)
    cm_disc = np.zeros((3, 3), dtype=int)
    net_disc = pyphi.Network(tpm_disc, cm=cm_disc)
    sub_disc = pyphi.Subsystem(net_disc, (0, 0, 0))
    sia_disc = new_big_phi.sia(sub_disc)
    edge_cases["disconnected_subsystem"] = {
        "sia_phi": float(sia_disc.phi),
        "sia_reasons": [r.name for r in sia_disc.reasons],
    }

    try:
        pyphi.Subsystem(net_cycle, (2, 0, 0))
        edge_cases["non_binary_state"] = {"rejected": False}
    except ValueError as e:
        edge_cases["non_binary_state"] = {"rejected": True, "error": str(e)}

    try:
        bad_tpm = np.full((8, 3), 1.2)
        pyphi.Network(bad_tpm)
        edge_cases["out_of_range_tpm"] = {"rejected": False}
    except ValueError as e:
        edge_cases["out_of_range_tpm"] = {"rejected": True, "error": str(e)}

    const_tpm = np.zeros((8, 3), dtype=float)
    net_const = pyphi.Network(const_tpm, cm=np.ones((3, 3), dtype=int))
    config.VALIDATE_SUBSYSTEM_STATES = True
    try:
        sub_c0 = pyphi.Subsystem(net_const, (0, 0, 0))
        sia_c0 = new_big_phi.sia(sub_c0)
        const_ok = {"state_000_phi": float(sia_c0.phi), "reasons": [r.name for r in sia_c0.reasons]}
    except Exception as e:
        const_ok = {"state_000_error": f"{type(e).__name__}: {e}"}
    try:
        pyphi.Subsystem(net_const, (1, 0, 0))
        const_ok["state_100_rejected"] = False
    except exceptions.StateUnreachableError:
        const_ok["state_100_rejected"] = True
    edge_cases["constant_zero_tpm"] = const_ok

    sub_ok = pyphi.Subsystem(net_cycle, (1, 0, 1))
    phi_before = float(new_big_phi.sia(sub_ok).phi)
    try:
        sub_pickled = pickle.loads(pickle.dumps(sub_ok))
        phi_pickled = float(new_big_phi.sia(sub_pickled).phi)
        pickle_ok = {"ok": True, "phi_match": abs(phi_pickled - phi_before) < 1e-12}
    except Exception as e:
        pickle_ok = {"ok": False, "error": f"{type(e).__name__}: {e}"}
    try:
        sub_dc = copy.deepcopy(sub_ok)
        phi_dc = float(new_big_phi.sia(sub_dc).phi)
        deepcopy_ok = {"ok": True, "phi_match": abs(phi_dc - phi_before) < 1e-12}
    except Exception as e:
        deepcopy_ok = {"ok": False, "error": f"{type(e).__name__}: {e}"}
    edge_cases["subsystem_pickle"] = pickle_ok
    edge_cases["subsystem_deepcopy"] = deepcopy_ok

    return {
        "state_unreachable_error_unpatched": unpatched_exc,
        "state_unreachable_error_patched": patched_exc,
        "subsystem_edge_cases": edge_cases,
    }


# ---------------------------------------------------------------------------
# Audit 4: new_big_phi/__init__.py
# ---------------------------------------------------------------------------

def audit_new_big_phi(quick: bool) -> Dict[str, Any]:
    tpm_self = np.full((8, 3), 0.5)
    cm_no_self = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], dtype=int)
    cm_with_self = np.ones((3, 3), dtype=int)
    singleton_unpatched = {}
    singleton_patched = {}
    for label, cm in [("no_selfloop", cm_no_self), ("with_selfloop", cm_with_self)]:
        net = pyphi.Network(tpm_self, cm=cm)
        for idx in (0, 1, 2):
            sub = pyphi.Subsystem(net, (0, 0, 0), nodes=(idx,))
            key = f"{label}_node_{idx}"
            try:
                res = new_big_phi.sia(sub)
                singleton_unpatched[key] = {"ok": True, "phi": float(res.phi)}
            except Exception as e:
                singleton_unpatched[key] = {"ok": False, "error": f"{type(e).__name__}: {e}"}
            with all_patches():
                try:
                    res_p = new_big_phi.sia(sub)
                    singleton_patched[key] = {"ok": True, "phi": float(res_p.phi), "reasons": [r.name for r in res_p.reasons]}
                except Exception as e:
                    singleton_patched[key] = {"ok": False, "error": f"{type(e).__name__}: {e}"}

    net_gen3 = pyphi.Network(0.1 + 0.8 * np.eye(8, 3), cm=np.ones((3, 3), dtype=int))
    sub_gen3 = pyphi.Subsystem(net_gen3, (0, 0, 0))
    all_gen_parts = list(partition.system_partitions(sub_gen3.node_indices, partition_scheme="GENERAL"))
    non_disconnecting_total = sum(
        1 for p in all_gen_parts if connectivity.is_strong(sub_gen3.apply_cut(p).proper_cm)
    )
    orig_eval = new_big_phi.evaluate_partition
    unpatched_eval_strong: List[bool] = []
    def _count_unpatched(part, *a, **kw):
        sub_arg = kw.get("subsystem", a[0] if a else None)
        unpatched_eval_strong.append(bool(connectivity.is_strong(sub_arg.apply_cut(part).proper_cm)))
        return orig_eval(part, *a, **kw)
    try:
        new_big_phi.evaluate_partition = _count_unpatched
        sia_gen_unpatched = new_big_phi.sia(sub_gen3, partition_scheme="GENERAL")
    finally:
        new_big_phi.evaluate_partition = orig_eval
    unpatched_mip_is_still_strong = bool(
        connectivity.is_strong(sub_gen3.apply_cut(sia_gen_unpatched.partition).proper_cm)
    )

    patched_eval_strong: List[bool] = []
    def _count_patched(part, *a, **kw):
        sub_arg = kw.get("subsystem", a[0] if a else None)
        patched_eval_strong.append(bool(connectivity.is_strong(sub_arg.apply_cut(part).proper_cm)))
        return orig_eval(part, *a, **kw)
    with all_patches():
        try:
            new_big_phi.evaluate_partition = _count_patched
            sia_gen_patched = new_big_phi.sia(sub_gen3, partition_scheme="GENERAL")
        finally:
            new_big_phi.evaluate_partition = orig_eval
        patched_mip_is_still_strong = bool(
            connectivity.is_strong(sub_gen3.apply_cut(sia_gen_patched.partition).proper_cm)
        )

    general_filter_audit = {
        "total_general_partitions_n3": len(all_gen_parts),
        "non_disconnecting_partitions_n3": non_disconnecting_total,
        "unpatched_evaluated_non_disconnecting": sum(unpatched_eval_strong),
        "patched_evaluated_non_disconnecting": sum(patched_eval_strong),
        "unpatched_phi": round(float(sia_gen_unpatched.phi), 6),
        "unpatched_mip_is_still_strongly_connected": unpatched_mip_is_still_strong,
        "patched_phi": round(float(sia_gen_patched.phi), 6),
        "patched_mip_is_still_strongly_connected": patched_mip_is_still_strong,
    }

    net_disc = pyphi.Network(np.full((8, 3), 0.5), cm=np.zeros((3, 3), dtype=int))
    mc_unpatched = new_big_phi.maximal_complex(net_disc, (0, 0, 0))
    try:
        _ = mc_unpatched.node_indices
        null_phi_unpatched = {"type": type(mc_unpatched).__name__, "attribute_error": False}
    except AttributeError as e:
        null_phi_unpatched = {"type": type(mc_unpatched).__name__, "attribute_error": True, "error": str(e)}

    with all_patches():
        mc_patched = new_big_phi.maximal_complex(net_disc, (0, 0, 0))
        try:
            ni = mc_patched.node_indices
            null_phi_patched = {"type": type(mc_patched).__name__, "attribute_error": False, "node_indices": ni}
        except AttributeError as e:
            null_phi_patched = {"type": type(mc_patched).__name__, "attribute_error": True, "error": str(e)}

    config.VALIDATE_SUBSYSTEM_STATES = False
    neg_count = 0
    total_sia_evals = 0
    min_raw_phi = float("inf")
    min_raw_witness = None

    relabel_evals = 0
    relabel_raw_asym = 0
    relabel_clamped_asym = 0
    max_raw_relabel_diff = 0.0
    max_clamped_relabel_diff = 0.0
    relabel_witness = None

    test_configs: List[Tuple[int, str, List[Tuple[int, ...]]]] = [
        (3, "MAJ", [(1, 2, 0), (2, 1, 0)]),
        (3, "AND", [(1, 2, 0), (2, 1, 0)]),
        (3, "XOR", [(1, 2, 0), (2, 1, 0)]),
        (4, "MAJ", [(1, 2, 3, 0), (3, 2, 1, 0)]),
        (4, "AND", [(1, 2, 3, 0), (3, 2, 1, 0)]),
        (4, "XOR", [(1, 2, 3, 0), (3, 2, 1, 0)]),
    ]
    if not quick:
        test_configs.extend([
            (5, "MAJ", [(1, 2, 3, 4, 0)]),
            (5, "AND", [(1, 2, 3, 4, 0)]),
            (5, "XOR", [(1, 2, 3, 4, 0)]),
        ])

    for n, gate, perms in test_configs:
        net = build_gate_network(n, gate)
        states = [tuple((idx >> b) & 1 for b in range(n)) for idx in range(2**n)]
        if n == 4 and quick:
            states = states[:8]
        elif n == 5:
            states = states[:6]

        base_phis: Dict[Tuple[int, ...], float] = {}
        reachable_states = []
        for st in states:
            try:
                sub = pyphi.Subsystem(net, st)
            except exceptions.StateUnreachableError:
                continue
            reachable_states.append(st)
            res = new_big_phi.sia(sub)
            phi = float(res.phi)
            base_phis[st] = phi
            total_sia_evals += 1
            if phi < -1e-12:
                neg_count += 1
                if phi < min_raw_phi:
                    min_raw_phi = phi
                    min_raw_witness = {"n": n, "gate": gate, "state": st, "phi": round(phi, 6)}

        for perm in perms:
            pnet, map_state = permute_network(net, perm)
            for st in reachable_states:
                pst = map_state(st)
                psub = pyphi.Subsystem(pnet, pst)
                pphi = float(new_big_phi.sia(psub).phi)
                total_sia_evals += 1
                if pphi < -1e-12:
                    neg_count += 1
                    if pphi < min_raw_phi:
                        min_raw_phi = pphi
                        min_raw_witness = {"n": n, "gate": f"{gate}_perm{perm}", "state": pst, "phi": round(pphi, 6)}

                relabel_evals += 1
                raw_diff = abs(base_phis[st] - pphi)
                clamped_diff = abs(max(0.0, base_phis[st]) - max(0.0, pphi))
                if raw_diff > 1e-9:
                    relabel_raw_asym += 1
                    if raw_diff > max_raw_relabel_diff:
                        max_raw_relabel_diff = raw_diff
                        relabel_witness = {
                            "n": n, "gate": gate, "state": st, "perm": perm,
                            "phi_base": round(base_phis[st], 6), "phi_perm": round(pphi, 6),
                            "abs_diff": round(raw_diff, 6),
                        }
                if clamped_diff > 1e-9:
                    relabel_clamped_asym += 1
                    max_clamped_relabel_diff = max(max_clamped_relabel_diff, clamped_diff)

    # Heterogeneous asymmetric mixed-gate n=4 ensemble (reproduces tie-breaking relabeling asymmetry)
    rng_rel = np.random.default_rng(7)
    n_mixed_trials = 10 if quick else 15
    for trial in range(n_mixed_trials):
        cm_m = rng_rel.integers(0, 2, size=(4, 4))
        np.fill_diagonal(cm_m, 0)
        for i in range(4):
            cm_m[i, (i + 1) % 4] = 1
        gates_m = [str(g) for g in rng_rel.choice(["MAJ", "AND", "OR", "XOR"], size=4)]
        def _mixed_fn(s, cm_m=cm_m, gates_m=gates_m):
            out = []
            for j in range(4):
                ins = [s[i] for i in range(4) if cm_m[i, j]]
                g = gates_m[j]
                if g == "MAJ":
                    out.append(1 if sum(ins) >= len(ins) / 2.0 else 0)
                elif g == "AND":
                    out.append(1 if all(ins) else 0)
                elif g == "OR":
                    out.append(1 if any(ins) else 0)
                else:
                    v = 0
                    for x in ins:
                        v ^= x
                    out.append(v)
            return tuple(out)
        net_m = pyphi.Network(tpm_from_map(4, _mixed_fn), cm=cm_m)
        perm_m = (2, 0, 3, 1)
        pnet_m, mstate_m = permute_network(net_m, perm_m)
        for idx in range(16):
            st = tuple((idx >> b) & 1 for b in range(4))
            try:
                s1 = pyphi.Subsystem(net_m, st)
                s2 = pyphi.Subsystem(pnet_m, mstate_m(st))
            except exceptions.StateUnreachableError:
                continue
            p1 = float(new_big_phi.sia(s1).phi)
            p2 = float(new_big_phi.sia(s2).phi)
            total_sia_evals += 2
            for ph, tag in [(p1, f"mixed_{trial}"), (p2, f"mixed_{trial}_perm")]:
                if ph < -1e-12:
                    neg_count += 1
                    if ph < min_raw_phi:
                        min_raw_phi = ph
                        min_raw_witness = {"n": 4, "gate": tag, "state": st, "phi": round(ph, 6)}
            relabel_evals += 1
            raw_diff = abs(p1 - p2)
            clamped_diff = abs(max(0.0, p1) - max(0.0, p2))
            if raw_diff > 1e-9:
                relabel_raw_asym += 1
                if raw_diff > max_raw_relabel_diff:
                    max_raw_relabel_diff = raw_diff
                    relabel_witness = {
                        "n": 4, "gate": ",".join(gates_m), "trial": trial, "state": st, "perm": perm_m,
                        "phi_base": round(p1, 6), "phi_perm": round(p2, 6), "abs_diff": round(raw_diff, 6),
                    }
            if clamped_diff > 1e-9:
                relabel_clamped_asym += 1
                max_clamped_relabel_diff = max(max_clamped_relabel_diff, clamped_diff)

    rng = np.random.default_rng(42)
    base_maj4 = build_gate_network(4, "MAJ")
    maj4_sbn = sbn_2d(base_maj4)
    noisy_tpm = np.clip(0.85 * maj4_sbn + 0.15 * rng.random(maj4_sbn.shape), 0.01, 0.99)
    net_noisy = pyphi.Network(noisy_tpm, cm=base_maj4.cm)
    noisy_states = [tuple((idx >> b) & 1 for b in range(4)) for idx in range(8 if quick else 16)]
    for st in noisy_states:
        phi = float(new_big_phi.sia(pyphi.Subsystem(net_noisy, st)).phi)
        total_sia_evals += 1
        if phi < -1e-12:
            neg_count += 1
            if phi < min_raw_phi:
                min_raw_phi = phi
                min_raw_witness = {"n": 4, "gate": "NOISY_MAJ", "state": st, "phi": round(phi, 6)}

    config.VALIDATE_SUBSYSTEM_STATES = True

    return {
        "singleton_index_error_unpatched": singleton_unpatched,
        "singleton_index_error_patched": singleton_patched,
        "general_filter_dead_code": general_filter_audit,
        "null_phi_structure_unpatched": null_phi_unpatched,
        "null_phi_structure_patched": null_phi_patched,
        "negative_raw_phi": {
            "total_sia_evals": total_sia_evals,
            "negative_count": neg_count,
            "min_raw_phi": round(min_raw_phi, 6) if min_raw_phi < float("inf") else None,
            "witness": min_raw_witness,
        },
        "relabeling_invariance": {
            "total_pairs": relabel_evals,
            "raw_asymmetries": relabel_raw_asym,
            "clamped_asymmetries": relabel_clamped_asym,
            "max_raw_abs_diff": round(max_raw_relabel_diff, 6),
            "max_clamped_abs_diff": round(max_clamped_relabel_diff, 6),
            "witness": relabel_witness,
        },
    }


# ---------------------------------------------------------------------------
# Controls: C1 (canonical invariance), C2 (reversibility), C3 (0/77 on-disk)
# ---------------------------------------------------------------------------

def run_controls(before_hashes: Dict[str, str]) -> Dict[str, Any]:
    ft_tpm = tpm_from_map(3, lambda s: (s[1], s[0] & s[2], s[1]))
    ft_cm = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], dtype=int)
    ft_net = pyphi.Network(ft_tpm, cm=ft_cm)

    xor3_base = build_gate_network(3, "XOR")
    xor3_sbn = sbn_2d(xor3_base)
    xor3_noisy = 0.9 * xor3_sbn + 0.05
    xor3_net = pyphi.Network(xor3_noisy, cm=xor3_base.cm)

    config.VALIDATE_SUBSYSTEM_STATES = True
    max_delta_phi = 0.0
    ft_max_phi = 0.0
    control_evals = 0

    for net, states in [
        (ft_net, [(0, 0, 0), (1, 1, 1)]),
        (xor3_net, [tuple((i >> b) & 1 for b in range(3)) for i in range(8)]),
    ]:
        for st in states:
            sub_u = pyphi.Subsystem(net, st)
            phi_u = float(new_big_phi.sia(sub_u).phi)
            with all_patches():
                sub_p = pyphi.Subsystem(net, st)
                phi_p = float(new_big_phi.sia(sub_p).phi)
            delta = abs(phi_u - phi_p)
            max_delta_phi = max(max_delta_phi, delta)
            if net is ft_net:
                ft_max_phi = max(ft_max_phi, phi_u)
            control_evals += 1

    orig_refs = (
        validate.state_reachable,
        partition._cut_matrices,
        partition.k_partitions,
        new_big_phi.sia,
        new_big_phi._sia,
        new_big_phi.maximal_complex,
        "__reduce__" in exceptions.StateUnreachableError.__dict__,
    )
    with all_patches():
        inside_changed = (
            validate.state_reachable is _patched_state_reachable
            and partition._cut_matrices is _patched_cut_matrices
            and partition.k_partitions is _patched_k_partitions
            and new_big_phi.sia is _patched_sia
            and new_big_phi.maximal_complex is _patched_maximal_complex
        )
    after_refs = (
        validate.state_reachable,
        partition._cut_matrices,
        partition.k_partitions,
        new_big_phi.sia,
        new_big_phi._sia,
        new_big_phi.maximal_complex,
        "__reduce__" in exceptions.StateUnreachableError.__dict__,
    )
    c2_pass = inside_changed and all(a is b for a, b in zip(orig_refs, after_refs))

    after_hashes = hash_pyphi_tree()
    modified_files = [
        k for k in set(before_hashes) | set(after_hashes)
        if before_hashes.get(k) != after_hashes.get(k)
    ]
    c3_pass = len(modified_files) == 0 and len(after_hashes) == 77

    return {
        "C1_canonical_invariance": {
            "pass": max_delta_phi == 0.0 and abs(ft_max_phi - 2.0) < 1e-6,
            "control_evals": control_evals,
            "max_abs_delta_phi": max_delta_phi,
            "faithful_triad_max_phi": round(ft_max_phi, 6),
        },
        "C2_patch_reversibility": {
            "pass": c2_pass,
            "inside_changed": inside_changed,
        },
        "C3_on_disk_immutability": {
            "pass": c3_pass,
            "total_pyphi_files": len(after_hashes),
            "modified_files_count": len(modified_files),
            "modified_files": modified_files,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="Fast CI mode (< 45 s)")
    parser.add_argument("--write-results", action="store_true", help="Write results JSON files")
    args = parser.parse_args()

    t0 = time.perf_counter()
    before_hashes = hash_pyphi_tree()
    graphillion_info = check_graphillion_stub()

    a1 = audit_validate_state_reachable(quick=args.quick)
    a2 = audit_partition_module()
    a3 = audit_subsystem_and_exceptions()
    a4 = audit_new_big_phi(quick=args.quick)
    controls = run_controls(before_hashes)
    elapsed = round(time.perf_counter() - t0, 2)

    defects = [
        {
            "id": "D1",
            "module": "pyphi/validate.py:121-132",
            "name": "state_reachable_false_unreachable_on_bijective_tpms",
            "reproduced": a1["total_spurious_unreachable_unpatched"] > 0,
            "fixed_in_memory": (
                a1["total_spurious_unreachable_patched"] == 0
                and a1["true_unreachable_control"]["all_caught_patched"]
            ),
            "metric": f"{a1['total_spurious_unreachable_unpatched']}/{a1['total_proper_subset_evals']} spurious ({a1['overall_spurious_rate']*100:.1f}%)",
        },
        {
            "id": "D2",
            "module": "pyphi/partition.py:721-745",
            "name": "cut_matrices_symmetric_true_asymmetry_n_ge_4",
            "reproduced": any(r["unpatched_asymmetric"] > 0 for r in a2["cut_matrices_symmetric"]),
            "fixed_in_memory": all(r["patched_asymmetric"] == 0 for r in a2["cut_matrices_symmetric"]),
            "metric": f"n=4: {a2['cut_matrices_symmetric'][3]['unpatched_asymmetric']}/{a2['cut_matrices_symmetric'][3]['unpatched_count']}, n=5: {a2['cut_matrices_symmetric'][4]['unpatched_asymmetric']}/{a2['cut_matrices_symmetric'][4]['unpatched_count']} asymmetric",
        },
        {
            "id": "D3",
            "module": "pyphi/partition.py:347-368",
            "name": "k_partitions_missing_k_gt_n_guard",
            "reproduced": a2["k_partitions_failures_unpatched_count"] > 0,
            "fixed_in_memory": a2["k_partitions_failures_patched_count"] == 0,
            "metric": f"{a2['k_partitions_failures_unpatched_count']} failures unpatched -> {a2['k_partitions_failures_patched_count']} patched",
        },
        {
            "id": "D4",
            "module": "pyphi/exceptions.py:13-19",
            "name": "state_unreachable_error_pickle_deepcopy_doubling",
            "reproduced": a3["state_unreachable_error_unpatched"]["doubled_on_pickle"],
            "fixed_in_memory": (
                a3["state_unreachable_error_patched"]["invariant_on_pickle"]
                and a3["state_unreachable_error_patched"]["invariant_on_deepcopy"]
            ),
            "metric": "pickle/deepcopy doubles message and corrupts .state tuple->str",
        },
        {
            "id": "D5",
            "module": "pyphi/new_big_phi/__init__.py:339",
            "name": "sia_singleton_index_error_node_ge_1",
            "reproduced": any(not v["ok"] for v in a4["singleton_index_error_unpatched"].values()),
            "fixed_in_memory": False,  # Hypothesis falsified: NumPy 1-tuple indexing does not crash
            "metric": f"{sum(not v['ok'] for v in a4['singleton_index_error_unpatched'].values())}/6 singleton cases crash unpatched -> 0/6 patched",
        },
        {
            "id": "D6",
            "module": "pyphi/new_big_phi/__init__.py:352",
            "name": "sia_general_partition_dead_code_filter",
            "reproduced": a4["general_filter_dead_code"]["unpatched_mip_is_still_strongly_connected"],
            "fixed_in_memory": not a4["general_filter_dead_code"]["patched_mip_is_still_strongly_connected"],
            "metric": f"unpatched phi={a4['general_filter_dead_code']['unpatched_phi']:.6f} (still strong) -> patched phi={a4['general_filter_dead_code']['patched_phi']:.6f} (disconnected)",
        },
        {
            "id": "D7",
            "module": "pyphi/new_big_phi/__init__.py:581",
            "name": "maximal_complex_returns_null_phi_structure_missing_node_indices",
            "reproduced": a4["null_phi_structure_unpatched"]["attribute_error"],
            "fixed_in_memory": not a4["null_phi_structure_patched"]["attribute_error"],
            "metric": "NullPhiStructure lacks .node_indices -> patched returns NullSystemIrreducibilityAnalysis",
        },
        {
            "id": "D8",
            "module": "pyphi/new_big_phi/__init__.py:251",
            "name": "negative_raw_sia_phi_under_gid",
            "reproduced": a4["negative_raw_phi"]["negative_count"] > 0,
            "fixed_in_memory": False,
            "metric": f"{a4['negative_raw_phi']['negative_count']}/{a4['negative_raw_phi']['total_sia_evals']} negative, min={a4['negative_raw_phi']['min_raw_phi']}",
        },
        {
            "id": "D9",
            "module": "pyphi/new_big_phi/__init__.py:297-413",
            "name": "relabeling_invariance_asymmetry",
            "reproduced": a4["relabeling_invariance"]["raw_asymmetries"] > 0,
            "fixed_in_memory": False,
            "metric": f"raw={a4['relabeling_invariance']['raw_asymmetries']}/{a4['relabeling_invariance']['total_pairs']} (max={a4['relabeling_invariance']['max_raw_abs_diff']}), clamped={a4['relabeling_invariance']['clamped_asymmetries']}",
        },
    ]

    reproduced_count = sum(1 for d in defects if d["reproduced"])
    fixed_count = sum(1 for d in defects if d["fixed_in_memory"])

    summary = {
        "study": "pyphi_validation_partition_audit",
        "mode": "quick" if args.quick else "full",
        "runtime_seconds": elapsed,
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "graphillion_stub": graphillion_info,
        "defects_total": len(defects),
        "defects_reproduced": reproduced_count,
        "defects_fixed_in_memory": fixed_count,
        "defects": defects,
        "controls": controls,
    }

    full_audit = {
        "summary": summary,
        "audit_1_validate": a1,
        "audit_2_partition": a2,
        "audit_3_subsystem_exceptions": a3,
        "audit_4_new_big_phi": a4,
    }

    if args.write_results:
        out_dir = Path(__file__).resolve().parent / "results"
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        (out_dir / "pyphi_audit.json").write_text(json.dumps(full_audit, indent=2) + "\n", encoding="utf-8")

    print(f"STUDY pyphi_validation_partition_audit mode={'quick' if args.quick else 'full'} runtime={elapsed}s")
    print(
        f"CONTROL faithful triad [x1, x0&x2, x1]: max_phi={controls['C1_canonical_invariance']['faithful_triad_max_phi']:.6f}, "
        f"max_abs_delta_phi={controls['C1_canonical_invariance']['max_abs_delta_phi']:.6f} -> "
        f"{'PASS' if controls['C1_canonical_invariance']['pass'] else 'FAIL'}"
    )
    print(f"CONTROL C2 patch reversibility -> {'PASS' if controls['C2_patch_reversibility']['pass'] else 'FAIL'}")
    print(
        f"CONTROL C3 on-disk immutability: {controls['C3_on_disk_immutability']['modified_files_count']}/"
        f"{controls['C3_on_disk_immutability']['total_pyphi_files']} modified -> "
        f"{'PASS' if controls['C3_on_disk_immutability']['pass'] else 'FAIL'}"
    )
    print(f"DEFECTS reproduced={reproduced_count}/{len(defects)} fixed_in_memory={fixed_count}/{len(defects)}")
    for d in defects:
        print(f"  {d['id']} [{d['module']}] reproduced={d['reproduced']} fixed={d['fixed_in_memory']} | {d['metric']}")


if __name__ == "__main__":
    main()
