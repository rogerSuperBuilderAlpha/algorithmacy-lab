"""PyPhi 4.0 (b78d0e342) Core Subsystem, Partitions, Repertoires, Relations & Metrics Audit.

Reproduces all 11 pre-registered defects (PYPHI-SPR-01..11), evaluates each
reversible in-memory patch individually and via all_patches(), runs controls
C1 (site-packages SHA-256 integrity), C2 (clean teardown), and C3 (canonical
IIT 4.0 sia() invariance), and writes results.json.

Run from repo root:
    PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m studies.pyphi_subsystem_partitions_repertoire_audit.audit
"""

import hashlib
import json
import math
import os
import pathlib
import sys
import time
import warnings

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import (
    connectivity,
    distribution,
    examples,
    metrics,
    new_big_phi,
    partition as pyphi_partition,
    relations as pyphi_relations,
)
from pyphi.conf import config
from pyphi.direction import Direction
from pyphi.models.subsystem import CauseEffectStructure

try:
    from studies.pyphi_subsystem_partitions_repertoire_audit.patches import (
        PATCH_REGISTRY,
        all_patches,
    )
except ImportError:
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    from patches import PATCH_REGISTRY, all_patches

# Deterministic, fast in-process execution
config.PARALLEL = False
config.PROGRESS_BARS = False
config.WELCOME_OFF = True


# ---------------------------------------------------------------------------
# Helpers: Control C1 (read-only site-packages/pyphi SHA-256)
# ---------------------------------------------------------------------------

def hash_pyphi_tree():
    pyphi_root = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(pyphi_root.rglob("*.py"))
    per_file = {}
    combined = hashlib.sha256()
    for p in files:
        rel = str(p.relative_to(pyphi_root))
        data = p.read_bytes()
        h = hashlib.sha256(data).hexdigest()
        per_file[rel] = h
        combined.update(rel.encode("utf-8"))
        combined.update(b":")
        combined.update(h.encode("ascii"))
        combined.update(b"\n")
    return {
        "root": str(pyphi_root),
        "file_count": len(files),
        "combined_sha256": combined.hexdigest(),
        "per_file": per_file,
    }


# ---------------------------------------------------------------------------
# Deterministic test networks (self-contained)
# ---------------------------------------------------------------------------

def make_3node_noisy_maj(eps=0.05):
    """3-node noisy MAJ ring where every node takes MAJ(all 3) -> strong ties & negative GID."""
    tpm = np.zeros((8, 3), dtype=float)
    for idx in range(8):
        s = tuple((idx >> i) & 1 for i in range(3))
        maj = 1 if sum(s) >= 2 else 0
        for j in range(3):
            tpm[idx, j] = (1.0 - eps) if maj == 1 else eps
    cm = np.ones((3, 3), dtype=int)
    return pyphi.Network(tpm, cm=cm, node_labels=("A", "B", "C"))


def make_4node_asymmetric_noisy_and_maj(eps=0.05):
    """4-node noisy network producing both negative raw sia.phi and C2 relabeling flips."""
    # Node 0: MAJ(0, 1, 2)
    # Node 1: AND(0, 2)
    # Node 2: MAJ(1, 2, 3)
    # Node 3: AND(0, 3) OR MAJ(0, 2, 3)
    tpm = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        s = tuple((idx >> i) & 1 for i in range(4))
        b0 = 1 if (s[0] + s[1] + s[2]) >= 2 else 0
        b1 = 1 if (s[0] and s[2]) else 0
        b2 = 1 if (s[1] + s[2] + s[3]) >= 2 else 0
        b3 = 1 if (s[0] + s[2] + s[3]) >= 2 else 0
        for j, b in enumerate((b0, b1, b2, b3)):
            tpm[idx, j] = (1.0 - eps) if b == 1 else eps
    cm = np.array(
        [
            [1, 1, 0, 1],
            [1, 0, 1, 0],
            [1, 1, 1, 1],
            [0, 0, 1, 1],
        ],
        dtype=int,
    )
    return pyphi.Network(tpm, cm=cm, node_labels=("N0", "N1", "N2", "N3"))


def permute_network(net, perm):
    """Relabel network nodes by permutation perm: new_node i = old_node perm[i]."""
    n = len(net.node_indices)
    old_tpm = pyphi.convert.to_2dimensional(np.asarray(net.tpm))
    new_tpm = np.zeros((2**n, n), dtype=float)
    for new_idx in range(2**n):
        new_s = tuple((new_idx >> i) & 1 for i in range(n))
        old_s = [0] * n
        for new_i, old_i in enumerate(perm):
            old_s[old_i] = new_s[new_i]
        old_idx = sum(bit << i for i, bit in enumerate(old_s))
        for new_i, old_i in enumerate(perm):
            new_tpm[new_idx, new_i] = old_tpm[old_idx, old_i]
    old_cm = net.cm
    new_cm = old_cm[np.ix_(perm, perm)]
    new_labels = tuple(net.node_labels[i] for i in perm)
    return pyphi.Network(new_tpm, cm=new_cm, node_labels=new_labels)


def permute_state(state, perm):
    return tuple(state[i] for i in perm)


def make_3node_tied_c2_network(eps=0.05):
    """3-node network with tied optimal states that breaks C2 relabeling in baseline sia()."""
    # Node 0 = XOR(1, 2), Node 1 = AND(0, 2), Node 2 = OR(0, 1)
    tpm = np.zeros((8, 3), dtype=float)
    for idx in range(8):
        s = tuple((idx >> i) & 1 for i in range(3))
        b0 = s[1] ^ s[2]
        b1 = s[0] & s[2]
        b2 = s[0] | s[1]
        for j, b in enumerate((b0, b1, b2)):
            tpm[idx, j] = (1.0 - eps) if b == 1 else eps
    cm = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], dtype=int)
    return pyphi.Network(tpm, cm=cm, node_labels=("A", "B", "C"))


def make_disconnected_2node():
    tpm = np.array([[0.5, 0.5], [0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], dtype=float)
    cm = np.zeros((2, 2), dtype=int)
    return pyphi.Network(tpm, cm=cm, node_labels=("A", "B"))


def make_symmetric_2node_ring():
    """2-node symmetric copy ring (A<-B, B<-A), deterministic, non-buggy."""
    tpm = np.array(
        [[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]], dtype=float
    )
    cm = np.array([[0, 1], [1, 0]], dtype=int)
    return pyphi.Network(tpm, cm=cm, node_labels=("A", "B"))


def make_4node_tied_pair_network():
    """4-node network with two disjoint identical 2-node copy rings -> maximal_complex tie."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        s = tuple((idx >> i) & 1 for i in range(4))
        # (0,1) copy ring, (2,3) copy ring
        b = (s[1], s[0], s[3], s[2])
        tpm[idx] = b
    cm = np.array(
        [
            [0, 1, 0, 0],
            [1, 0, 0, 0],
            [0, 0, 0, 1],
            [0, 0, 1, 0],
        ],
        dtype=int,
    )
    return pyphi.Network(tpm, cm=cm, node_labels=("A", "B", "C", "D"))


# ---------------------------------------------------------------------------
# Probe runner helper
# ---------------------------------------------------------------------------

def probe(name, fn):
    """Run a single probe. fn() must return (passed_fixed_spec: bool, detail: str)."""
    try:
        ok, detail = fn()
        return {"name": name, "ok": bool(ok), "detail": str(detail)}
    except Exception as exc:
        return {
            "name": name,
            "ok": False,
            "detail": f"{type(exc).__name__}: {exc}",
        }


# ---------------------------------------------------------------------------
# Defect probes (each returns True iff the FIXED behavior holds)
# ---------------------------------------------------------------------------

def probes_spr_01():
    """PYPHI-SPR-01: Dead-code if partitions == 'GENERAL' in new_big_phi.sia()."""
    net = examples.basic_network()
    sub = pyphi.Subsystem(net, (1, 0, 0))

    def p_non_disconnecting_filtered():
        seen = []
        orig_eval = new_big_phi.evaluate_partition

        def spy_eval(part, *args, **kwargs):
            seen.append(part)
            return orig_eval(part, *args, **kwargs)

        new_big_phi.evaluate_partition = spy_eval
        try:
            new_big_phi.sia(sub, partition_scheme="GENERAL")
        finally:
            new_big_phi.evaluate_partition = orig_eval
        non_disc = [
            p for p in seen if connectivity.is_strong(sub.apply_cut(p).proper_cm)
        ]
        # Under fixed behavior, 0 non-disconnecting partitions should be evaluated.
        return (
            len(non_disc) == 0 and len(seen) > 0,
            f"evaluated={len(seen)}, non_disconnecting={len(non_disc)}",
        )

    def p_2node_general_count():
        net2 = make_symmetric_2node_ring()
        sub2 = pyphi.Subsystem(net2, (1, 0))
        seen = []
        orig_eval = new_big_phi.evaluate_partition

        def spy_eval(part, *args, **kwargs):
            seen.append(part)
            return orig_eval(part, *args, **kwargs)

        new_big_phi.evaluate_partition = spy_eval
        try:
            new_big_phi.sia(sub2, partition_scheme="GENERAL")
        finally:
            new_big_phi.evaluate_partition = orig_eval
        # For 2-node ring, all 3 cuts in _cut_matrices(2) + CompleteGeneralKCut disconnect.
        # On 3-node full clique (with self-loops), non-disconnecting cuts exist!
        # 3-node deterministic copy ring + self-loop on node 0 (CompleteGeneralKCut has phi > 0)
        tpm3 = np.zeros((8, 3), dtype=float)
        for idx in range(8):
            s = tuple((idx >> i) & 1 for i in range(3))
            tpm3[idx] = (s[2] ^ s[0], s[0], s[1])
        cm3 = np.array([[1, 1, 0], [0, 0, 1], [1, 0, 0]], dtype=int)
        net3 = pyphi.Network(tpm3, cm=cm3, node_labels=("A", "B", "C"))
        sub3 = pyphi.Subsystem(net3, (1, 0, 1))
        seen3 = []

        def spy_eval3(part, *args, **kwargs):
            seen3.append(part)
            return orig_eval(part, *args, **kwargs)

        new_big_phi.evaluate_partition = spy_eval3
        try:
            new_big_phi.sia(sub3, partition_scheme="GENERAL")
        finally:
            new_big_phi.evaluate_partition = orig_eval
        non_disc3 = [
            p for p in seen3 if connectivity.is_strong(sub3.apply_cut(p).proper_cm)
        ]
        return (
            len(non_disc3) == 0 and len(seen3) > 0,
            f"3node_clique evaluated={len(seen3)}, non_disconnecting={len(non_disc3)}",
        )

    def p_config_general_scheme():
        old_scheme = config.SYSTEM_PARTITION_TYPE
        config.SYSTEM_PARTITION_TYPE = "GENERAL"
        seen = []
        orig_eval = new_big_phi.evaluate_partition

        def spy_eval(part, *args, **kwargs):
            seen.append(part)
            return orig_eval(part, *args, **kwargs)

        new_big_phi.evaluate_partition = spy_eval
        try:
            new_big_phi.sia(sub)
        finally:
            new_big_phi.evaluate_partition = orig_eval
            config.SYSTEM_PARTITION_TYPE = old_scheme
        non_disc = [
            p for p in seen if connectivity.is_strong(sub.apply_cut(p).proper_cm)
        ]
        return (
            len(non_disc) == 0 and len(seen) > 0,
            f"via_config evaluated={len(seen)}, non_disconnecting={len(non_disc)}",
        )

    return [
        probe("spr01_basic_network_general_filter", p_non_disconnecting_filtered),
        probe("spr01_3node_clique_general_filter", p_2node_general_count),
        probe("spr01_config_system_partition_type_general", p_config_general_scheme),
    ]


def probes_spr_02():
    """PYPHI-SPR-02: ±1e308 overflow in PMI vector & negative raw sia.phi."""
    md = metrics.distribution

    def p_pmi_zero_p():
        v = md.pointwise_mutual_information_vector(
            np.array([0.0, 0.5]), np.array([0.5, 0.5])
        )
        ok = np.all(np.isfinite(v)) and float(v[0]) == 0.0 and abs(float(v[1])) < 1e-12
        return ok, f"v={v.tolist()}"

    def p_pmi_zero_q():
        v = md.pointwise_mutual_information_vector(
            np.array([0.5, 0.5]), np.array([0.0, 0.5])
        )
        ok = np.all(np.isfinite(v)) and float(v[0]) == 0.0 and abs(float(v[1])) < 1e-12
        return ok, f"v={v.tolist()}"

    def p_gid_no_1e308():
        gid = md.generalized_intrinsic_difference(
            np.array([0.5, 0.5]), np.array([0.0, 0.5]), np.array([0.5, 0.5])
        )
        ok = np.all(np.abs(gid) < 1e10) and float(gid[0]) == 0.0
        return ok, f"gid={gid.tolist()}"

    def p_negative_sia_3node_maj():
        net = make_3node_noisy_maj(eps=0.05)
        neg_states = []
        min_phi = 0.0
        for idx in range(8):
            s = tuple((idx >> i) & 1 for i in range(3))
            sub = pyphi.Subsystem(net, s)
            res = new_big_phi.sia(sub)
            phi_val = float(res.phi)
            if phi_val < 0.0:
                neg_states.append((s, phi_val))
                min_phi = min(min_phi, phi_val)
        return (
            len(neg_states) == 0,
            f"neg_count={len(neg_states)}/8, min_phi={min_phi:.6f}",
        )

    def p_negative_sia_4node_mixed():
        net = make_4node_asymmetric_noisy_and_maj(eps=0.05)
        neg_states = []
        min_phi = 0.0
        for idx in range(16):
            s = tuple((idx >> i) & 1 for i in range(4))
            sub = pyphi.Subsystem(net, s)
            res = new_big_phi.sia(sub)
            phi_val = float(res.phi)
            if phi_val < 0.0:
                neg_states.append((s, phi_val))
                min_phi = min(min_phi, phi_val)
        return (
            len(neg_states) == 0,
            f"neg_count={len(neg_states)}/16, min_phi={min_phi:.6f}",
        )

    return [
        probe("spr02_pmi_vector_zero_p", p_pmi_zero_p),
        probe("spr02_pmi_vector_zero_q", p_pmi_zero_q),
        probe("spr02_gid_no_1e308_explosion", p_gid_no_1e308),
        probe("spr02_no_negative_sia_3node_maj", p_negative_sia_3node_maj),
        probe("spr02_no_negative_sia_4node_mixed", p_negative_sia_4node_mixed),
    ]


def probes_spr_03():
    """PYPHI-SPR-03: C2 node-relabeling asymmetries from ties[0] in intrinsic_information/sia."""
    cm3 = np.ones((3, 3), dtype=int)
    bits_zero_pos = np.array(
        [[0, 0, 1], [0, 0, 0], [1, 1, 1], [0, 0, 1], [1, 1, 0], [0, 1, 1], [0, 1, 1], [0, 1, 0]]
    )
    net_zp = pyphi.Network(
        np.where(bits_zero_pos == 1, 0.95, 0.05), cm=cm3, node_labels=("A", "B", "C")
    )
    bits_pos_pos = np.array(
        [[0, 0, 0], [1, 0, 0], [1, 0, 1], [0, 1, 1], [1, 0, 0], [1, 0, 1], [0, 1, 1], [0, 0, 1]]
    )
    net_pp = pyphi.Network(
        np.where(bits_pos_pos == 1, 0.95, 0.05), cm=cm3, node_labels=("A", "B", "C")
    )

    def check_c2_state(net, state, perm):
        pnet = permute_network(net, perm)
        pstate = permute_state(state, perm)
        phi1 = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net, state)).phi))
        phi2 = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(pnet, pstate)).phi))
        diff = abs(phi1 - phi2)
        return (
            diff <= 1e-6,
            f"state={state}, perm={perm}, phi1={phi1:.6f}, phi2={phi2:.6f}, diff={diff:.6f}",
        )

    def check_c2_raw_pos_pos():
        pnet = permute_network(net_pp, (2, 1, 0))
        state = (0, 1, 1)
        pstate = permute_state(state, (2, 1, 0))
        phi1 = float(new_big_phi.sia(pyphi.Subsystem(net_pp, state)).phi)
        phi2 = float(new_big_phi.sia(pyphi.Subsystem(pnet, pstate)).phi)
        diff = abs(phi1 - phi2)
        return (
            diff <= 1e-6 and phi1 > 0.0 and phi2 > 0.0,
            f"raw pos-pos: phi1={phi1:.6f}, phi2={phi2:.6f}, diff={diff:.6f}",
        )

    return [
        probe("spr03_c2_zero_to_pos_reverse", lambda: check_c2_state(net_zp, (0, 1, 1), (2, 1, 0))),
        probe("spr03_c2_zero_to_pos_swap01", lambda: check_c2_state(net_zp, (0, 1, 1), (1, 0, 2))),
        probe("spr03_c2_pos_to_pos_reverse_clamped", lambda: check_c2_state(net_pp, (0, 1, 1), (2, 1, 0))),
        probe("spr03_c2_pos_to_pos_reverse_raw", check_c2_raw_pos_pos),
    ]


def probes_spr_04():
    """PYPHI-SPR-04: maximal_complex() wrong default type, missing node_indices, tie order."""
    net_disc = make_disconnected_2node()

    def p_empty_default_type():
        mc = new_big_phi.maximal_complex(net_disc, (0, 0))
        ok = isinstance(mc, new_big_phi.SystemIrreducibilityAnalysis) and not isinstance(
            mc, new_big_phi.PhiStructure
        )
        return ok, f"type={type(mc).__name__}"

    def p_empty_node_indices_attr():
        mc = new_big_phi.maximal_complex(net_disc, (0, 0))
        ni = mc.node_indices
        return ni is not None and len(ni) == 0, f"node_indices={ni}"

    def p_null_phi_structure_node_indices():
        nps = new_big_phi.NullPhiStructure()
        ni = nps.node_indices
        nl = nps.node_labels
        return True, f"node_indices={ni}, node_labels={nl}"

    def p_tie_relabeling_invariant():
        net = make_4node_tied_pair_network()
        perm = (3, 2, 1, 0)
        pnet = permute_network(net, perm)
        state = (1, 0, 1, 0)
        pstate = permute_state(state, perm)
        mc1 = new_big_phi.maximal_complex(net, state)
        mc2 = new_big_phi.maximal_complex(pnet, pstate)
        labs1 = set(mc1.node_labels.coerce_to_labels(mc1.node_indices))
        labs2 = set(mc2.node_labels.coerce_to_labels(mc2.node_indices))
        return labs1 == labs2, f"orig={sorted(labs1)}, reversed={sorted(labs2)}"

    return [
        probe("spr04_maximal_complex_default_is_sia", p_empty_default_type),
        probe("spr04_maximal_complex_empty_has_node_indices", p_empty_node_indices_attr),
        probe("spr04_null_phi_structure_inherits_node_indices", p_null_phi_structure_node_indices),
        probe("spr04_maximal_complex_tie_relabeling_invariant", p_tie_relabeling_invariant),
    ]


def probes_spr_05():
    """PYPHI-SPR-05: SIA.to_json() _ties KeyError & NullSIA/SIA repr() crashes."""
    net_disc = make_disconnected_2node()
    net_ring = make_symmetric_2node_ring()

    def p_null_sia_to_json():
        ns = new_big_phi.NullSystemIrreducibilityAnalysis(
            node_indices=(0, 1), node_labels=net_disc.node_labels
        )
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            d = ns.to_json()
        return isinstance(d, dict) and "_ties" not in d, f"keys={len(d)}"

    def p_eval_partition_to_json():
        sub = pyphi.Subsystem(net_ring, (1, 0))
        ss = new_big_phi.system_intrinsic_information(sub)
        part = list(pyphi_partition.system_partitions(sub.node_indices))[0]
        ev = new_big_phi.evaluate_partition(part, sub, ss)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            d = ev.to_json()
        return isinstance(d, dict) and "_ties" not in d, f"keys={len(d)}"

    def p_null_sia_repr_no_labels():
        ns = new_big_phi.NullSystemIrreducibilityAnalysis()
        r = repr(ns)
        return isinstance(r, str) and len(r) > 0, f"len={len(r)}"

    def p_null_sia_repr_with_system_state():
        # Trigger NO_CAUSE/NO_EFFECT short-circuit NullSIA with system_state != None
        tpm = np.full((4, 2), 0.5, dtype=float)
        cm = np.ones((2, 2), dtype=int)
        net = pyphi.Network(tpm, cm=cm, node_labels=("A", "B"))
        sub = pyphi.Subsystem(net, (0, 0))
        ns = new_big_phi.sia(sub)
        r = repr(ns)
        return isinstance(r, str) and "NO_CAUSE" in r, f"len={len(r)}"

    def p_sia_repr_enum_reasons():
        sub = pyphi.Subsystem(net_ring, (1, 0))
        res = new_big_phi.sia(sub)
        res.reasons = [new_big_phi.ShortCircuitConditions.NO_VALID_PARTITIONS]
        r = repr(res)
        return isinstance(r, str) and "NO_VALID_PARTITIONS" in r, f"len={len(r)}"

    return [
        probe("spr05_null_sia_to_json_no_ties_keyerror", p_null_sia_to_json),
        probe("spr05_evaluate_partition_to_json_no_ties_keyerror", p_eval_partition_to_json),
        probe("spr05_null_sia_repr_node_labels_none", p_null_sia_repr_no_labels),
        probe("spr05_null_sia_repr_with_system_state", p_null_sia_repr_with_system_state),
        probe("spr05_sia_repr_with_enum_reasons", p_sia_repr_enum_reasons),
    ]


def probes_spr_06():
    """PYPHI-SPR-06: _cut_matrices(n, symmetric=True) asymmetry & complete_partition((), ())."""

    def check_sym(n):
        mats = list(pyphi_partition._cut_matrices(n, symmetric=True))
        asym = sum(1 for m in mats if not np.array_equal(m, m.T))
        expected = 2 ** (n * (n - 1) // 2) - 1
        return (
            asym == 0 and len(mats) == expected,
            f"n={n}, total={len(mats)}, asymmetric={asym}",
        )

    def p_general_bidirectional_n4():
        cuts = list(pyphi_partition.general_bidirectional((0, 1, 2, 3)))
        # Skip CompleteGeneralKCut (index 0)
        asym = sum(
            1 for c in cuts[1:] if not np.array_equal(c.cut_matrix(4), c.cut_matrix(4).T)
        )
        return asym == 0, f"n=4 cuts={len(cuts)-1}, asymmetric={asym}"

    def p_complete_partition_empty():
        cp = pyphi_partition.complete_partition((), ())
        return isinstance(cp, pyphi_partition.CompletePartition), f"cp={cp}"

    return [
        probe("spr06_cut_matrices_sym_n4", lambda: check_sym(4)),
        probe("spr06_cut_matrices_sym_n5", lambda: check_sym(5)),
        probe("spr06_general_bidirectional_n4_symmetric", p_general_bidirectional_n4),
        probe("spr06_complete_partition_empty", p_complete_partition_empty),
    ]


def probes_spr_07():
    """PYPHI-SPR-07: Subsystem.intrinsic_information() non-GID crash & all_distinctions(**kwargs)."""
    net = examples.basic_network()
    sub = pyphi.Subsystem(net, (1, 0, 0))

    def p_ii_iit4_small_phi():
        ss = sub.intrinsic_information(
            Direction.CAUSE,
            mechanism=(0,),
            purview=(1, 2),
            repertoire_distance="IIT_4.0_SMALL_PHI",
        )
        return math.isfinite(float(ss.intrinsic_information)), f"ii={float(ss.intrinsic_information):.6f}"

    def p_ii_apmi():
        ss = sub.intrinsic_information(
            Direction.EFFECT,
            mechanism=(0,),
            purview=(1, 2),
            repertoire_distance="APMI",
        )
        return math.isfinite(float(ss.intrinsic_information)), f"ii={float(ss.intrinsic_information):.6f}"

    def p_ii_no_abs():
        ss = sub.intrinsic_information(
            Direction.CAUSE,
            mechanism=(0, 1),
            purview=(1, 2),
            repertoire_distance="IIT_4.0_SMALL_PHI_NO_ABSOLUTE_VALUE",
        )
        return math.isfinite(float(ss.intrinsic_information)), f"ii={float(ss.intrinsic_information):.6f}"

    def p_all_distinctions_kwargs():
        net2 = make_symmetric_2node_ring()
        sub2 = pyphi.Subsystem(net2, (1, 0))
        ces = sub2.all_distinctions(purviews=((0,), (1,), (0, 1)))
        return isinstance(ces, CauseEffectStructure), f"len={len(ces)}"

    return [
        probe("spr07_intrinsic_information_iit4_small_phi", p_ii_iit4_small_phi),
        probe("spr07_intrinsic_information_apmi", p_ii_apmi),
        probe("spr07_intrinsic_information_no_abs", p_ii_no_abs),
        probe("spr07_all_distinctions_forwards_kwargs", p_all_distinctions_kwargs),
    ]


def probes_spr_08():
    """PYPHI-SPR-08: distribution.unflatten(), independent(), purview_size(None)."""

    def p_unflatten_le():
        orig = np.array([[[0.1, 0.2]], [[0.3, 0.4]]])  # shape (2, 1, 2), purview=(0, 2), N=3
        flat = distribution.flatten(orig, big_endian=False)
        back = distribution.unflatten(flat, (0, 2), 3, big_endian=False)
        return back.shape == (2, 1, 2) and np.allclose(orig, back), f"shape={back.shape}"

    def p_unflatten_be():
        orig = np.array([[[0.1, 0.2]], [[0.3, 0.4]]])
        flat = distribution.flatten(orig, big_endian=True)
        back = distribution.unflatten(flat, (0, 2), 3, big_endian=True)
        return back.shape == (2, 1, 2) and np.allclose(orig, back), f"shape={back.shape}"

    def p_unflatten_none():
        res = distribution.unflatten(None, (0,), 2)
        return res is None, f"res={res}"

    def p_independent_float_noise():
        # Exact product distribution with IEEE-754 rounding in marginals
        p = np.array([1.0 / 3.0, 2.0 / 3.0]).reshape(2, 1, 1)
        q = np.array([1.0 / 7.0, 6.0 / 7.0]).reshape(1, 2, 1)
        r = np.array([0.3, 0.7]).reshape(1, 1, 2)
        prod = p * q * r
        ok = bool(distribution.independent(prod))
        return ok, f"independent={ok}"

    def p_independent_0d():
        arr = np.array(1.0)
        ok = bool(distribution.independent(arr))
        return ok, f"independent_0d={ok}"

    def p_purview_size_none():
        sz = distribution.purview_size(None)
        return sz == 0, f"purview_size(None)={sz}"

    return [
        probe("spr08_unflatten_little_endian_roundtrip", p_unflatten_le),
        probe("spr08_unflatten_big_endian_roundtrip", p_unflatten_be),
        probe("spr08_unflatten_none", p_unflatten_none),
        probe("spr08_independent_exact_product_float_noise", p_independent_float_noise),
        probe("spr08_independent_0d_array", p_independent_0d),
        probe("spr08_purview_size_none", p_purview_size_none),
    ]


def probes_spr_09():
    """PYPHI-SPR-09: RelationFace JSON & ordering, empty RelationFace/Relation, AnalyticalRelations.to_json()."""
    RF = pyphi_relations.RelationFace
    Rel = pyphi_relations.Relation
    AR = pyphi_relations.AnalyticalRelations

    def p_rf_json_roundtrip():
        f = RF(["a", "b"], phi=0.75)
        d = f.to_json()
        f2 = RF.from_json(d)
        return f2 == f and float(f2.phi) == 0.75, f"data={d}, phi2={f2.phi}"

    def p_rf_ordering_phi_consistent():
        # f1 is a SUPERSET of f2, yet f1.phi < f2.phi!
        # In baseline, f1 < f2 is True (phi), but f1 <= f2 is False (frozenset subset)!
        f1 = RF(["a", "b"], phi=0.25)
        f2 = RF(["a"], phi=0.75)
        ok = (f1 < f2) and (f1 <= f2) and (f2 > f1) and (f2 >= f1)
        return (
            ok,
            f"lt={f1 < f2}, le={f1 <= f2}, gt={f2 > f1}, ge={f2 >= f1}",
        )

    def p_rf_empty_overlap():
        f = RF([], phi=0.0)
        return f.overlap == set() and f.congruent_overlap == set(), f"overlap={f.overlap}"

    def p_rel_empty_purview_phi():
        r = Rel([])
        return r.purview == set() and float(r.phi) == 0.0, f"purview={r.purview}, phi={r.phi}"

    def p_analytical_relations_to_json():
        ar = AR(CauseEffectStructure([]))
        d = ar.to_json()
        return (
            isinstance(d, dict) and d.get("num_relations") == 0 and d.get("sum_phi") == 0.0,
            f"keys={list(d.keys())}",
        )

    return [
        probe("spr09_relation_face_json_roundtrip", p_rf_json_roundtrip),
        probe("spr09_relation_face_phi_total_ordering", p_rf_ordering_phi_consistent),
        probe("spr09_relation_face_empty_overlap", p_rf_empty_overlap),
        probe("spr09_relation_empty_purview_phi", p_rel_empty_purview_phi),
        probe("spr09_analytical_relations_to_json", p_analytical_relations_to_json),
    ]


def probes_spr_10():
    """PYPHI-SPR-10: psq2/mp2q len(p)->p.size & 0/0 NaN, intrinsic_difference q=0, _hamming_matrix(-1)."""
    md = metrics.distribution

    def p_psq2_2d_matches_1d():
        p1 = np.array([0.4, 0.3, 0.2, 0.1])
        q1 = np.array([0.25, 0.25, 0.25, 0.25])
        d1 = md.psq2(p1, q1)
        d2 = md.psq2(p1.reshape(2, 2), q1.reshape(2, 2))
        return abs(d1 - d2) < 1e-12, f"1d={d1:.6f}, 2d={d2:.6f}"

    def p_mp2q_2d_matches_1d():
        p1 = np.array([0.4, 0.3, 0.2, 0.1])
        q1 = np.array([0.25, 0.25, 0.25, 0.25])
        d1 = md.mp2q(p1, q1)
        d2 = md.mp2q(p1.reshape(2, 2), q1.reshape(2, 2))
        return abs(d1 - d2) < 1e-12, f"1d={d1:.6f}, 2d={d2:.6f}"

    def p_mp2q_zero_zero_no_nan():
        p = np.array([0.0, 1.0])
        val = md.mp2q(p, p)
        return math.isfinite(val) and abs(val) < 1e-12, f"mp2q([0,1],[0,1])={val}"

    def p_id_zero_q_returns_zero():
        # Docstring: p_i * log2(p_i / q_i) = 0 when p_i == 0 or q_i == 0
        p = np.array([0.5, 0.5])
        q = np.array([0.0, 1.0])
        val = md.intrinsic_difference(p, q)
        return math.isfinite(val) and abs(val - 0.0) < 1e-12, f"id={val}"

    def p_hamming_negative_raises():
        try:
            m = md._hamming_matrix(-1)
            return False, f"returned shape={m.shape} instead of ValueError"
        except ValueError as e:
            return True, f"raised ValueError: {e}"

    return [
        probe("spr10_psq2_2d_matches_1d", p_psq2_2d_matches_1d),
        probe("spr10_mp2q_2d_matches_1d", p_mp2q_2d_matches_1d),
        probe("spr10_mp2q_0_over_0_no_nan", p_mp2q_zero_zero_no_nan),
        probe("spr10_intrinsic_difference_q_zero_spec", p_id_zero_q_returns_zero),
        probe("spr10_hamming_matrix_negative_raises", p_hamming_negative_raises),
    ]


def probes_spr_11():
    """PYPHI-SPR-11: metrics.ces.emd() calls EMD.compute instead of _emd(), and _emd() negative mass."""
    mces = metrics.ces

    class _MockSub:
        def __init__(self, null_c):
            self.null_concept = null_c

    class _MockMice:
        def __init__(self, purview):
            self.purview = purview

    class _MockConcept:
        def __init__(self, name, phi, rep):
            self.name = name
            self.phi = phi
            self._rep = rep
            self.cause = _MockMice((0,))
            self.effect = _MockMice((0,))
            self.subsystem = None

        def emd_eq(self, other):
            return self.name == other.name

        def expand_cause_repertoire(self, purview):
            return self._rep

        def expand_effect_repertoire(self, purview):
            return self._rep

    def make_pair(phi1, phi2):
        null_c = _MockConcept("null", 0.0, np.array([0.5, 0.5]))
        sub = _MockSub(null_c)
        c1 = _MockConcept("c1", phi1, np.array([0.9, 0.1]))
        c2 = _MockConcept("c2", phi2, np.array([0.2, 0.8]))
        c1.subsystem = sub
        c2.subsystem = sub
        return [c1], [c2]

    def run_with_mock_emd(C1, C2):
        orig_compute = mces.distribution.EMD.compute
        old_rd = config.REPERTOIRE_DISTANCE
        config.REPERTOIRE_DISTANCE = "L1"
        captured = {}

        def mock_compute(d1, d2, dist_mat):
            captured["d1"] = d1
            captured["d2"] = d2
            captured["shape"] = dist_mat.shape
            return float(np.abs(d1 - d2).sum() * 0.5)

        mces.distribution.EMD.compute = mock_compute
        try:
            val = mces.emd(C1, C2)
            return val, captured
        finally:
            mces.distribution.EMD.compute = orig_compute
            config.REPERTOIRE_DISTANCE = old_rd

    def p_emd_calls__emd():
        C1, C2 = make_pair(0.8, 0.3)
        val, cap = run_with_mock_emd(C1, C2)
        ok = (
            math.isfinite(val)
            and cap.get("shape") == (3, 3)
            and np.all(cap["d1"] >= 0)
            and np.all(cap["d2"] >= 0)
        )
        return ok, f"val={val}, shape={cap.get('shape')}, d1={cap.get('d1')}, d2={cap.get('d2')}"

    def p_emd_sum_d2_gt_d1_nonnegative():
        C1, C2 = make_pair(0.2, 0.9)
        val, cap = run_with_mock_emd(C1, C2)
        ok = (
            math.isfinite(val)
            and np.all(cap["d1"] >= 0)
            and np.all(cap["d2"] >= 0)
            and abs(float(cap["d1"].sum()) - float(cap["d2"].sum())) < 1e-12
        )
        return ok, f"val={val}, d1={cap.get('d1')}, d2={cap.get('d2')}"

    def p_ces_distance_emd_dispatch():
        C1, C2 = make_pair(0.6, 0.4)
        orig_compute = mces.distribution.EMD.compute
        old_rd = config.REPERTOIRE_DISTANCE
        config.REPERTOIRE_DISTANCE = "L1"
        captured = {}

        def mock_compute(d1, d2, dist_mat):
            captured["shape"] = dist_mat.shape
            return float(np.abs(d1 - d2).sum() * 0.5)

        mces.distribution.EMD.compute = mock_compute
        try:
            val = mces.ces_distance(C1, C2, measure="EMD")
            return math.isfinite(val) and captured.get("shape") == (3, 3), f"val={val}, shape={captured.get('shape')}"
        finally:
            mces.distribution.EMD.compute = orig_compute
            config.REPERTOIRE_DISTANCE = old_rd

    return [
        probe("spr11_ces_emd_invokes__emd_with_distance_matrix", p_emd_calls__emd),
        probe("spr11_ces__emd_nonnegative_when_sum_d2_gt_sum_d1", p_emd_sum_d2_gt_d1_nonnegative),
        probe("spr11_ces_distance_emd_dispatch", p_ces_distance_emd_dispatch),
    ]


DEFECT_PROBES = {
    "PYPHI-SPR-01": probes_spr_01,
    "PYPHI-SPR-02": probes_spr_02,
    "PYPHI-SPR-03": probes_spr_03,
    "PYPHI-SPR-04": probes_spr_04,
    "PYPHI-SPR-05": probes_spr_05,
    "PYPHI-SPR-06": probes_spr_06,
    "PYPHI-SPR-07": probes_spr_07,
    "PYPHI-SPR-08": probes_spr_08,
    "PYPHI-SPR-09": probes_spr_09,
    "PYPHI-SPR-10": probes_spr_10,
    "PYPHI-SPR-11": probes_spr_11,
}


# ---------------------------------------------------------------------------
# Control C3: Canonical non-buggy IIT 4.0 sia() invariance
# ---------------------------------------------------------------------------

def make_c3_canonical_cases():
    """Canonical non-buggy, non-tied networks where baseline sia.phi >= 0 and has unique state."""
    cases = []

    # 1. pyphi.examples.basic_network() across all reachable states
    net_basic = examples.basic_network()
    for idx in range(8):
        s = tuple((idx >> i) & 1 for i in range(3))
        try:
            pyphi.Subsystem(net_basic, s)
            cases.append(("examples.basic_network", net_basic, s))
        except pyphi.exceptions.StateUnreachableError:
            pass

    # 2. 2-node deterministic copy ring across all 4 states
    net_ring2 = make_symmetric_2node_ring()
    for idx in range(4):
        s = tuple((idx >> i) & 1 for i in range(2))
        cases.append(("2node_copy_ring", net_ring2, s))

    # 3. 3-node deterministic copy ring (0<-2, 1<-0, 2<-1) across all 8 states
    tpm3 = np.zeros((8, 3), dtype=float)
    for idx in range(8):
        s = tuple((idx >> i) & 1 for i in range(3))
        tpm3[idx] = (s[2], s[0], s[1])
    cm3 = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], dtype=int)
    net_ring3 = pyphi.Network(tpm3, cm=cm3, node_labels=("A", "B", "C"))
    for idx in range(8):
        s = tuple((idx >> i) & 1 for i in range(3))
        cases.append(("3node_copy_ring", net_ring3, s))

    # 4. 3-node noisy copy ring (eps=0.10) across all 8 states
    tpm3n = np.where(tpm3 == 1.0, 0.90, 0.10)
    net_ring3n = pyphi.Network(tpm3n, cm=cm3, node_labels=("A", "B", "C"))
    for idx in range(8):
        s = tuple((idx >> i) & 1 for i in range(3))
        cases.append(("3node_noisy_ring_010", net_ring3n, s))

    # 5. 4-node deterministic copy ring (0<-3, 1<-0, 2<-1, 3<-2) across all 16 states
    tpm4 = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        s = tuple((idx >> i) & 1 for i in range(4))
        tpm4[idx] = (s[3], s[0], s[1], s[2])
    cm4 = np.array(
        [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0]], dtype=int
    )
    net_ring4 = pyphi.Network(tpm4, cm=cm4, node_labels=("A", "B", "C", "D"))
    for idx in range(16):
        s = tuple((idx >> i) & 1 for i in range(4))
        cases.append(("4node_copy_ring", net_ring4, s))

    return cases


def run_c3_invariance():
    cases = make_c3_canonical_cases()
    baseline_results = []
    for label, net, state in cases:
        sub = pyphi.Subsystem(net, state)
        res = new_big_phi.sia(sub)
        baseline_results.append((label, state, float(res.phi), repr(res.partition)))

    patched_results = []
    with all_patches():
        for label, net, state in cases:
            sub = pyphi.Subsystem(net, state)
            res = new_big_phi.sia(sub)
            patched_results.append((label, state, float(res.phi), repr(res.partition)))

    max_abs_diff = 0.0
    identical_cuts = 0
    mismatches = []
    for (l1, s1, p1, c1), (l2, s2, p2, c2) in zip(baseline_results, patched_results):
        diff = abs(p1 - p2)
        max_abs_diff = max(max_abs_diff, diff)
        if c1 == c2:
            identical_cuts += 1
        if diff > 1e-12 or c1 != c2:
            mismatches.append(
                {"network": l1, "state": list(s1), "phi_base": p1, "phi_patched": p2, "cut_match": c1 == c2}
            )
    return {
        "total_cases": len(cases),
        "identical_phi_cases": sum(
            1 for (_, _, p1, _), (_, _, p2, _) in zip(baseline_results, patched_results) if abs(p1 - p2) <= 1e-12
        ),
        "identical_cuts": identical_cuts,
        "max_abs_delta_phi": max_abs_diff,
        "mismatches": mismatches,
        "passed": len(mismatches) == 0 and max_abs_diff == 0.0,
    }


# ---------------------------------------------------------------------------
# Main audit driver
# ---------------------------------------------------------------------------

def main():
    t0 = time.perf_counter()

    # Control C1 (before)
    c1_before = hash_pyphi_tree()

    # 1. Baseline probes (unmodified PyPhi 4.0)
    baseline = {}
    for defect_id, probe_fn in DEFECT_PROBES.items():
        baseline[defect_id] = probe_fn()

    # 2. Individual patches + immediate teardown check (Control C2 per patch)
    individual = {}
    teardown_individual = {}
    for defect_id, probe_fn in DEFECT_PROBES.items():
        with PATCH_REGISTRY[defect_id]():
            individual[defect_id] = probe_fn()
        teardown_individual[defect_id] = probe_fn()

    # 3. Combined all_patches() + teardown check
    combined = {}
    with all_patches():
        for defect_id, probe_fn in DEFECT_PROBES.items():
            combined[defect_id] = probe_fn()

    teardown_all = {}
    for defect_id, probe_fn in DEFECT_PROBES.items():
        teardown_all[defect_id] = probe_fn()

    # 4. Control C3 (canonical IIT 4.0 sia() invariance)
    c3 = run_c3_invariance()

    # Control C1 (after)
    c1_after = hash_pyphi_tree()
    modified_files = [
        rel
        for rel, h in c1_before["per_file"].items()
        if c1_after["per_file"].get(rel) != h
    ]
    c1 = {
        "file_count": c1_before["file_count"],
        "before_sha256": c1_before["combined_sha256"],
        "after_sha256": c1_after["combined_sha256"],
        "modified_files": len(modified_files),
        "passed": len(modified_files) == 0
        and c1_before["combined_sha256"] == c1_after["combined_sha256"],
    }

    # Tally probes
    total_probes = sum(len(v) for v in baseline.values())
    baseline_reproduced = sum(
        1 for v in baseline.values() for p in v if not p["ok"]
    )
    individual_fixed = sum(
        1 for v in individual.values() for p in v if p["ok"]
    )
    combined_fixed = sum(
        1 for v in combined.values() for p in v if p["ok"]
    )
    teardown_ind_restored = sum(
        1 for v in teardown_individual.values() for p in v if not p["ok"]
    )
    teardown_all_restored = sum(
        1 for v in teardown_all.values() for p in v if not p["ok"]
    )
    teardown_mismatches = (total_probes - teardown_ind_restored) + (
        total_probes - teardown_all_restored
    )
    c2 = {
        "total_probes": total_probes,
        "individual_teardown_restored": teardown_ind_restored,
        "all_patches_teardown_restored": teardown_all_restored,
        "teardown_mismatches": teardown_mismatches,
        "passed": teardown_mismatches == 0,
    }

    defects_reproduced = sum(
        1 for v in baseline.values() if all(not p["ok"] for p in v)
    )
    defects_fixed_ind = sum(
        1 for v in individual.values() if all(p["ok"] for p in v)
    )
    defects_fixed_all = sum(
        1 for v in combined.values() if all(p["ok"] for p in v)
    )

    h1_ok = baseline_reproduced == total_probes and defects_reproduced == len(DEFECT_PROBES)
    h2_ok = individual_fixed == total_probes and defects_fixed_ind == len(DEFECT_PROBES)
    h3_ok = combined_fixed == total_probes and defects_fixed_all == len(DEFECT_PROBES)
    h4_ok = all(p["ok"] for p in combined["PYPHI-SPR-02"]) and all(
        p["ok"] for p in combined["PYPHI-SPR-03"]
    )
    h5_ok = (
        all(p["ok"] for p in combined["PYPHI-SPR-06"])
        and all(p["ok"] for p in combined["PYPHI-SPR-08"])
        and all(p["ok"] for p in combined["PYPHI-SPR-10"])
    )
    h6_ok = c1["passed"] and c2["passed"] and c3["passed"]

    elapsed = time.perf_counter() - t0

    results = {
        "study": "pyphi_subsystem_partitions_repertoire_audit",
        "pyphi_version": __import__("importlib.metadata").metadata.version("pyphi"),
        "runtime_seconds": round(elapsed, 3),
        "summary": {
            "total_defects": len(DEFECT_PROBES),
            "defects_reproduced": defects_reproduced,
            "defects_fixed_individual": defects_fixed_ind,
            "defects_fixed_all_patches": defects_fixed_all,
            "total_probes": total_probes,
            "baseline_reproduced": baseline_reproduced,
            "individual_fixed": individual_fixed,
            "combined_fixed": combined_fixed,
        },
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "hypotheses": {
            "H1": "SUPPORTED" if h1_ok else "REFUTED",
            "H2": "SUPPORTED" if h2_ok else "REFUTED",
            "H3": "SUPPORTED" if h3_ok else "REFUTED",
            "H4": "SUPPORTED" if h4_ok else "REFUTED",
            "H5": "SUPPORTED" if h5_ok else "REFUTED",
            "H6": "SUPPORTED" if h6_ok else "REFUTED",
        },
        "defects": {
            did: {
                "baseline": baseline[did],
                "individual": individual[did],
                "all_patches": combined[did],
            }
            for did in DEFECT_PROBES
        },
    }

    out_path = pathlib.Path(__file__).resolve().parent / "results.json"
    out_path.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")

    print(
        f"DEFECTS baseline={defects_reproduced}/{len(DEFECT_PROBES)} "
        f"individual={defects_fixed_ind}/{len(DEFECT_PROBES)} "
        f"all_patches={defects_fixed_all}/{len(DEFECT_PROBES)}"
    )
    print(
        f"PROBES baseline_reproduced={baseline_reproduced}/{total_probes} "
        f"individual_fixed={individual_fixed}/{total_probes} "
        f"all_patches_fixed={combined_fixed}/{total_probes}"
    )
    print(
        f"C1 files={c1['file_count']} modified={c1['modified_files']} "
        f"sha256={c1['before_sha256'][:16]} PASS={c1['passed']}"
    )
    print(
        f"C2 teardown_restored_ind={c2['individual_teardown_restored']}/{total_probes} "
        f"teardown_restored_all={c2['all_patches_teardown_restored']}/{total_probes} "
        f"mismatches={c2['teardown_mismatches']} PASS={c2['passed']}"
    )
    print(
        f"C3 cases={c3['total_cases']} identical_phi={c3['identical_phi_cases']}/{c3['total_cases']} "
        f"identical_cuts={c3['identical_cuts']}/{c3['total_cases']} "
        f"max_abs_delta_phi={c3['max_abs_delta_phi']:.6f} PASS={c3['passed']}"
    )
    for hid, verdict in results["hypotheses"].items():
        print(f"{hid}: {verdict}")
    print(f"RUNTIME: {elapsed:.2f}s")

    # Print any unexpected failures for inspection
    for did in DEFECT_PROBES:
        for p in baseline[did]:
            if p["ok"]:
                print(f"  [BASE_UNEXPECTED_OK] {did} {p['name']}: {p['detail']}")
        for p in individual[did]:
            if not p["ok"]:
                print(f"  [IND_FAIL] {did} {p['name']}: {p['detail']}")
        for p in combined[did]:
            if not p["ok"]:
                print(f"  [ALL_FAIL] {did} {p['name']}: {p['detail']}")
    if c3["mismatches"]:
        print("  [C3_MISMATCHES]:", c3["mismatches"][:5])


if __name__ == "__main__":
    main()
