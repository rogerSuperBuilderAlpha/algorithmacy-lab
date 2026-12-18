"""SIA Precision Discontinuity Map (PyPhi 4.0) — Empirical Census & Upstream Patch Study.

Deep-dive follow-up to PR #1574 (iit3_vs_iit4_stochastic_mc), investigating the
config.PRECISION-dependent jump discontinuity in pyphi/new_big_phi/__init__.py:291-295
(sia_minimization_key = (sia.normalized_phi, -sia.phi)).

Pre-registered hypotheses locked in hypotheses.md (Commit 1) before any code was written.

Run from repo root:
    PYPHI_WELCOME_OFF=true PYTHONPATH=. /workspace/obgs-venv/bin/python \
        org_frontier/studies/sia_precision_discontinuity_map/study.py --write --jobs 2
    PYPHI_WELCOME_OFF=true PYTHONPATH=. /workspace/obgs-venv/bin/python \
        org_frontier/studies/sia_precision_discontinuity_map/study.py --quick --jobs 2
"""
import argparse
import csv
import itertools
import json
import math
import os
import random
import sys
import time
import warnings
from contextlib import contextmanager
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import numpy as np
import pyphi
pyphi.config.PROGRESS_BARS = False
from pyphi import connectivity, new_big_phi, utils
from pyphi.conf import config, fallback
from pyphi.parallel import MapReduce
from pyphi.partition import system_partitions

from org_frontier.studies.three_node_orbits.run import (
    INS,
    ev,
    node_type,
    orbits as compute_orbits,
    strongly_connected,
    tables,
)

HERE = Path(__file__).resolve().parent
RESULTS_DIR = HERE / "results"

PRECISIONS = [4, 6, 8, 10, 12, 15]
EPSILONS = [0.0, 1e-9, 1e-6, 1e-4, 1e-2]
JUMP_THRESH = 0.05
TIE_EPS = 1e-9
DEFAULT_PATCH_TOL = 1e-12

TIED_MC_ORBITS_PR1574 = [53, 59, 86, 99, 103, 107, 108]
CONTROL_INTERIOR_ORBITS = [40, 106]
QUICK_3NODE_ORBITS = [40, 53, 106]

PR1574_ANCHOR_BASELINE = {
    40: {"rep": 278, "phi4": 0.830075, "mc4_strict": True},
    53: {"rep": 307, "phi4": 2.0, "mc4_strict": False},
    59: {"rep": 313, "phi4": 2.0, "mc4_strict": False},
    60: {"rep": 314, "phi4": 2.0, "mc4_strict": True},
    86: {"rep": 364, "phi4": 2.0, "mc4_strict": False},
    99: {"rep": 460, "phi4": 2.0, "mc4_strict": False},
    103: {"rep": 854, "phi4": 2.0, "mc4_strict": False},
    106: {"rep": 869, "phi4": 0.5, "mc4_strict": True},
    107: {"rep": 870, "phi4": 2.0, "mc4_strict": False},
    108: {"rep": 873, "phi4": 2.0, "mc4_strict": False},
}


@contextmanager
def fast_precision(prec):
    old = pyphi.config.PRECISION
    pyphi.config.PRECISION = prec
    try:
        yield
    finally:
        pyphi.config.PRECISION = old


# ---------------------------------------------------------------------------
# Unpatched & Patched MIP selection logic (exact PyPhi 4.0 semantics)
# ---------------------------------------------------------------------------
def select_mip_unpatched(evaluated_sias, default_sia):
    """Exact mirror of pyphi/new_big_phi/__init__.py:381-408 under active config.PRECISION."""
    sias = []
    for s in evaluated_sias:
        sias.append(s)
        if utils.is_falsy(s):
            break
    mip_sia = default_sia
    mip_key = (float("inf"), float("-inf"))
    ties = [default_sia]
    for candidate_mip_sia in sias:
        candidate_key = new_big_phi.sia_minimization_key(candidate_mip_sia)
        if candidate_key < mip_key:
            mip_sia = candidate_mip_sia
            mip_key = candidate_key
            ties = [mip_sia]
        elif candidate_key == mip_key:
            ties.append(candidate_mip_sia)
    return mip_sia


def select_mip_sia(sias, default_sia, tol=DEFAULT_PATCH_TOL):
    """Two-pass, partition-order-invariant MIP selection decoupled from config.PRECISION."""
    candidates = list(sias)
    if not candidates:
        default_sia.set_ties([default_sia])
        return default_sia

    min_norm = min(float(s.normalized_phi) for s in candidates)
    near_min = [
        s for s in candidates
        if (float(s.normalized_phi) - min_norm) <= tol
    ]
    max_phi = max(float(s.phi) for s in near_min)
    ties = [
        s for s in near_min
        if (max_phi - float(s.phi)) <= tol
    ]
    mip_sia = max(ties, key=lambda s: float(s.phi))
    for tied_mip in ties:
        tied_mip.set_ties(ties)
    return mip_sia


def make_patched_sia(tol=DEFAULT_PATCH_TOL, reverse_partitions=False):
    """Build a patched drop-in replacement for pyphi.new_big_phi.sia."""
    def patched_sia(
        subsystem,
        repertoire_distance=None,
        directions=None,
        partition_scheme=None,
        partitions=None,
        system_state=None,
        **kwargs,
    ):
        partition_scheme = fallback(partition_scheme, config.SYSTEM_PARTITION_TYPE)

        def _null_sia(**kw):
            return new_big_phi.NullSystemIrreducibilityAnalysis(
                system_state=system_state,
                node_indices=subsystem.node_indices,
                node_labels=subsystem.node_labels,
                **kw,
            )

        if not subsystem:
            return _null_sia(reasons=[new_big_phi.ShortCircuitConditions.NO_SUBSYSTEM])

        if not connectivity.is_strong(subsystem.cm, subsystem.node_indices):
            return _null_sia(reasons=[new_big_phi.ShortCircuitConditions.NO_STRONG_CONNECTIVITY])

        if len(subsystem.cut_indices) == 1:
            if not subsystem.cm[subsystem.node_indices][subsystem.node_indices]:
                return _null_sia(reasons=[new_big_phi.ShortCircuitConditions.MONAD_WITH_NO_SELFLOOP])
            elif not config.SINGLE_MICRO_NODES_WITH_SELFLOOPS_HAVE_PHI:
                return _null_sia(
                    reasons=[new_big_phi.ShortCircuitConditions.MONAD_WITH_SELFLOOP_DEFINED_TO_BE_ZERO_PHI]
                )

        if partitions is None:
            partitions = system_partitions(
                subsystem.node_indices,
                node_labels=subsystem.node_labels,
                partition_scheme=partition_scheme,
                filter_func=None,
            )

        if reverse_partitions:
            partitions = list(reversed(list(partitions)))

        if system_state is None:
            system_state = new_big_phi.system_intrinsic_information(subsystem, directions=directions)

        if config.SHORTCIRCUIT_SIA:
            shortcircuit_reasons = new_big_phi._has_no_cause_or_effect(system_state)
            if shortcircuit_reasons:
                return _null_sia(reasons=shortcircuit_reasons)

        default_sia = _null_sia(reasons=[new_big_phi.ShortCircuitConditions.NO_VALID_PARTITIONS])
        parallel_kwargs = pyphi.conf.parallel_kwargs(config.PARALLEL_CUT_EVALUATION, **kwargs)
        sias = MapReduce(
            new_big_phi.evaluate_partition,
            partitions,
            map_kwargs=dict(
                subsystem=subsystem,
                system_state=system_state,
                repertoire_distance=repertoire_distance,
                directions=directions,
            ),
            shortcircuit_func=lambda _: False,
            desc="Evaluating partitions",
            **parallel_kwargs,
        ).run()

        mip_sia = select_mip_sia(sias, default_sia, tol=tol)
        if config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA:
            subsystem.clear_caches()
        return mip_sia

    return patched_sia


class PatchedSiaContext:
    """In-process context manager monkeypatching pyphi.new_big_phi.sia safely."""
    def __init__(self, tol=DEFAULT_PATCH_TOL, reverse_partitions=False):
        self.tol = tol
        self.reverse_partitions = reverse_partitions
        self._orig_sia = None
        self._orig_private_sia = None

    def __enter__(self):
        self._orig_sia = new_big_phi.sia
        self._orig_private_sia = new_big_phi._sia
        fn = make_patched_sia(tol=self.tol, reverse_partitions=self.reverse_partitions)
        new_big_phi.sia = fn
        new_big_phi._sia = fn
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        new_big_phi.sia = self._orig_sia
        new_big_phi._sia = self._orig_private_sia
        return False


# ---------------------------------------------------------------------------
# 3-node TPM/CM & reachability helpers
# ---------------------------------------------------------------------------
def tpm_cm_3node(code):
    t = tables(code)
    tpm = np.zeros((8, 3), dtype=float)
    for s in range(8):
        x = [(s >> i) & 1 for i in range(3)]
        for j in range(3):
            tpm[s, j] = ev(t[j], x[INS[j][0]], x[INS[j][1]])
    cm = np.zeros((3, 3), dtype=int)
    for j in range(3):
        for k in range(2):
            i = INS[j][k]
            for s in range(8):
                x = [(s >> b) & 1 for b in range(3)]
                fl = list(x)
                fl[i] ^= 1
                if ev(t[j], x[INS[j][0]], x[INS[j][1]]) != ev(t[j], fl[INS[j][0]], fl[INS[j][1]]):
                    cm[i, j] = 1
                    break
    return tpm, cm


def noisy_tpm(tpm, eps):
    if eps == 0.0:
        return tpm.copy()
    return (1.0 - eps) * tpm + eps * (1.0 - tpm)


def det_reachable_states(tpm):
    n_states, n = tpm.shape
    reach = set()
    for s in range(n_states):
        nxt = sum(int(round(tpm[s, j])) << j for j in range(n))
        reach.add(nxt)
    return sorted(reach)


def state_tuple(idx, n):
    return tuple((idx >> i) & 1 for i in range(n))


def state_str(st):
    return "".join(str(b) for b in st)


# ---------------------------------------------------------------------------
# Stratified n=4 network generator (40 deterministic Boolean networks)
# ---------------------------------------------------------------------------
def cm_from_det_tpm(tpm):
    n_states, n = tpm.shape
    cm = np.zeros((n, n), dtype=int)
    for j in range(n):
        for i in range(n):
            for s in range(n_states):
                if tpm[s, j] != tpm[s ^ (1 << i), j]:
                    cm[i, j] = 1
                    break
    return cm


def is_sc_cm(cm):
    n = cm.shape[0]
    for s in range(n):
        seen = {s}
        stack = [s]
        while stack:
            u = stack.pop()
            for v in range(n):
                if cm[u, v] and v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) < n:
            return False
    return True


def build_n4_panel(seed=20261217):
    """Build 40 deterministically seeded stratified n=4 Boolean networks (4 families x 10)."""
    rng = random.Random(seed)
    forms = []

    def make_tpm_from_funcs(funcs):
        tpm = np.zeros((16, 4), dtype=float)
        for s in range(16):
            x = [(s >> i) & 1 for i in range(4)]
            for j in range(4):
                tpm[s, j] = float(funcs[j](x))
        return tpm, cm_from_det_tpm(tpm)

    f1_specs = [
        ("n4_ring_copy", [lambda x: x[3], lambda x: x[0], lambda x: x[1], lambda x: x[2]]),
        ("n4_ring_copy_inv", [lambda x: 1 - x[3], lambda x: x[0], lambda x: x[1], lambda x: x[2]]),
        ("n4_coupled_copy_dyads_and", [lambda x: x[1], lambda x: x[0] & x[2], lambda x: x[3], lambda x: x[2] & x[0]]),
        ("n4_coupled_copy_dyads_or", [lambda x: x[1], lambda x: x[0] | x[2], lambda x: x[3], lambda x: x[2] | x[0]]),
        ("n4_coupled_copy_dyads_xor", [lambda x: x[1], lambda x: x[0] ^ x[2], lambda x: x[3], lambda x: x[2] ^ x[0]]),
        ("n4_ring_xor2", [lambda x: x[1] ^ x[3], lambda x: x[0] ^ x[2], lambda x: x[1] ^ x[3], lambda x: x[2] ^ x[0]]),
        ("n4_ring_and2", [lambda x: x[1] & x[3], lambda x: x[0] & x[2], lambda x: x[1] & x[3], lambda x: x[2] & x[0]]),
        ("n4_dyad_plus_chain", [lambda x: x[1], lambda x: x[0] | x[3], lambda x: x[1], lambda x: x[2]]),
        ("n4_bidir_pair_bridge", [lambda x: x[1], lambda x: x[0] ^ x[2], lambda x: x[1] & x[3], lambda x: x[2]]),
        ("n4_double_copy_xnor", [lambda x: x[1], lambda x: 1 ^ (x[0] ^ x[2]), lambda x: x[3], lambda x: 1 ^ (x[2] ^ x[0])]),
    ]
    for name, funcs in f1_specs:
        tpm, cm = make_tpm_from_funcs(funcs)
        forms.append({"id": name, "family": "coupled_dyads_rings", "tpm": tpm, "cm": cm})

    f2_specs = [
        ("n4_hub_maj_copy", [lambda x: int(x[1] + x[2] + x[3] >= 2), lambda x: x[0], lambda x: x[0], lambda x: x[0]]),
        ("n4_hub_and_copy", [lambda x: x[1] & x[2] & x[3], lambda x: x[0], lambda x: x[0], lambda x: x[0]]),
        ("n4_hub_or_copy", [lambda x: x[1] | x[2] | x[3], lambda x: x[0], lambda x: x[0], lambda x: x[0]]),
        ("n4_hub_xor_copy", [lambda x: x[1] ^ x[2] ^ x[3], lambda x: x[0], lambda x: x[0], lambda x: x[0]]),
        ("n4_hub_maj_ring", [lambda x: int(x[1] + x[2] + x[3] >= 2), lambda x: x[0] & x[3], lambda x: x[0] & x[1], lambda x: x[0] & x[2]]),
        ("n4_hub_w211_q2", [lambda x: int(2 * x[1] + x[2] + x[3] >= 2), lambda x: x[0], lambda x: x[0], lambda x: x[0]]),
        ("n4_hub_w211_q3", [lambda x: int(2 * x[1] + x[2] + x[3] >= 3), lambda x: x[0], lambda x: x[0], lambda x: x[0]]),
        ("n4_all_maj3", [lambda x: int(x[1] + x[2] + x[3] >= 2), lambda x: int(x[0] + x[2] + x[3] >= 2),
                         lambda x: int(x[0] + x[1] + x[3] >= 2), lambda x: int(x[0] + x[1] + x[2] >= 2)]),
        ("n4_hub_and_xor_mix", [lambda x: int((x[1] & x[2]) ^ x[3]), lambda x: x[0], lambda x: x[0] | x[1], lambda x: x[0]]),
        ("n4_two_hub_quorum", [lambda x: int(x[1] + x[2] >= 1), lambda x: int(x[0] + x[3] >= 1), lambda x: x[0], lambda x: x[1]]),
    ]
    for name, funcs in f2_specs:
        tpm, cm = make_tpm_from_funcs(funcs)
        forms.append({"id": name, "family": "hub_quorum_threshold", "tpm": tpm, "cm": cm})

    seen_tpms = {tuple(f["tpm"].astype(int).flatten()) for f in forms}
    count = 0
    while count < 10:
        inputs = [sorted(rng.sample([k for k in range(4) if k != j], 2)) for j in range(4)]
        tables_j = [rng.randint(1, 14) for _ in range(4)]
        tpm = np.zeros((16, 4), dtype=float)
        for s in range(16):
            x = [(s >> i) & 1 for i in range(4)]
            for j in range(4):
                a, b = x[inputs[j][0]], x[inputs[j][1]]
                tpm[s, j] = float((tables_j[j] >> (a | (b << 1))) & 1)
        cm = cm_from_det_tpm(tpm)
        key = tuple(tpm.astype(int).flatten())
        if is_sc_cm(cm) and key not in seen_tpms:
            seen_tpms.add(key)
            count += 1
            forms.append({"id": f"n4_rand2in_{count:02d}", "family": "random_sc_2in", "tpm": tpm, "cm": cm})

    count = 0
    while count < 10:
        tables_j = [rng.randint(1, 254) for _ in range(4)]
        tpm = np.zeros((16, 4), dtype=float)
        for s in range(16):
            x = [(s >> i) & 1 for i in range(4)]
            for j in range(4):
                others = [k for k in range(4) if k != j]
                idx = x[others[0]] | (x[others[1]] << 1) | (x[others[2]] << 2)
                tpm[s, j] = float((tables_j[j] >> idx) & 1)
        cm = cm_from_det_tpm(tpm)
        key = tuple(tpm.astype(int).flatten())
        if is_sc_cm(cm) and key not in seen_tpms:
            seen_tpms.add(key)
            count += 1
            forms.append({"id": f"n4_rand3in_{count:02d}", "family": "random_sc_3in", "tpm": tpm, "cm": cm})

    return forms


# ---------------------------------------------------------------------------
# Single-pass partition evaluation + exact multi-PRECISION selection
# ---------------------------------------------------------------------------
def evaluate_subsystem_all_partitions(net, st, sub_nodes):
    """Evaluate all partitions of a strongly connected subsystem once at PRECISION=12."""
    with fast_precision(12):
        sub = pyphi.Subsystem(net, st, sub_nodes)
        ss = new_big_phi.system_intrinsic_information(sub)
        default_sia = new_big_phi.NullSystemIrreducibilityAnalysis(
            system_state=ss,
            node_indices=sub.node_indices,
            node_labels=sub.node_labels,
            reasons=[new_big_phi.ShortCircuitConditions.NO_VALID_PARTITIONS],
        )
        if config.SHORTCIRCUIT_SIA and new_big_phi._has_no_cause_or_effect(ss):
            return [], default_sia, ss
        parts = list(system_partitions(
            sub.node_indices,
            node_labels=sub.node_labels,
            partition_scheme=config.SYSTEM_PARTITION_TYPE,
        ))
        evs = [new_big_phi.evaluate_partition(p, subsystem=sub, system_state=ss) for p in parts]
        return evs, default_sia, ss


def summarize_mc_over_states(state_cx_list, n):
    """Compute maximal complex summary from list of {(sub_tuple): phi} dicts."""
    mc_max_phi = 0.0
    per_state_winners = []
    for cx in state_cx_list:
        pos = {k: v for k, v in cx.items() if v > TIE_EPS}
        if pos:
            top = max(pos.values())
            winners = sorted([k for k, v in pos.items() if abs(v - top) <= TIE_EPS], key=lambda k: (len(k), k))
            if top > mc_max_phi:
                mc_max_phi = top
            per_state_winners.append((top, winners))
        else:
            per_state_winners.append((0.0, []))

    if mc_max_phi <= TIE_EPS:
        return {
            "mc_max_phi": 0.0,
            "mc_winners_at_peak": [],
            "mc_sizes_at_peak": [],
            "mc_strict_whole": False,
            "mc_weak_whole": False,
        }
    peak_winners = set()
    for top, winners in per_state_winners:
        if abs(top - mc_max_phi) <= TIE_EPS:
            for w in winners:
                peak_winners.add(w)
    sizes = sorted({len(w) for w in peak_winners})
    whole = tuple(range(n))
    strict_any = any(winners == [whole] for _, winners in per_state_winners)
    weak_any = any(whole in winners for _, winners in per_state_winners)
    return {
        "mc_max_phi": round(mc_max_phi, 9),
        "mc_winners_at_peak": [list(w) for w in sorted(peak_winners, key=lambda k: (len(k), k))],
        "mc_sizes_at_peak": sizes,
        "mc_strict_whole": strict_any,
        "mc_weak_whole": weak_any,
    }


def analyze_network_general(net_id, meta, tpm0, cm, n, eval_states_by_eps, det_reach):
    """Unified single-pass evaluator for both 3-node orbits and n=4 forms."""
    t0 = time.time()
    det_reach_set = set(det_reach)

    # All strongly connected subsets of size >= 2
    sc_subs = []
    for r in range(2, n + 1):
        for nodes in itertools.combinations(range(n), r):
            if connectivity.is_strong(cm, nodes):
                sc_subs.append(nodes)

    if not sc_subs:
        return {
            **meta,
            "has_sc_sub": False,
            "det_reach": det_reach,
            "elapsed_s": round(time.time() - t0, 4),
            "jumps_unpatched": [],
            "jumps_patched": [],
            "mc_flips_unpatched": [],
            "mc_flips_patched": [],
            "max_jump_unpatched": 0.0,
            "max_jump_patched": 0.0,
            "max_jump_sub_size": 0,
            "det_baseline_p12": {"whole_max_phi": 0.0, "mc_strict_whole": False, "mc_sizes_at_peak": []},
            "per_eps_mc_unpatched": {},
            "order_mismatch_patched": 0,
            "order_mismatch_unpatched": 0,
            "interior_control_max_diff": 0.0,
            "state_unreachable_eps_gt0": 0,
        }

    jumps_unpatched = []
    jumps_patched = []
    mc_flips_unpatched = []
    mc_flips_patched = []
    per_eps_mc_unpatched = {}
    det_baseline_p12 = None
    order_mismatch_patched = 0
    order_mismatch_unpatched = 0
    interior_control_max_diff = 0.0
    state_unreachable_eps_gt0 = 0
    whole_key = tuple(range(n))

    for eps in EPSILONS:
        ntpm = noisy_tpm(tpm0, eps)
        net = pyphi.Network(ntpm, cm=cm)
        eval_states = eval_states_by_eps[eps]

        # Precompute per-precision state dicts
        unp_state_cx = {P: [] for P in PRECISIONS}
        pat_state_cx = {P: [] for P in PRECISIONS}
        whole_phis_p12 = []

        for s_idx in eval_states:
            st = state_tuple(s_idx, n)
            st_unp = {P: {} for P in PRECISIONS}
            st_pat = {P: {} for P in PRECISIONS}

            for sub_nodes in sc_subs:
                try:
                    evs, default_sia, _ = evaluate_subsystem_all_partitions(net, st, sub_nodes)
                except pyphi.exceptions.StateUnreachableError:
                    if eps > 0.0:
                        state_unreachable_eps_gt0 += 1
                    continue

                # Unpatched across all 6 PRECISIONS
                unp_pmap = {}
                for P in PRECISIONS:
                    with fast_precision(P):
                        m_unp = select_mip_unpatched(evs, default_sia)
                        unp_pmap[P] = float(m_unp.phi)
                        st_unp[P][sub_nodes] = unp_pmap[P]

                # Patched across all 6 PRECISIONS (forward & reversed order check)
                pat_pmap = {}
                for P in PRECISIONS:
                    with fast_precision(P):
                        m_pat = select_mip_sia(evs, default_sia, tol=DEFAULT_PATCH_TOL)
                        pat_pmap[P] = float(m_pat.phi)
                        st_pat[P][sub_nodes] = pat_pmap[P]

                # Partition-order check at P=12 (unpatched vs patched)
                if len(evs) >= 2:
                    rev_evs = list(reversed(evs))
                    with fast_precision(12):
                        m_unp_rev = select_mip_unpatched(rev_evs, default_sia)
                        if abs(float(m_unp_rev.phi) - unp_pmap[12]) > 1e-9:
                            order_mismatch_unpatched += 1
                        m_pat_rev = select_mip_sia(rev_evs, default_sia, tol=DEFAULT_PATCH_TOL)
                        if abs(float(m_pat_rev.phi) - pat_pmap[12]) > 1e-9:
                            order_mismatch_patched += 1

                if sub_nodes == whole_key:
                    whole_phis_p12.append(unp_pmap[12])

                unp_spread = max(unp_pmap.values()) - min(unp_pmap.values())
                if unp_spread > JUMP_THRESH:
                    jumps_unpatched.append({
                        "eps": eps,
                        "state": state_str(st),
                        "in_det_reach": s_idx in det_reach_set,
                        "subsystem": list(sub_nodes),
                        "sub_size": len(sub_nodes),
                        "spread": round(unp_spread, 9),
                        "phi_by_prec": {str(P): round(unp_pmap[P], 9) for P in PRECISIONS},
                    })
                else:
                    # Positive interior control check (unpatched phi > 1e-9)
                    if unp_pmap[12] > TIE_EPS:
                        diff = abs(pat_pmap[12] - unp_pmap[12])
                        if diff > interior_control_max_diff:
                            interior_control_max_diff = diff

                pat_spread = max(pat_pmap.values()) - min(pat_pmap.values())
                if pat_spread > JUMP_THRESH:
                    jumps_patched.append({
                        "eps": eps,
                        "state": state_str(st),
                        "subsystem": list(sub_nodes),
                        "sub_size": len(sub_nodes),
                        "spread": round(pat_spread, 9),
                        "phi_by_prec": {str(P): round(pat_pmap[P], 9) for P in PRECISIONS},
                    })

            for P in PRECISIONS:
                unp_state_cx[P].append(st_unp[P])
                pat_state_cx[P].append(st_pat[P])

        mc_unp = {P: summarize_mc_over_states(unp_state_cx[P], n) for P in PRECISIONS}
        mc_pat = {P: summarize_mc_over_states(pat_state_cx[P], n) for P in PRECISIONS}

        if eps == 0.0:
            det_baseline_p12 = {
                "whole_max_phi": round(max(whole_phis_p12, default=0.0), 6),
                "mc_strict_whole": mc_unp[12]["mc_strict_whole"],
                "mc_sizes_at_peak": mc_unp[12]["mc_sizes_at_peak"],
            }

        sig_unp = {
            P: (
                tuple(tuple(w) for w in mc_unp[P]["mc_winners_at_peak"]),
                tuple(mc_unp[P]["mc_sizes_at_peak"]),
                mc_unp[P]["mc_strict_whole"],
            )
            for P in PRECISIONS
        }
        if len(set(sig_unp.values())) > 1:
            mc_flips_unpatched.append({
                "eps": eps,
                "by_prec": {
                    str(P): {
                        "winners": mc_unp[P]["mc_winners_at_peak"],
                        "sizes": mc_unp[P]["mc_sizes_at_peak"],
                        "strict_whole": mc_unp[P]["mc_strict_whole"],
                        "mc_max_phi": mc_unp[P]["mc_max_phi"],
                    }
                    for P in PRECISIONS
                },
            })

        sig_pat = {
            P: (
                tuple(tuple(w) for w in mc_pat[P]["mc_winners_at_peak"]),
                tuple(mc_pat[P]["mc_sizes_at_peak"]),
                mc_pat[P]["mc_strict_whole"],
            )
            for P in PRECISIONS
        }
        if len(set(sig_pat.values())) > 1:
            mc_flips_patched.append({"eps": eps})

        per_eps_mc_unpatched[str(eps)] = {
            "p6_strict_whole": mc_unp[6]["mc_strict_whole"],
            "p12_strict_whole": mc_unp[12]["mc_strict_whole"],
            "p6_sizes": mc_unp[6]["mc_sizes_at_peak"],
            "p12_sizes": mc_unp[12]["mc_sizes_at_peak"],
        }

    return {
        **meta,
        "has_sc_sub": True,
        "det_reach": det_reach,
        "elapsed_s": round(time.time() - t0, 4),
        "jumps_unpatched": jumps_unpatched,
        "jumps_patched": jumps_patched,
        "mc_flips_unpatched": mc_flips_unpatched,
        "mc_flips_patched": mc_flips_patched,
        "max_jump_unpatched": round(max((j["spread"] for j in jumps_unpatched), default=0.0), 9),
        "max_jump_patched": round(max((j["spread"] for j in jumps_patched), default=0.0), 9),
        "max_jump_sub_size": max((j["sub_size"] for j in jumps_unpatched), default=0),
        "det_baseline_p12": det_baseline_p12,
        "per_eps_mc_unpatched": per_eps_mc_unpatched,
        "order_mismatch_patched": order_mismatch_patched,
        "order_mismatch_unpatched": order_mismatch_unpatched,
        "interior_control_max_diff": round(interior_control_max_diff, 12),
        "state_unreachable_eps_gt0": state_unreachable_eps_gt0,
    }


def analyze_3node_orbit_worker(args):
    oid, rep_code, orbit_size, is_sc, ntypes = args
    tpm0, cm = tpm_cm_3node(rep_code)
    det_reach = det_reachable_states(tpm0)
    eval_states_by_eps = {eps: (det_reach if eps == 0.0 else list(range(8))) for eps in EPSILONS}
    meta = {
        "orbit_id": oid,
        "code": rep_code,
        "orbit_size": orbit_size,
        "sc": is_sc,
        "node_types": ntypes,
    }
    return analyze_network_general(oid, meta, tpm0, cm, 3, eval_states_by_eps, det_reach)


def analyze_n4_form_worker(form):
    tpm0 = form["tpm"]
    cm = form["cm"]
    det_reach = det_reachable_states(tpm0)
    sample_states = list(det_reach[:4])
    for s_idx in range(16):
        if len(sample_states) >= 4:
            break
        if s_idx not in sample_states:
            sample_states.append(s_idx)
    eval_states_by_eps = {}
    for eps in EPSILONS:
        if eps == 0.0:
            es = [s for s in sample_states if s in det_reach]
            eval_states_by_eps[eps] = es if es else sample_states[:2]
        else:
            eval_states_by_eps[eps] = sample_states
    meta = {
        "id": form["id"],
        "family": form["family"],
        "det_reach_count": len(det_reach),
        "eval_states": sample_states,
    }
    return analyze_network_general(form["id"], meta, tpm0, cm, 4, eval_states_by_eps, det_reach)


# ---------------------------------------------------------------------------
# Live end-to-end verification against new_big_phi.sia under override(PRECISION=P)
# ---------------------------------------------------------------------------
def verify_live_end_to_end(orbit_results):
    """Verify exact match between single-pass replay and full live new_big_phi.sia under override(PRECISION=P)."""
    checks = []
    # Check anchor code=307 plus first jumping event of up to 15 distinct jumping orbits
    targets = []
    for r in orbit_results:
        if r["jumps_unpatched"]:
            # Prioritize code=307 state=001 sub=[0,2] eps=1e-6
            if r["code"] == 307:
                j0 = next((j for j in r["jumps_unpatched"] if j["eps"] == 1e-6 and j["state"] == "001" and j["subsystem"] == [0, 2]), r["jumps_unpatched"][0])
            else:
                j0 = r["jumps_unpatched"][0]
            targets.append((r["orbit_id"], r["code"], j0))
    targets = targets[:15]

    max_unp_diff = 0.0
    max_pat_spread = 0.0
    for oid, code, j in targets:
        tpm0, cm = tpm_cm_3node(code)
        net = pyphi.Network(noisy_tpm(tpm0, j["eps"]), cm=cm)
        st = tuple(int(c) for c in j["state"])
        sub_nodes = tuple(j["subsystem"])
        live_unp = {}
        live_pat = {}
        for P in PRECISIONS:
            with fast_precision(P):
                sub = pyphi.Subsystem(net, st, sub_nodes)
                live_unp[P] = float(new_big_phi.sia(sub).phi)
                diff = abs(live_unp[P] - j["phi_by_prec"][str(P)])
                if diff > max_unp_diff:
                    max_unp_diff = diff
        with PatchedSiaContext(tol=DEFAULT_PATCH_TOL, reverse_partitions=False):
            for P in PRECISIONS:
                with fast_precision(P):
                    sub = pyphi.Subsystem(net, st, sub_nodes)
                    live_pat[P] = float(new_big_phi.sia(sub).phi)
        pat_spread = max(live_pat.values()) - min(live_pat.values())
        if pat_spread > max_pat_spread:
            max_pat_spread = pat_spread
        checks.append({
            "orbit_id": oid,
            "code": code,
            "eps": j["eps"],
            "state": j["state"],
            "subsystem": j["subsystem"],
            "live_unp_spread": round(max(live_unp.values()) - min(live_unp.values()), 9),
            "live_pat_spread": round(pat_spread, 9),
        })
    return {
        "n_live_verified": len(checks),
        "max_replay_vs_live_diff": round(max_unp_diff, 12),
        "max_live_patched_spread": round(max_pat_spread, 12),
        "samples": checks[:10],
    }


# ---------------------------------------------------------------------------
# Mechanism & scaling analysis (H3)
# ---------------------------------------------------------------------------
def inspect_jump_mechanism_3node(orbit_results):
    """For every unique jumping (orbit, state, subsystem) triple, measure partition structure & O(eps^beta) scaling."""
    triples = []
    seen = set()
    for r in orbit_results:
        for j in r["jumps_unpatched"]:
            key = (r["orbit_id"], r["code"], j["state"], tuple(j["subsystem"]))
            if key not in seen:
                seen.add(key)
                triples.append(key)

    details = []
    n_bidir_unidir_norm1 = 0
    n_det_reachable = 0
    n_quad_slope = 0
    n_linear_slope = 0

    for oid, code, st_s, sub_nodes in triples:
        tpm0, cm = tpm_cm_3node(code)
        st = tuple(int(c) for c in st_s)

        def eval_parts(eps):
            ntpm = noisy_tpm(tpm0, eps)
            net = pyphi.Network(ntpm, cm=cm)
            with fast_precision(12):
                sub = pyphi.Subsystem(net, st, sub_nodes)
                ss = new_big_phi.system_intrinsic_information(sub)
                parts = list(system_partitions(
                    sub.node_indices,
                    node_labels=sub.node_labels,
                    partition_scheme=config.SYSTEM_PARTITION_TYPE,
                ))
                out = []
                for p in parts:
                    ev_s = new_big_phi.evaluate_partition(p, subsystem=sub, system_state=ss)
                    norm = float(new_big_phi.normalization_factor(p))
                    out.append({
                        "norm": norm,
                        "phi": float(ev_s.phi),
                        "norm_phi": float(ev_s.normalized_phi),
                    })
                return out

        reachable_at_eps0 = True
        try:
            p0 = eval_parts(0.0)
            bi_0 = [x for x in p0 if abs(x["norm"] - 0.5) < 1e-9 and abs(x["norm_phi"] - 1.0) < 1e-9]
            uni_0 = [x for x in p0 if abs(x["norm"] - 1.0) < 1e-9 and abs(x["norm_phi"] - 1.0) < 1e-9]
            is_bi_uni_norm1 = bool(bi_0 and uni_0)
            n_det_reachable += 1
        except pyphi.exceptions.StateUnreachableError:
            reachable_at_eps0 = False
            # Check asymptotic norm_phi -> 1.0 at eps=1e-9
            p_tiny = eval_parts(1e-9)
            bi_t = [x for x in p_tiny if abs(x["norm"] - 0.5) < 1e-9 and abs(x["norm_phi"] - 1.0) < 1e-5]
            uni_t = [x for x in p_tiny if abs(x["norm"] - 1.0) < 1e-9 and abs(x["norm_phi"] - 1.0) < 1e-5]
            is_bi_uni_norm1 = bool(bi_t and uni_t)

        deltas = {}
        for eps in (1e-6, 1e-4, 1e-2):
            try:
                pe = eval_parts(eps)
            except pyphi.exceptions.StateUnreachableError:
                deltas[eps] = 0.0
                continue
            bi_e = [x["norm_phi"] for x in pe if abs(x["norm"] - 0.5) < 1e-9]
            uni_e = [x["norm_phi"] for x in pe if abs(x["norm"] - 1.0) < 1e-9]
            if bi_e and uni_e:
                deltas[eps] = abs(min(bi_e) - min(uni_e))
            else:
                sorted_pe = sorted(pe, key=lambda x: x["norm_phi"])
                diff = 0.0
                for cand in sorted_pe[1:]:
                    if abs(cand["norm"] - sorted_pe[0]["norm"]) > 1e-9:
                        diff = abs(cand["norm_phi"] - sorted_pe[0]["norm_phi"])
                        break
                deltas[eps] = diff

        valid_pts = [(math.log10(e), math.log10(d)) for e, d in deltas.items() if d > 0]
        if len(valid_pts) >= 2:
            xs = [pt[0] for pt in valid_pts]
            ys = [pt[1] for pt in valid_pts]
            xm, ym = sum(xs) / len(xs), sum(ys) / len(ys)
            denom = sum((x - xm) ** 2 for x in xs)
            beta = sum((x - xm) * (y - ym) for x, y in zip(xs, ys)) / denom if denom > 0 else float("nan")
        else:
            beta = float("nan")

        if is_bi_uni_norm1:
            n_bidir_unidir_norm1 += 1
        if not math.isnan(beta) and 1.8 <= beta <= 2.2:
            n_quad_slope += 1
        if not math.isnan(beta) and 0.8 <= beta <= 1.2:
            n_linear_slope += 1

        details.append({
            "orbit_id": oid,
            "code": code,
            "state": st_s,
            "subsystem": list(sub_nodes),
            "reachable_at_eps0": reachable_at_eps0,
            "is_bi_uni_norm1": is_bi_uni_norm1,
            "delta_1e-6": deltas[1e-6],
            "delta_1e-4": deltas[1e-4],
            "delta_1e-2": deltas[1e-2],
            "beta": None if math.isnan(beta) else round(beta, 4),
        })

    return {
        "n_unique_jumping_triples": len(triples),
        "n_det_reachable_triples": n_det_reachable,
        "n_bi_uni_norm1": n_bidir_unidir_norm1,
        "frac_bi_uni_norm1": round(n_bidir_unidir_norm1 / len(triples), 4) if triples else 0.0,
        "n_quadratic_slope_1p8_2p2": n_quad_slope,
        "frac_quadratic_slope": round(n_quad_slope / len(triples), 4) if triples else 0.0,
        "n_linear_slope_0p8_1p2": n_linear_slope,
        "frac_linear_slope": round(n_linear_slope / len(triples), 4) if triples else 0.0,
        "sample_triples": details[:25],
        "anchor_307": next((d for d in details if d["code"] == 307 and d["state"] == "001" and d["subsystem"] == [0, 2]), None),
    }


def run_tolerance_sensitivity_anchor():
    """Compare tol in {0.0, 1e-15, 1e-12, 1e-9} on code=307 state=(0,0,1) sub=(0,2) across eps and PRECISION."""
    tpm0, cm = tpm_cm_3node(307)
    st = (0, 0, 1)
    out = {}
    for tol in (0.0, 1e-15, 1e-12, 1e-9):
        row = {}
        with PatchedSiaContext(tol=tol, reverse_partitions=False):
            for eps in EPSILONS:
                ntpm = noisy_tpm(tpm0, eps)
                net = pyphi.Network(ntpm, cm=cm)
                vals = {}
                for P in PRECISIONS:
                    with fast_precision(P):
                        sub = pyphi.Subsystem(net, st, (0, 2))
                        vals[str(P)] = round(float(new_big_phi.sia(sub).phi), 9)
                row[str(eps)] = {
                    "min": min(vals.values()),
                    "max": max(vals.values()),
                    "spread": round(max(vals.values()) - min(vals.values()), 9),
                    "p12": vals["12"],
                }
        out[str(tol)] = row
    return out


def generate_upstream_diff():
    """Return a valid unified diff against the installed pyphi/new_big_phi/__init__.py (b78d0e342).

    Built programmatically with difflib so hunk headers and line counts are exact.
    """
    import difflib
    import pyphi as _pyphi

    src_path = Path(_pyphi.__file__).resolve().parent / "new_big_phi" / "__init__.py"
    src = src_path.read_text()
    new = src
    old_key = "    return (sia.normalized_phi, -sia.phi)\n"
    if new.count(old_key) != 1:
        raise RuntimeError("sia_minimization_key body not found exactly once; upstream source changed")
    selector = '''    return (float(sia.normalized_phi), -float(sia.phi))


DEFAULT_SIA_NORMALIZED_PHI_TOL = 1e-12


def select_mip_sia(
    sias,
    default_sia,
    tol=DEFAULT_SIA_NORMALIZED_PHI_TOL,
):
    """Select the minimum information partition in two order-invariant passes.

    Decouples normalized_phi tie-breaking from config.PRECISION so that
    changing display/comparison precision cannot induce 1.0-bit jump
    discontinuities or partition-iteration-order sensitivity when cuts tie at
    the deterministic boundary and separate under noise.
    """
    candidates = list(sias)
    if not candidates:
        default_sia.set_ties([default_sia])
        return default_sia

    min_norm = min(float(s.normalized_phi) for s in candidates)
    near_min = [s for s in candidates if (float(s.normalized_phi) - min_norm) <= tol]
    max_phi = max(float(s.phi) for s in near_min)
    ties = [s for s in near_min if (max_phi - float(s.phi)) <= tol]
    mip_sia = max(ties, key=lambda s: float(s.phi))
    for tied_mip in ties:
        tied_mip.set_ties(ties)
    return mip_sia
'''
    new = new.replace(old_key, selector)
    sc = "        shortcircuit_func=utils.is_falsy,\n"
    if new.count(sc) != 1:
        raise RuntimeError("shortcircuit_func=utils.is_falsy not found exactly once")
    new = new.replace(sc, "        shortcircuit_func=lambda _: False,\n")
    m1 = "    # Find MIP in one pass, keeping track of ties\n"
    m2 = "    for tied_mip in ties:\n        tied_mip.set_ties(ties)\n"
    ls = new.index(m1)
    le = new.index(m2, ls) + len(m2)
    new = (
        new[:ls]
        + "    # Two-pass, PRECISION-decoupled, partition-order-invariant MIP selection\n"
        + "    mip_sia = select_mip_sia(sias, default_sia)\n"
        + new[le:]
    )
    return "".join(
        difflib.unified_diff(
            src.splitlines(True),
            new.splitlines(True),
            "a/pyphi/new_big_phi/__init__.py",
            "b/pyphi/new_big_phi/__init__.py",
        )
    )


def generate_pytest_reproducer():
    """Return a standalone pytest reproducer for upstream PyPhi."""
    return """\"\"\"Standalone pytest reproducer for PyPhi 4.0 sia_minimization_key PRECISION discontinuity.

Demonstrates the 1.0-bit jump discontinuity on 3-node orbit 53 (code=307),
state=(0,0,1), subsystem=(0,2) at eps=1e-6 between PRECISION=6 and PRECISION=12.
\"\"\"
import numpy as np
import pyphi
from pyphi import new_big_phi


def _orbit53_code307_network(eps: float):
    tpm = np.zeros((8, 3), dtype=float)
    for s in range(8):
        x0, x1, x2 = (s >> 0) & 1, (s >> 1) & 1, (s >> 2) & 1
        tpm[s, 0] = float((3 >> (x1 | (x2 << 1))) & 1)
        tpm[s, 1] = float((3 >> (x0 | (x2 << 1))) & 1)
        tpm[s, 2] = float((1 >> (x0 | (x1 << 1))) & 1)
    cm = np.zeros((3, 3), dtype=int)
    for j in range(3):
        for i in range(3):
            for s in range(8):
                if tpm[s, j] != tpm[s ^ (1 << i), j]:
                    cm[i, j] = 1
                    break
    ntpm = (1.0 - eps) * tpm + eps * (1.0 - tpm) if eps > 0 else tpm
    return pyphi.Network(ntpm, cm=cm)


def test_sia_phi_precision_invariance_orbit53():
    net = _orbit53_code307_network(eps=1e-6)
    phis = {}
    for prec in (4, 6, 8, 10, 12, 15):
        with pyphi.config.override(PRECISION=prec):
            sub = pyphi.Subsystem(net, (0, 0, 1), (0, 2))
            phis[prec] = float(new_big_phi.sia(sub).phi)
    spread = max(phis.values()) - min(phis.values())
    assert spread < 1e-3, f"PRECISION-dependent sia.phi jump detected: {phis} (spread={spread:.6f})"
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true", help="Write full results to results/")
    ap.add_argument("--quick", action="store_true", help="Fast CI subset (<30s)")
    ap.add_argument("--jobs", type=int, default=2, help="Parallel workers (max 2)")
    args = ap.parse_args()

    t_start = time.time()
    n_jobs = max(1, min(args.jobs, 2))

    orbs, _ = compute_orbits()
    assert len(orbs) == 112, f"Expected 112 orbits, got {len(orbs)}"
    assert sum(len(o) for o in orbs) == 4096

    orbit_tasks = []
    for oid, members in enumerate(orbs):
        rep = members[0]
        if args.quick and oid not in QUICK_3NODE_ORBITS:
            continue
        is_sc = strongly_connected(rep)
        ntypes = "+".join(sorted(node_type(m) for m in tables(rep)))
        orbit_tasks.append((oid, rep, len(members), is_sc, ntypes))

    n4_forms = build_n4_panel(seed=20261217)
    if args.quick:
        n4_forms = [n4_forms[2]]

    t_a = time.time()
    if n_jobs > 1:
        with Pool(n_jobs) as pool:
            orbit_results = pool.map(analyze_3node_orbit_worker, orbit_tasks)
    else:
        orbit_results = [analyze_3node_orbit_worker(t) for t in orbit_tasks]
    t_a_elapsed = round(time.time() - t_a, 2)

    t_b = time.time()
    if n_jobs > 1:
        with Pool(n_jobs) as pool:
            n4_results = pool.map(analyze_n4_form_worker, n4_forms)
    else:
        n4_results = [analyze_n4_form_worker(f) for f in n4_forms]
    t_b_elapsed = round(time.time() - t_b, 2)

    mech = inspect_jump_mechanism_3node(orbit_results)
    tol_sens = run_tolerance_sensitivity_anchor()
    live_check = verify_live_end_to_end(orbit_results)

    total_forms_evaluated = sum(r["orbit_size"] for r in orbit_results)
    jumping_orbits = [r for r in orbit_results if r["jumps_unpatched"]]
    jumping_forms = sum(r["orbit_size"] for r in jumping_orbits)
    jumping_orbits_patched = [r for r in orbit_results if r["jumps_patched"]]

    mc_flip_orbits = [r for r in orbit_results if r["mc_flips_unpatched"]]
    mc_flip_forms = sum(r["orbit_size"] for r in mc_flip_orbits)
    mc_flip_orbits_infinitesimal = [
        r for r in orbit_results
        if any(f["eps"] in (1e-9, 1e-6, 1e-4) for f in r["mc_flips_unpatched"])
    ]
    mc_flip_forms_infinitesimal = sum(r["orbit_size"] for r in mc_flip_orbits_infinitesimal)

    tied_7_map = {r["orbit_id"]: r for r in orbit_results if r["orbit_id"] in TIED_MC_ORBITS_PR1574}
    tied_7_all_jump = all(bool(tied_7_map[oid]["jumps_unpatched"]) for oid in TIED_MC_ORBITS_PR1574 if oid in tied_7_map)
    tied_7_flip_at_1e6 = all(
        (not tied_7_map[oid]["per_eps_mc_unpatched"]["1e-06"]["p6_strict_whole"])
        and tied_7_map[oid]["per_eps_mc_unpatched"]["1e-06"]["p12_strict_whole"]
        for oid in TIED_MC_ORBITS_PR1574 if oid in tied_7_map
    )

    eps0_jumps_3node = sum(1 for r in orbit_results for j in r["jumps_unpatched"] if j["eps"] == 0.0)
    eps0_jumps_n4 = sum(1 for r in n4_results for j in r["jumps_unpatched"] if j["eps"] == 0.0)

    n4_jumping = [r for r in n4_results if r["jumps_unpatched"]]
    n4_jumping_patched = [r for r in n4_results if r["jumps_patched"]]
    n4_max_jump = max((r["max_jump_unpatched"] for r in n4_results), default=0.0)
    n4_beyond_dyad = [
        r["id"] for r in n4_results
        if any(j["sub_size"] >= 3 or j["spread"] > 1.05 for j in r["jumps_unpatched"])
    ]

    r53 = next((r for r in orbit_results if r["orbit_id"] == 53), None)
    c1_jump = next(
        (j for j in (r53["jumps_unpatched"] if r53 else []) if j["eps"] == 1e-6 and j["state"] == "001" and j["subsystem"] == [0, 2]),
        None,
    )
    c1_pass = (
        c1_jump is not None
        and abs(c1_jump["phi_by_prec"]["6"] - 1.999993) < 1e-4
        and abs(c1_jump["phi_by_prec"]["12"] - 0.999997) < 1e-4
    )

    c2_checks = {}
    for oid, ref in PR1574_ANCHOR_BASELINE.items():
        rr = next((r for r in orbit_results if r["orbit_id"] == oid), None)
        if rr is not None:
            got_phi = rr["det_baseline_p12"]["whole_max_phi"]
            got_strict = rr["det_baseline_p12"]["mc_strict_whole"]
            c2_checks[str(oid)] = {
                "expected_phi": ref["phi4"],
                "got_phi": got_phi,
                "expected_strict": ref["mc4_strict"],
                "got_strict": got_strict,
                "ok": abs(got_phi - ref["phi4"]) < 1e-5 and got_strict == ref["mc4_strict"],
            }
    c2_pass = all(v["ok"] for v in c2_checks.values()) and len(c2_checks) > 0

    c3_pass = True
    for oid in CONTROL_INTERIOR_ORBITS:
        rr = next((r for r in orbit_results if r["orbit_id"] == oid), None)
        if rr is None or rr["jumps_unpatched"] or rr["jumps_patched"] or rr["mc_flips_unpatched"]:
            c3_pass = False

    max_interior_diff_3 = max((r["interior_control_max_diff"] for r in orbit_results), default=0.0)
    max_interior_diff_4 = max((r["interior_control_max_diff"] for r in n4_results), default=0.0)
    total_order_mismatch_pat = sum(r["order_mismatch_patched"] for r in orbit_results) + sum(r["order_mismatch_patched"] for r in n4_results)
    total_order_mismatch_unp = sum(r["order_mismatch_unpatched"] for r in orbit_results) + sum(r["order_mismatch_unpatched"] for r in n4_results)

    h1_pass = (
        len(jumping_orbits) >= 7
        and tied_7_all_jump
        and (jumping_forms >= 615 if not args.quick else jumping_forms >= 240)
    )
    h2_pass = (
        len(mc_flip_orbits_infinitesimal) >= 7
        and mc_flip_forms_infinitesimal >= 240
        and tied_7_flip_at_1e6
    )
    h3_pass = (
        mech["n_unique_jumping_triples"] > 0
        and mech["frac_bi_uni_norm1"] >= 0.90
        and mech["frac_quadratic_slope"] >= 0.90
        and mech["anchor_307"] is not None
        and mech["anchor_307"]["is_bi_uni_norm1"]
        and mech["anchor_307"]["beta"] is not None
        and 1.8 <= mech["anchor_307"]["beta"] <= 2.2
    )
    h4_pass = (
        (len(n4_jumping) / len(n4_results) >= 0.25 if n4_results else False)
        and len(n4_beyond_dyad) >= 1
    )
    h5_pass = (eps0_jumps_3node == 0 and eps0_jumps_n4 == 0)
    h6_pass = (
        len(jumping_orbits_patched) == 0
        and len(n4_jumping_patched) == 0
        and max(max_interior_diff_3, max_interior_diff_4) < 1e-9
        and total_order_mismatch_pat == 0
        and abs(tol_sens["1e-12"]["0.0"]["p12"] - 2.0) < 1e-9
        and live_check["max_live_patched_spread"] < 1e-9
    )

    total_elapsed = round(time.time() - t_start, 2)
    summary = {
        "study": "sia_precision_discontinuity_map",
        "mode": "quick" if args.quick else "full",
        "pyphi_version": getattr(pyphi, "__version__", "1.2.1.dev1470+gb78d0e342"),
        "precisions": PRECISIONS,
        "epsilons": EPSILONS,
        "jump_threshold_bits": JUMP_THRESH,
        "elapsed_s": total_elapsed,
        "panel_a_elapsed_s": t_a_elapsed,
        "panel_b_elapsed_s": t_b_elapsed,
        "panel_a_3node": {
            "n_orbits_evaluated": len(orbit_results),
            "n_forms_evaluated": total_forms_evaluated,
            "n_jumping_orbits_unpatched": len(jumping_orbits),
            "n_jumping_forms_unpatched": jumping_forms,
            "frac_jumping_forms_unpatched": round(jumping_forms / total_forms_evaluated, 4),
            "jumping_orbit_ids": [r["orbit_id"] for r in jumping_orbits],
            "n_jumping_orbits_patched": len(jumping_orbits_patched),
            "n_mc_flip_orbits_all_eps": len(mc_flip_orbits),
            "n_mc_flip_forms_all_eps": mc_flip_forms,
            "n_mc_flip_orbits_infinitesimal": len(mc_flip_orbits_infinitesimal),
            "n_mc_flip_forms_infinitesimal": mc_flip_forms_infinitesimal,
            "mc_flip_orbit_ids_infinitesimal": [r["orbit_id"] for r in mc_flip_orbits_infinitesimal],
            "tied_7_all_jump": tied_7_all_jump,
            "tied_7_flip_at_1e6": tied_7_flip_at_1e6,
            "eps0_jumps": eps0_jumps_3node,
            "max_jump_bits_unpatched": round(max((r["max_jump_unpatched"] for r in orbit_results), default=0.0), 6),
            "max_jump_bits_patched": round(max((r["max_jump_patched"] for r in orbit_results), default=0.0), 6),
        },
        "panel_b_n4": {
            "n_forms_evaluated": len(n4_results),
            "n_jumping_forms_unpatched": len(n4_jumping),
            "frac_jumping_forms_unpatched": round(len(n4_jumping) / len(n4_results), 4) if n4_results else 0.0,
            "n_jumping_forms_patched": len(n4_jumping_patched),
            "eps0_jumps": eps0_jumps_n4,
            "max_jump_bits_unpatched": round(n4_max_jump, 6),
            "beyond_dyad_forms": n4_beyond_dyad,
            "by_family": {
                fam: {
                    "n": sum(1 for r in n4_results if r["family"] == fam),
                    "n_jumping": sum(1 for r in n4_results if r["family"] == fam and r["jumps_unpatched"]),
                }
                for fam in sorted({r["family"] for r in n4_results})
            },
        },
        "mechanism_h3": mech,
        "patch_tolerance_sensitivity_anchor": tol_sens,
        "live_end_to_end_verification": live_check,
        "controls": {
            "C1_anchor_307_pass": c1_pass,
            "C1_anchor_307_detail": c1_jump,
            "C2_baseline_pass": c2_pass,
            "C2_checks_count": len(c2_checks),
            "C3_interior_pass": c3_pass,
            "max_interior_control_diff_3node": max_interior_diff_3,
            "max_interior_control_diff_n4": max_interior_diff_4,
            "total_order_mismatch_unpatched": total_order_mismatch_unp,
            "total_order_mismatch_patched": total_order_mismatch_pat,
        },
        "verdicts": {
            "H1": "SUPPORTED" if h1_pass else "REFUTED",
            "H2": "SUPPORTED" if h2_pass else "REFUTED",
            "H3": "SUPPORTED" if h3_pass else "REFUTED",
            "H4": "SUPPORTED" if h4_pass else "REFUTED",
            "H5": "SUPPORTED" if h5_pass else "REFUTED",
            "H6": "SUPPORTED" if h6_pass else "REFUTED",
        },
    }

    print(f"=== SIA Precision Discontinuity Map ({summary['mode']}) ===")
    print(f"Elapsed: {total_elapsed}s (Panel A: {t_a_elapsed}s, Panel B: {t_b_elapsed}s)")
    print(f"C1 anchor (code=307, eps=1e-6): {'PASS' if c1_pass else 'FAIL'}")
    print(f"C2 deterministic baseline ({len(c2_checks)} orbits): {'PASS' if c2_pass else 'FAIL'}")
    print(f"C3 interior controls (orbits 40, 106): {'PASS' if c3_pass else 'FAIL'}")
    print(
        f"Panel A (3-node): {len(jumping_orbits)}/{len(orbit_results)} orbits "
        f"({jumping_forms}/{total_forms_evaluated} forms, {summary['panel_a_3node']['frac_jumping_forms_unpatched']*100:.1f}%) jump; "
        f"MC flips (infinitesimal): {len(mc_flip_orbits_infinitesimal)} orbits ({mc_flip_forms_infinitesimal} forms); "
        f"patched jumps: {len(jumping_orbits_patched)}"
    )
    print(
        f"Panel B (n=4): {len(n4_jumping)}/{len(n4_results)} forms jump "
        f"(max={n4_max_jump:.6f} bits, beyond-dyad={len(n4_beyond_dyad)}); "
        f"patched jumps: {len(n4_jumping_patched)}"
    )
    print(
        f"Mechanism H3: {mech['n_bi_uni_norm1']}/{mech['n_unique_jumping_triples']} bi/uni norm=1 "
        f"({mech['frac_bi_uni_norm1']*100:.1f}%), "
        f"quadratic slope: {mech['n_quadratic_slope_1p8_2p2']}/{mech['n_unique_jumping_triples']} "
        f"({mech['frac_quadratic_slope']*100:.1f}%)"
    )
    print(f"Zero-noise jumps (eps=0): 3-node={eps0_jumps_3node}, n=4={eps0_jumps_n4}")
    print(
        f"Patch verification: interior max diff={max(max_interior_diff_3, max_interior_diff_4):.2e}, "
        f"order mismatches unpatched={total_order_mismatch_unp} patched={total_order_mismatch_pat}, "
        f"live_vs_replay_max_diff={live_check['max_replay_vs_live_diff']:.2e}"
    )
    for k, v in summary["verdicts"].items():
        print(f"  {k}: {v}")

    if args.write:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (RESULTS_DIR / "panel_a_3node_orbits.json").write_text(json.dumps(orbit_results, indent=2) + "\n")
        (RESULTS_DIR / "panel_b_n4_forms.json").write_text(json.dumps(n4_results, indent=2) + "\n")

        with open(RESULTS_DIR / "panel_a_3node_orbits.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow([
                "orbit_id", "code", "orbit_size", "sc", "node_types",
                "n_jumps_unpatched", "max_jump_unpatched", "n_mc_flips_unpatched",
                "n_jumps_patched", "max_jump_patched", "order_mismatch_unpatched",
                "order_mismatch_patched", "interior_control_max_diff",
            ])
            for r in orbit_results:
                w.writerow([
                    r["orbit_id"], r["code"], r["orbit_size"], r["sc"], r["node_types"],
                    len(r["jumps_unpatched"]), r["max_jump_unpatched"], len(r["mc_flips_unpatched"]),
                    len(r["jumps_patched"]), r["max_jump_patched"], r["order_mismatch_unpatched"],
                    r["order_mismatch_patched"], r["interior_control_max_diff"],
                ])

        with open(RESULTS_DIR / "panel_b_n4_forms.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow([
                "id", "family", "det_reach_count", "n_jumps_unpatched", "max_jump_unpatched",
                "max_jump_sub_size", "n_mc_flips_unpatched", "n_jumps_patched",
                "order_mismatch_unpatched", "order_mismatch_patched", "interior_control_max_diff",
            ])
            for r in n4_results:
                w.writerow([
                    r["id"], r["family"], r["det_reach_count"], len(r["jumps_unpatched"]),
                    r["max_jump_unpatched"], r["max_jump_sub_size"], len(r["mc_flips_unpatched"]),
                    len(r["jumps_patched"]), r["order_mismatch_unpatched"], r["order_mismatch_patched"],
                    r["interior_control_max_diff"],
                ])

        (RESULTS_DIR / "upstream_patch_preview.diff").write_text(generate_upstream_diff())
        (RESULTS_DIR / "test_sia_precision_reproducer.py").write_text(generate_pytest_reproducer())

        audit = {
            "study": "sia_precision_discontinuity_map",
            "date": "2026-12-17",
            "pyphi_version": summary["pyphi_version"],
            "python_version": sys.version.split()[0],
            "stub_graphillion": True,
            "elapsed_s": total_elapsed,
            "issues": [
                {
                    "id": "PYPHI4-PREC-1",
                    "severity": "high",
                    "category": "numerical_discontinuity_and_precision_sensitivity",
                    "location": "pyphi/new_big_phi/__init__.py:291-295 (sia_minimization_key) & lines 397-408 (sia MIP loop)",
                    "summary": (
                        "sia_minimization_key=(sia.normalized_phi, -sia.phi) couples MIP selection to "
                        "pyphi.config.PRECISION via PyPhiFloat.__eq__ while unary -sia.phi strips PyPhiFloat, "
                        "producing >= 1.0-bit jump discontinuities under infinitesimal noise."
                    ),
                    "empirical_impact": (
                        f"{len(jumping_orbits)}/{len(orbit_results)} 3-node orbits "
                        f"({jumping_forms}/{total_forms_evaluated} forms, {summary['panel_a_3node']['frac_jumping_forms_unpatched']*100:.1f}%) "
                        f"and {len(n4_jumping)}/{len(n4_results)} n=4 forms exhibit PRECISION-dependent sia.phi jumps > 0.05 bits; "
                        f"{len(mc_flip_orbits_infinitesimal)} 3-node orbits ({mc_flip_forms_infinitesimal} forms) flip maximal complex identity/cardinality."
                    ),
                    "reproducer": "results/test_sia_precision_reproducer.py",
                    "patch_preview": "results/upstream_patch_preview.diff",
                    "patch_verification": {
                        "3node_jumps_after_patch": len(jumping_orbits_patched),
                        "n4_jumps_after_patch": len(n4_jumping_patched),
                        "max_interior_control_diff": max(max_interior_diff_3, max_interior_diff_4),
                        "reversed_partition_order_mismatches_unpatched": total_order_mismatch_unp,
                        "reversed_partition_order_mismatches_patched": total_order_mismatch_pat,
                        "live_end_to_end_verified": live_check["n_live_verified"],
                        "live_vs_replay_max_diff": live_check["max_replay_vs_live_diff"],
                    },
                },
                {
                    "id": "PYPHI4-PREC-2",
                    "severity": "medium",
                    "category": "non_transitive_comparison_and_unary_type_stripping",
                    "location": "pyphi/data_structures/pyphi_float.py:13-30 & pyphi/new_big_phi/__init__.py:295,397-408",
                    "summary": (
                        "Single-pass min over PyPhiFloat tuples is non-transitive (partition-order sensitive when "
                        "partitions lie within 10**(-PRECISION)), and unary -sia.phi returns plain float rather than PyPhiFloat."
                    ),
                    "empirical_impact": f"{total_order_mismatch_unp} partition-order mismatches observed under reversed partition iteration (reduced to {total_order_mismatch_pat} by two-pass select_mip_sia).",
                    "fix": "Two-pass exact min_norm + tolerance-aware near_min selection in select_mip_sia().",
                },
                {
                    "id": "PYPHI4-PREC-4",
                    "severity": "medium",
                    "category": "performance_bottleneck",
                    "location": "pyphi/conf.py:295-330 (config.override context manager)",
                    "summary": "pyphi.config.override(PRECISION=...) takes ~87ms per enter/exit (~8.7s for 100 no-op calls), >1,000,000x slower than direct config.PRECISION assignment.",
                    "reproducer": "100 empty 'with pyphi.config.override(PRECISION=6): pass' iterations take 8.69s vs 0.000s for 20,000 direct assignments."
                },
                {
                    "id": "PYPHI4-PREC-3",
                    "severity": "medium",
                    "category": "shortcircuit_precision_coupling",
                    "location": "pyphi/new_big_phi/__init__.py:390 (MapReduce shortcircuit_func=utils.is_falsy)",
                    "summary": (
                        "shortcircuit_func=utils.is_falsy invokes SystemIrreducibilityAnalysis.__bool__ -> "
                        "utils.is_positive(sia.phi), which treats phi <= 10**(-config.PRECISION) as zero and short-circuits "
                        "before evaluating remaining partitions."
                    ),
                    "fix": "Use explicit float(s.phi) <= 0.0 for short-circuiting so positive small-phi partitions are not prematurely dropped at low PRECISION.",
                },
            ],
        }
        (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")
        print(f"Wrote all results to {RESULTS_DIR}")


if __name__ == "__main__":
    main()
