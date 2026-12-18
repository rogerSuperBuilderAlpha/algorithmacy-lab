"""Dedicated PyPhi 4.0 upstream software-engineering audit:
network.py, node.py, connectivity.py, convert.py, validate.py, timescale.py, utils.py.

Never modifies any file under site-packages/pyphi/. All fixes are verified via
reversible in-memory context managers in patches.py.
"""

from __future__ import annotations

import argparse
import csv
import glob
import hashlib
import json
import os
import sys
import time
import warnings
from pathlib import Path
from typing import Any, Callable

import numpy as np
from scipy.sparse.csgraph import connected_components

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import pyphi
from pyphi import connectivity, convert, jsonify, network, node, timescale, utils, validate
from pyphi.macro import CoarseGrain
from pyphi.new_big_phi import sia as sia_iit4

pyphi.config.PROGRESS_BARS = False

# Allow running both as script and via python -m studies...study
THIS_DIR = Path(__file__).resolve().parent
if str(THIS_DIR) not in sys.path:
    sys.path.insert(0, str(THIS_DIR))

from patches import PATCH_BY_ID, PATCHED_TARGETS, all_patches, get_raw_attr


RESULTS_DIR = THIS_DIR / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def hash_pyphi_tree() -> dict[str, str]:
    pyphi_root = Path(pyphi.__file__).resolve().parent
    files = sorted(glob.glob(str(pyphi_root / "**" / "*.py"), recursive=True))
    out: dict[str, str] = {}
    for fp in files:
        rel = os.path.relpath(fp, pyphi_root)
        h = hashlib.sha256()
        with open(fp, "rb") as f:
            h.update(f.read())
        out[rel] = h.hexdigest()
    return out


def _exact_bipartite_reducible(cm: np.ndarray) -> bool:
    r, c = cm.shape
    if r == 0 or c == 0:
        return True
    adj = np.zeros((r + c, r + c), dtype=int)
    nz = (cm != 0).astype(int)
    adj[:r, r:] = nz
    adj[r:, :r] = nz.T
    n_comp, _ = connected_components(adj, directed=False)
    return bool(n_comp > 1)


def _raises(exc_types, fn: Callable[[], Any]) -> tuple[bool, str]:
    try:
        val = fn()
        return False, f"returned {val!r}"
    except exc_types as e:
        return True, f"{type(e).__name__}: {e}"
    except Exception as e:
        return False, f"unexpected {type(e).__name__}: {e}"


def build_probes() -> list[dict[str, Any]]:
    """Build >= 100 structured probes across PYPHI-NVCT-01..11."""
    probes: list[dict[str, Any]] = []

    def add(
        probe_id: str,
        defect_id: str,
        module: str,
        location: str,
        severity: str,
        kind: str,
        description: str,
        fn: Callable[[], tuple[bool, str]],
    ) -> None:
        probes.append({
            "probe_id": probe_id,
            "defect_id": defect_id,
            "module": module,
            "location": location,
            "severity": severity,
            "kind": kind,
            "description": description,
            "fn": fn,
        })

    # ------------------------------------------------------------------
    # PYPHI-NVCT-01: pyphi/timescale.py
    # ------------------------------------------------------------------
    for idx, (name, mat, exp) in enumerate([
        ("dense_ones_4x4", np.ones((4, 4)), False),
        ("dense_half_4x4", np.array([[1, 1, 0, 0]] * 4, dtype=float), False),
        ("dense_eye_4x4", np.eye(4), False),
        ("dense_diag_8x8", np.eye(8), False),
        ("sparse_1_of_100", np.diag([1] + [0] * 9), True),
        ("sparse_2_of_100", np.diag([1, 1] + [0] * 8), True),
        ("sparse_5_of_100", np.diag([1] * 5 + [0] * 5), True),
        ("sparse_all_zero_4x4", np.zeros((4, 4)), True),
    ], 1):
        def _mk(m=mat, e=exp):
            def _run():
                got = bool(timescale.sparse(m, threshold=0.1))
                return got is e, f"got={got}, expected={e}, density={float(np.sum(m>0))/m.size:.3f}"
            return _run
        add(f"NVCT01-P{idx:02d}", "PYPHI-NVCT-01", "pyphi/timescale.py", "timescale.py:10-11",
            "Critical", "defect", f"sparse({name}, 0.1) == {exp}", _mk())

    def _p01_empty():
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            got = bool(timescale.sparse(np.zeros((0, 0))))
            warned = len(w) > 0
        return (got is True and not warned), f"got={got}, warnings={len(w)}"
    add("NVCT01-P09", "PYPHI-NVCT-01", "pyphi/timescale.py", "timescale.py:10-11",
        "Critical", "defect", "sparse(0x0) returns True without RuntimeWarning", _p01_empty)

    def _p01_run_tpm_checks_sbs():
        sbn2_dense = np.full((4, 2), 0.5)
        called = {"sparse": 0, "dense": 0}
        orig_st, orig_dt = timescale.sparse_time, timescale.dense_time
        def _st(m, t):
            called["sparse"] += 1
            return orig_st(m, t)
        def _dt(m, t):
            called["dense"] += 1
            return orig_dt(m, t)
        timescale.sparse_time, timescale.dense_time = _st, _dt
        try:
            _ = timescale.run_tpm(sbn2_dense, 2)
        finally:
            timescale.sparse_time, timescale.dense_time = orig_st, orig_dt
        return called["dense"] == 1 and called["sparse"] == 0, f"called={called}"
    add("NVCT01-P10", "PYPHI-NVCT-01", "pyphi/timescale.py", "timescale.py:33-38",
        "Critical", "defect", "run_tpm dispatches 100%-dense 2-node TPM to dense_time (not sparse_time)", _p01_run_tpm_checks_sbs)

    def _p01_run_tpm_invalid_ts():
        sbn2 = np.array([[0., 0.], [0., 1.], [1., 0.], [1., 1.]])
        ok0, d0 = _raises(ValueError, lambda: timescale.run_tpm(sbn2, 0))
        okf, df = _raises(ValueError, lambda: timescale.run_tpm(sbn2, 1.5))
        return ok0 and okf, f"ts=0:({ok0},{d0}); ts=1.5:({okf},{df})"
    add("NVCT01-P11", "PYPHI-NVCT-01", "pyphi/timescale.py", "timescale.py:23-38",
        "Critical", "defect", "run_tpm rejects time_scale=0 and time_scale=1.5 with ValueError", _p01_run_tpm_invalid_ts)

    for idx, t_pow in enumerate([33, 40, 64, 100], 12):
        def _mk_cm(tp=t_pow):
            def _run():
                cm4 = np.ones((4, 4), dtype=int)
                out = timescale.run_cm(cm4, tp)
                ok = bool(np.array_equal(out, cm4))
                return ok, f"t={tp}, min={out.min()}, max={out.max()}"
            return _run
        add(f"NVCT01-P{idx:02d}", "PYPHI-NVCT-01", "pyphi/timescale.py", "timescale.py:51-54",
            "Critical", "defect", f"run_cm(ones_4x4_int, {t_pow}) preserves all-ones without int64 overflow", _mk_cm())

    # ------------------------------------------------------------------
    # PYPHI-NVCT-02: pyphi/network.py + pyphi/utils.py (hash-equality)
    # ------------------------------------------------------------------
    tpm2 = np.array([[0., 0.], [0., 1.], [1., 0.], [1., 1.]])
    tpm3 = np.array([[float((i >> b) & 1) for b in range(3)] for i in range(8)])

    for idx, (label, tpm_x, cm_a, cm_b) in enumerate([
        ("2node_none_vs_int", tpm2, None, np.ones((2, 2), dtype=int)),
        ("2node_int_vs_float", tpm2, np.ones((2, 2), dtype=int), np.ones((2, 2), dtype=float)),
        ("2node_int_vs_uint8", tpm2, np.ones((2, 2), dtype=int), np.ones((2, 2), dtype=np.uint8)),
        ("2node_int_vs_bool", tpm2, np.ones((2, 2), dtype=int), np.ones((2, 2), dtype=bool)),
        ("3node_none_vs_int", tpm3, None, np.ones((3, 3), dtype=int)),
    ], 1):
        def _mk_net(t=tpm_x, ca=cm_a, cb=cm_b):
            def _run():
                na = pyphi.Network(t, cm=ca)
                nb = pyphi.Network(t, cm=cb)
                eq_ok = (na == nb)
                h_ok = (hash(na) == hash(nb))
                set_ok = (len({na, nb}) == 1)
                return bool(eq_ok and h_ok and set_ok), f"eq={eq_ok}, hash_eq={h_ok}, set_len={len({na, nb})}"
            return _run
        add(f"NVCT02-P{idx:02d}", "PYPHI-NVCT-02", "pyphi/network.py", "network.py:98-106,170-185",
            "High", "defect", f"Network hash-equality ({label})", _mk_net())

    for idx, (label, a, b) in enumerate([
        ("int64_vs_float64", np.array([0, 1], dtype=np.int64), np.array([0.0, 1.0], dtype=np.float64)),
        ("int32_vs_uint8", np.array([[1, 0], [0, 1]], dtype=np.int32), np.array([[1, 0], [0, 1]], dtype=np.uint8)),
        ("pos_zero_vs_neg_zero", np.array([0.0, 1.0]), np.array([-0.0, 1.0])),
        ("bool_vs_int", np.array([False, True], dtype=bool), np.array([0, 1], dtype=int)),
    ], 6):
        def _mk_nh(aa=a, bb=b):
            def _run():
                ha, hb = utils.np_hashable(aa), utils.np_hashable(bb)
                eq_ok = (ha == hb)
                h_ok = (hash(ha) == hash(hb))
                return bool(eq_ok and h_ok), f"eq={eq_ok}, hash_eq={h_ok}"
            return _run
        add(f"NVCT02-P{idx:02d}", "PYPHI-NVCT-02", "pyphi/utils.py", "utils.py:75-99",
            "High", "defect", f"np_hashable hash-equality ({label})", _mk_nh())

    for idx, other in enumerate([None, 0, "array", [0, 1]], 10):
        def _mk_nh_neq(o=other):
            def _run():
                h = utils.np_hashable(np.array([0, 1]))
                try:
                    res = (h == o)
                    return res is False, f"returned {res}"
                except Exception as e:
                    return False, f"raised {type(e).__name__}: {e}"
            return _run
        add(f"NVCT02-P{idx:02d}", "PYPHI-NVCT-02", "pyphi/utils.py", "utils.py:97-98",
            "High", "defect", f"np_hashable == {other!r} returns False without AttributeError", _mk_nh_neq())

    # ------------------------------------------------------------------
    # PYPHI-NVCT-03: pyphi/network.py Network.from_json
    # ------------------------------------------------------------------
    def _p03_no_mutate():
        net = pyphi.Network(tpm2, cm=np.ones((2, 2), dtype=int))
        d = {"tpm": net.tpm, "cm": net.cm, "size": net.size, "node_labels": net.node_labels}
        _ = pyphi.Network.from_json(d)
        ok = ("size" in d)
        return ok, f"'size' still in dict={ok}"
    add("NVCT03-P01", "PYPHI-NVCT-03", "pyphi/network.py", "network.py:196-200",
        "High", "defect", "Network.from_json does not mutate caller dict", _p03_no_mutate)

    def _p03_repeat_call():
        net = pyphi.Network(tpm2, cm=np.ones((2, 2), dtype=int))
        d = {"tpm": net.tpm, "cm": net.cm, "size": net.size, "node_labels": net.node_labels}
        try:
            n1 = pyphi.Network.from_json(d)
            n2 = pyphi.Network.from_json(d)
            return bool(n1 == n2 == net), "both calls succeeded"
        except Exception as e:
            return False, f"raised {type(e).__name__}: {e}"
    add("NVCT03-P02", "PYPHI-NVCT-03", "pyphi/network.py", "network.py:196-200",
        "High", "defect", "Network.from_json succeeds on repeated call with same dict", _p03_repeat_call)

    def _p03_missing_size():
        net = pyphi.Network(tpm2, cm=np.ones((2, 2), dtype=int))
        d = {"tpm": net.tpm, "cm": net.cm, "node_labels": net.node_labels}
        try:
            n1 = pyphi.Network.from_json(d)
            return bool(n1 == net), "succeeded without 'size'"
        except Exception as e:
            return False, f"raised {type(e).__name__}: {e}"
    add("NVCT03-P03", "PYPHI-NVCT-03", "pyphi/network.py", "network.py:196-200",
        "High", "defect", "Network.from_json succeeds when optional 'size' key omitted", _p03_missing_size)

    def _p03_subclass():
        class CustomNetwork(pyphi.Network):
            pass
        net = pyphi.Network(tpm2, cm=np.ones((2, 2), dtype=int))
        d = {"tpm": net.tpm, "cm": net.cm, "size": net.size, "node_labels": net.node_labels}
        out = CustomNetwork.from_json(d)
        return isinstance(out, CustomNetwork), f"type={type(out).__name__}"
    add("NVCT03-P04", "PYPHI-NVCT-03", "pyphi/network.py", "network.py:196-200",
        "High", "defect", "Network.from_json returns cls instance for Network subclasses", _p03_subclass)

    # ------------------------------------------------------------------
    # PYPHI-NVCT-04: pyphi/node.py
    # ------------------------------------------------------------------
    net2_base = pyphi.Network(tpm2, cm=np.ones((2, 2), dtype=int))
    sub2_base = pyphi.Subsystem(net2_base, (0, 0))
    nd0 = sub2_base.nodes[0]

    for idx, other in enumerate([None, 0, 1.5, object(), {"index": 0}], 1):
        def _mk_nd_eq(o=other):
            def _run():
                try:
                    res = (nd0 == o)
                    return res is False, f"returned {res}"
                except Exception as e:
                    return False, f"raised {type(e).__name__}: {e}"
            return _run
        add(f"NVCT04-P{idx:02d}", "PYPHI-NVCT-04", "pyphi/node.py", "node.py:147-164",
            "High", "defect", f"Node.__eq__({other!r}) returns False without AttributeError", _mk_nd_eq())

    for idx, other in enumerate([None, 0, 1.5], 6):
        def _mk_nd_lt(o=other):
            def _run():
                ok, det = _raises(TypeError, lambda: nd0 < o)
                return ok, det
            return _run
        add(f"NVCT04-P{idx:02d}", "PYPHI-NVCT-04", "pyphi/node.py", "node.py:169-170",
            "High", "defect", f"Node.__lt__({other!r}) raises TypeError (via NotImplemented), not AttributeError", _mk_nd_lt())

    net3_base = pyphi.Network(tpm3, cm=np.ones((3, 3), dtype=int))
    sub3_base = pyphi.Subsystem(net3_base, (0, 0, 0))
    for idx, subset in enumerate([(1, 2), (2,), (0, 2)], 9):
        def _mk_gn(ss=subset):
            def _run():
                try:
                    nodes = node.generate_nodes(
                        sub3_base.cause_tpm, sub3_base.effect_tpm, sub3_base.cm,
                        (0, 0, 0), ss, node_labels=None
                    )
                    labels = [x.label for x in nodes]
                    return len(labels) == len(ss), f"labels={labels}"
                except Exception as e:
                    return False, f"raised {type(e).__name__}: {e}"
            return _run
        add(f"NVCT04-P{idx:02d}", "PYPHI-NVCT-04", "pyphi/node.py", "node.py:197-205",
            "High", "defect", f"generate_nodes(indices={subset}, node_labels=None) .label works", _mk_gn())

    # ------------------------------------------------------------------
    # PYPHI-NVCT-05: pyphi/connectivity.py
    # ------------------------------------------------------------------
    for idx, (label, mat, exp) in enumerate([
        ("1x2_full", np.array([[1, 1]]), False),
        ("1x3_full", np.array([[1, 1, 1]]), False),
        ("2x1_full", np.array([[1], [1]]), False),
        ("3x1_full", np.array([[1], [1], [1]]), False),
    ], 1):
        def _mk_bcm(m=mat, e=exp):
            def _run():
                got = bool(connectivity.block_cm(m))
                return got is e, f"got={got}, expected={e}"
            return _run
        add(f"NVCT05-P{idx:02d}", "PYPHI-NVCT-05", "pyphi/connectivity.py", "connectivity.py:118-155",
            "High", "defect", f"block_cm({label}) == {exp} (irreducible)", _mk_bcm())

    def _p05_exhaustive():
        mism = 0
        total = 0
        for (r, c) in [(1, 2), (2, 1), (1, 3), (3, 1), (2, 2), (2, 3), (3, 2), (3, 3)]:
            for bits in range(1 << (r * c)):
                m = np.array([(bits >> k) & 1 for k in range(r * c)]).reshape(r, c)
                total += 1
                if bool(connectivity.block_cm(m)) != _exact_bipartite_reducible(m):
                    mism += 1
        return mism == 0, f"mismatches={mism}/{total}"
    add("NVCT05-P05", "PYPHI-NVCT-05", "pyphi/connectivity.py", "connectivity.py:118-155",
        "High", "defect", "block_cm matches exact bipartite connected components on all 680 binary matrices (1x2..3x3)", _p05_exhaustive)

    cm_list = [[0, 1], [1, 0]]
    for idx, (fname, call) in enumerate([
        ("subadjacency", lambda: connectivity.subadjacency(cm_list, (0, 1))),
        ("apply_boundary_conditions_to_cm", lambda: connectivity.apply_boundary_conditions_to_cm((0,), cm_list)),
        ("get_inputs_from_cm", lambda: connectivity.get_inputs_from_cm(0, cm_list)),
        ("get_outputs_from_cm", lambda: connectivity.get_outputs_from_cm(0, cm_list)),
        ("causally_significant_nodes", lambda: connectivity.causally_significant_nodes(cm_list)),
        ("block_cm", lambda: connectivity.block_cm(cm_list)),
        ("block_reducible", lambda: connectivity.block_reducible(cm_list, (0, 1), (0, 1))),
        ("is_full", lambda: connectivity.is_full(cm_list, (0, 1), (0, 1))),
    ], 6):
        def _mk_al(fn=call):
            def _run():
                try:
                    val = fn()
                    return True, f"ok ({type(val).__name__})"
                except Exception as e:
                    return False, f"raised {type(e).__name__}: {e}"
            return _run
        add(f"NVCT05-P{idx:02d}", "PYPHI-NVCT-05", "pyphi/connectivity.py", "connectivity.py:11-238",
            "High", "defect", f"{fname}(list_of_lists) accepts ArrayLike input", _mk_al())

    # ------------------------------------------------------------------
    # PYPHI-NVCT-06: pyphi/convert.py (indexing, reverse_bits, be2le_sbs)
    # ------------------------------------------------------------------
    for idx, (fname, fn_call) in enumerate([
        ("state2be_index(())", lambda: convert.state2be_index(())),
        ("state2le_index(())", lambda: convert.state2le_index(())),
    ], 1):
        def _mk_empty_st(fn=fn_call):
            def _run():
                try:
                    v = fn()
                    return v == 0, f"returned {v!r}"
                except Exception as e:
                    return False, f"raised {type(e).__name__}: {e}"
            return _run
        add(f"NVCT06-P{idx:02d}", "PYPHI-NVCT-06", "pyphi/convert.py", "convert.py:54-94",
            "High", "defect", f"{fname} == 0 (inverse of index2state(0, 0) == ())", _mk_empty_st())

    for idx, (i_val, n_val) in enumerate([(5, 2), (4, 2), (8, 3), (-1, 2), (1, 0)], 3):
        def _mk_rb(iv=i_val, nv=n_val):
            def _run():
                ok, det = _raises(ValueError, lambda: convert.reverse_bits(iv, nv))
                clean_msg = ("'1b'" not in det) and ("invalid literal" not in det)
                return (ok and clean_msg), det
            return _run
        add(f"NVCT06-P{idx:02d}", "PYPHI-NVCT-06", "pyphi/convert.py", "convert.py:20-31",
            "High", "defect", f"reverse_bits({i_val}, {n_val}) raises ValueError on out-of-range index", _mk_rb())

    for idx, bad_shape in enumerate([(3, 3), (5, 5), (2, 3)], 8):
        def _mk_b2l_bad(sh=bad_shape):
            def _run():
                m = np.arange(sh[0] * sh[1]).reshape(sh)
                ok, det = _raises(ValueError, lambda: convert.be2le_state_by_state(m))
                return ok, det
            return _run
        add(f"NVCT06-P{idx:02d}", "PYPHI-NVCT-06", "pyphi/convert.py", "convert.py:146-170",
            "High", "defect", f"be2le_state_by_state(shape={bad_shape}) raises ValueError instead of silent corruption", _mk_b2l_bad())

    for idx, rect_shape in enumerate([(2, 4), (4, 2), (2, 8)], 11):
        def _mk_b2l_rect(sh=rect_shape):
            def _run():
                m = np.arange(sh[0] * sh[1]).reshape(sh)
                try:
                    out = convert.be2le_state_by_state(m)
                    back = convert.be2le_state_by_state(out)
                    return bool(out.shape == sh and np.array_equal(back, m)), f"shape={out.shape}"
                except Exception as e:
                    return False, f"raised {type(e).__name__}: {e}"
            return _run
        add(f"NVCT06-P{idx:02d}", "PYPHI-NVCT-06", "pyphi/convert.py", "convert.py:146-170",
            "High", "defect", f"be2le_state_by_state(shape={rect_shape}) is involutive on rectangular 2^m x 2^n", _mk_b2l_rect())

    # ------------------------------------------------------------------
    # PYPHI-NVCT-07: pyphi/convert.py (sbs2sbn rectangular & round-trip drift)
    # ------------------------------------------------------------------
    rect_cases = [
        ("1prev_2next", np.array([[0.2, 0.8], [0.7, 0.3]])),
        ("1prev_3next", np.array([[0.2, 0.8, 0.5], [0.7, 0.3, 0.1]])),
        ("2prev_1next", np.array([[0.1], [0.4], [0.6], [0.9]])),
        ("3prev_2next", np.array([[0.1, 0.9], [0.2, 0.8], [0.3, 0.7], [0.4, 0.6],
                                  [0.5, 0.5], [0.6, 0.4], [0.7, 0.3], [0.8, 0.2]])),
    ]
    for idx, (label, sbn_r) in enumerate(rect_cases, 1):
        def _mk_rect(sr=sbn_r):
            def _run():
                try:
                    sbs_r = convert.sbn2sbs(sr)
                    back = convert.sbs2sbn(sbs_r)
                    expected = convert.to_multidimensional(sr)
                    ok = bool(back.shape == expected.shape and np.allclose(back, expected, atol=1e-14))
                    return ok, f"sbs={sbs_r.shape}, back={back.shape}, exp={expected.shape}"
                except Exception as e:
                    return False, f"raised {type(e).__name__}: {e}"
            return _run
        add(f"NVCT07-P{idx:02d}", "PYPHI-NVCT-07", "pyphi/convert.py", "convert.py:256-275",
            "High", "defect", f"sbs2sbn(sbn2sbs({label})) round-trips rectangular TPM", _mk_rect())

    # Round-trip exact drift -> infer_cm() mutation check on stochastic 3-node networks
    drift_configs = [
        (0.1, 0.7, 0.3, 0.8),
        (0.2, 0.9, 0.1, 0.7),
        (0.3, 0.8, 0.2, 0.6),
        (0.2, 0.7, 0.3, 0.9),
    ]
    for idx, (p00, p01, p1, p2) in enumerate(drift_configs, 5):
        sbn_indep = np.zeros((8, 3), dtype=float)
        for st in range(8):
            b0 = st & 1
            sbn_indep[st, 0] = p01 if b0 else p00
            sbn_indep[st, 1] = p1
            sbn_indep[st, 2] = p2
        def _mk_drift(sr=sbn_indep):
            def _run():
                md0 = convert.to_multidimensional(sr)
                cm0 = pyphi.tpm.ExplicitTPM(md0).infer_cm()
                md1 = convert.sbs2sbn(convert.sbn2sbs(md0))
                cm1 = pyphi.tpm.ExplicitTPM(md1).infer_cm()
                max_diff = float(np.max(np.abs(md1 - md0)))
                ok = bool(np.array_equal(cm0, cm1) and max_diff == 0.0)
                return ok, f"max_diff={max_diff:.3e}, cm_equal={bool(np.array_equal(cm0, cm1))}"
            return _run
        add(f"NVCT07-P{idx:02d}", "PYPHI-NVCT-07", "pyphi/convert.py", "convert.py:268-275",
            "High", "defect", f"sbs2sbn(sbn2sbs(stochastic_3node_{idx-4})) zero drift & preserves infer_cm()", _mk_drift())

    # ------------------------------------------------------------------
    # PYPHI-NVCT-08: pyphi/validate.py (connectivity_matrix & time_scale)
    # ------------------------------------------------------------------
    for idx, arr in enumerate([np.array([]), np.zeros((0, 3)), np.zeros((3, 0)), np.zeros((0, 2, 3))], 1):
        def _mk_vcm(a=arr):
            def _run():
                ok, det = _raises(ValueError, lambda: validate.connectivity_matrix(a))
                return ok, det
            return _run
        add(f"NVCT08-P{idx:02d}", "PYPHI-NVCT-08", "pyphi/validate.py", "validate.py:54-65",
            "High", "defect", f"validate.connectivity_matrix(shape={arr.shape}) raises ValueError", _mk_vcm())

    for idx, bad_ts in enumerate([True, np.bool_(True), np.float32(1.5), np.float32(2.0), "2", None], 5):
        def _mk_vts(ts=bad_ts):
            def _run():
                ok, det = _raises(ValueError, lambda: validate.time_scale(ts))
                return ok, det
            return _run
        add(f"NVCT08-P{idx:02d}", "PYPHI-NVCT-08", "pyphi/validate.py", "validate.py:155-158",
            "High", "defect", f"validate.time_scale({bad_ts!r}) raises ValueError", _mk_vts())

    # ------------------------------------------------------------------
    # PYPHI-NVCT-09: pyphi/validate.py (coarse_grain)
    # ------------------------------------------------------------------
    bad_cgs = [
        ("overlapping_2node", CoarseGrain(partition=((0, 1),), grouping=(((0, 1), (1, 2)),))),
        ("overlapping_3node", CoarseGrain(partition=((0, 1, 2),), grouping=(((0, 1, 2), (2, 3)),))),
        ("empty_off_group", CoarseGrain(partition=((0, 1),), grouping=(((), (0, 1, 2)),))),
        ("empty_on_group", CoarseGrain(partition=((0, 1),), grouping=(((0, 1, 2), ()),))),
        ("triple_grouping", CoarseGrain(partition=((0,),), grouping=(((0,), (1,), (99,)),))),
        ("identical_off_on", CoarseGrain(partition=((0,),), grouping=(((0, 1), (0, 1)),))),
    ]
    for idx, (label, cg) in enumerate(bad_cgs, 1):
        def _mk_cg(c=cg):
            def _run():
                ok, det = _raises(ValueError, lambda: validate.coarse_grain(c))
                return ok, det
            return _run
        add(f"NVCT09-P{idx:02d}", "PYPHI-NVCT-09", "pyphi/validate.py", "validate.py:174-189",
            "High", "defect", f"validate.coarse_grain({label}) raises ValueError", _mk_cg())

    # ------------------------------------------------------------------
    # PYPHI-NVCT-10: pyphi/utils.py (is_nonpositive, comb_indices, combs)
    # ------------------------------------------------------------------
    eps = 10.0 ** (-pyphi.config.PRECISION)
    for idx, x_val in enumerate([eps * 0.1, eps * 0.5, eps * 0.9], 1):
        def _mk_np(xv=x_val):
            def _run():
                pos = utils.is_positive(xv)
                nonpos = utils.is_nonpositive(xv)
                ok = (pos != nonpos)
                return ok, f"x={xv:.2e}, is_positive={pos}, is_nonpositive={nonpos}"
            return _run
        add(f"NVCT10-P{idx:02d}", "PYPHI-NVCT-10", "pyphi/utils.py", "utils.py:111-120",
            "Medium", "defect", f"is_positive/is_nonpositive partition holds at x={x_val:.1e}", _mk_np())

    for idx, n_val in enumerate([0, 1, 3, 5], 4):
        def _mk_ci(nv=n_val):
            def _run():
                try:
                    out = utils.comb_indices(nv, 0)
                    return out.shape == (1, 0), f"shape={out.shape}"
                except Exception as e:
                    return False, f"raised {type(e).__name__}: {e}"
            return _run
        add(f"NVCT10-P{idx:02d}", "PYPHI-NVCT-10", "pyphi/utils.py", "utils.py:152-183",
            "Medium", "defect", f"comb_indices({n_val}, 0) returns shape (1, 0)", _mk_ci())

    for idx, arr_val in enumerate([np.array([0, 1, 2]), np.array([1.0, 2.0])], 8):
        def _mk_cmbs(av=arr_val):
            def _run():
                out = utils.combs(av, 0)
                return out.shape == (1, 0) and out.dtype == av.dtype, f"shape={out.shape}, dtype={out.dtype}"
            return _run
        add(f"NVCT10-P{idx:02d}", "PYPHI-NVCT-10", "pyphi/utils.py", "utils.py:141-148",
            "Medium", "defect", f"combs(dtype={arr_val.dtype}, 0) returns shape (1, 0) preserving dtype", _mk_cmbs())

    # ------------------------------------------------------------------
    # PYPHI-NVCT-11: pyphi/utils.py (all_same, all_extrema, powerset, assume/enforce_integer)
    # ------------------------------------------------------------------
    seq_cases = [
        ("all_are_equal(list)", lambda: utils.all_are_equal([1.0, 1.0, 1.0]), True),
        ("all_are_equal(tuple)", lambda: utils.all_are_equal((2.0, 2.0)), True),
        ("all_are_equal(ndarray)", lambda: utils.all_are_equal(np.array([3.0, 3.0])), True),
        ("all_are_identical(list)", lambda: utils.all_are_identical([None, None]), True),
        ("all_maxima(list)", lambda: utils.all_maxima([1, 3, 2, 3]), [3, 3]),
        ("all_minima(list)", lambda: utils.all_minima([3, 1, 2, 1]), [1, 1]),
        ("all_maxima(tuple)", lambda: utils.all_maxima((5, 2, 5)), [5, 5]),
        ("all_minima(ndarray)", lambda: utils.all_minima(np.array([4, 2, 4])), [2]),
    ]
    for idx, (label, call, exp) in enumerate(seq_cases, 1):
        def _mk_seq(fn=call, e=exp):
            def _run():
                try:
                    got = fn()
                    return got == e, f"got={got!r}, expected={e!r}"
                except Exception as exc:
                    return False, f"raised {type(exc).__name__}: {exc}"
            return _run
        add(f"NVCT11-P{idx:02d}", "PYPHI-NVCT-11", "pyphi/utils.py", "utils.py:360-415",
            "Medium", "defect", f"{label} accepts Python sequences", _mk_seq())

    for idx, kwargs in enumerate([{"min_size": None}, {"min_size": None, "nonempty": True}], 9):
        def _mk_ps(kw=kwargs):
            def _run():
                try:
                    got = list(utils.powerset([0, 1], **kw))
                    exp = [(0,), (1,), (0, 1)] if kw.get("nonempty") else [(), (0,), (1,), (0, 1)]
                    return got == exp, f"got={got}"
                except Exception as exc:
                    return False, f"raised {type(exc).__name__}: {exc}"
            return _run
        add(f"NVCT11-P{idx:02d}", "PYPHI-NVCT-11", "pyphi/utils.py", "utils.py:186-237",
            "Medium", "defect", f"powerset([0,1], **{kwargs}) handles min_size=None", _mk_ps())

    for idx, val in enumerate([np.float32(1.5), np.float16(2.5)], 11):
        def _mk_ai(v=val):
            def _run():
                ok, det = _raises(ValueError, lambda: utils.assume_integer(v))
                return ok, det
            return _run
        add(f"NVCT11-P{idx:02d}", "PYPHI-NVCT-11", "pyphi/utils.py", "utils.py:339-343",
            "Medium", "defect", f"assume_integer({val!r}) raises ValueError instead of truncating", _mk_ai())

    for idx, bval in enumerate([True, False], 13):
        def _mk_ei_bool(bv=bval):
            def _run():
                ok, det = _raises(ValueError, lambda: utils.enforce_integer(bv, "k", min=0))
                return ok, det
            return _run
        add(f"NVCT11-P{idx:02d}", "PYPHI-NVCT-11", "pyphi/utils.py", "utils.py:346-350",
            "Medium", "defect", f"enforce_integer({bval!r}) rejects bool", _mk_ei_bool())

    def _p11_ei_msg():
        try:
            utils.enforce_integer(-10, "k", min=-5)
            return False, "did not raise"
        except ValueError as e:
            msg = str(e)
            ok = ("positive" not in msg) and ("-5" in msg)
            return ok, f"msg={msg!r}"
    add("NVCT11-P15", "PYPHI-NVCT-11", "pyphi/utils.py", "utils.py:346-350",
        "Medium", "defect", "enforce_integer(-10, min=-5) error message reports >= -5 (not 'positive')", _p11_ei_msg)

    return probes


def canonical_networks() -> list[tuple[str, np.ndarray, np.ndarray | None]]:
    """Build 8 canonical 2-node and 3-node networks (48 total states)."""
    nets: list[tuple[str, np.ndarray, np.ndarray | None]] = []

    tpm_copy2 = np.array([
        [0.0, 0.0],
        [0.0, 1.0],
        [1.0, 0.0],
        [1.0, 1.0],
    ])
    cm_ring2 = np.array([[0, 1], [1, 0]], dtype=int)
    nets.append(("2node_copy_ring", tpm_copy2, cm_ring2))

    tpm_xor2 = np.array([
        [0.0, 0.0],
        [1.0, 0.0],
        [1.0, 0.0],
        [0.0, 1.0],
    ])
    cm_full2 = np.ones((2, 2), dtype=int)
    nets.append(("2node_xor_and", tpm_xor2, cm_full2))

    eps = 0.1
    tpm_noisy_and2 = np.array([
        [eps, eps],
        [eps, 1.0 - eps],
        [1.0 - eps, eps],
        [1.0 - eps, 1.0 - eps],
    ])
    nets.append(("2node_noisy_cm_none", tpm_noisy_and2, None))
    nets.append(("2node_noisy_cm_int", tpm_noisy_and2, cm_full2))

    tpm_xor3 = np.zeros((8, 3), dtype=float)
    for st in range(8):
        b = [(st >> k) & 1 for k in range(3)]
        tpm_xor3[st, 0] = float(b[1] ^ b[2])
        tpm_xor3[st, 1] = float(b[0] ^ b[2])
        tpm_xor3[st, 2] = float(b[0] ^ b[1])
    cm_no_self3 = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], dtype=int)
    nets.append(("3node_xor_ring", tpm_xor3, cm_no_self3))

    tpm_maj3 = np.zeros((8, 3), dtype=float)
    for st in range(8):
        b = [(st >> k) & 1 for k in range(3)]
        s = sum(b)
        tpm_maj3[st, 0] = float(s >= 2)
        tpm_maj3[st, 1] = float(s >= 2)
        tpm_maj3[st, 2] = float(s >= 2)
    nets.append(("3node_maj_full", tpm_maj3, np.ones((3, 3), dtype=int)))

    tpm_mix3 = np.zeros((8, 3), dtype=float)
    for st in range(8):
        b = [(st >> k) & 1 for k in range(3)]
        tpm_mix3[st, 0] = 0.9 if (b[1] and b[2]) else 0.1
        tpm_mix3[st, 1] = 0.9 if (b[0] or b[2]) else 0.1
        tpm_mix3[st, 2] = 0.9 if (b[0] ^ b[1]) else 0.1
    nets.append(("3node_stochastic_mix", tpm_mix3, cm_no_self3))

    tpm_asym3 = np.zeros((8, 3), dtype=float)
    for st in range(8):
        b = [(st >> k) & 1 for k in range(3)]
        tpm_asym3[st, 0] = 0.85 if b[2] else 0.15
        tpm_asym3[st, 1] = 0.85 if (b[0] ^ b[2]) else 0.15
        tpm_asym3[st, 2] = 0.85 if (b[0] and b[1]) else 0.15
    cm_asym3 = np.array([[0, 1, 1], [0, 0, 1], [1, 1, 0]], dtype=int)
    nets.append(("3node_asymmetric_fb", tpm_asym3, cm_asym3))

    # 9. 3-node noisy XOR-MAJ (8 reachable states)
    tpm_nm3 = np.zeros((8, 3), dtype=float)
    for st in range(8):
        b = [(st >> k) & 1 for k in range(3)]
        tpm_nm3[st, 0] = 0.8 if (b[1] ^ b[2]) else 0.2
        tpm_nm3[st, 1] = 0.8 if (sum(b) >= 2) else 0.2
        tpm_nm3[st, 2] = 0.8 if (b[0] ^ b[1]) else 0.2
    nets.append(("3node_noisy_xor_maj", tpm_nm3, np.ones((3, 3), dtype=int)))

    return nets


def run_sia_suite() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for name, tpm, cm in canonical_networks():
        n = tpm.shape[1]
        for st_idx in range(1 << n):
            state = tuple((st_idx >> k) & 1 for k in range(n))
            net_base = pyphi.Network(tpm, cm=cm)
            try:
                sub_base = pyphi.Subsystem(net_base, state)
            except pyphi.exceptions.StateUnreachableError:
                continue
            res_base = sia_iit4(sub_base)
            phi_base = float(res_base.phi)
            cut_base = repr(res_base.partition)

            with all_patches():
                net_pat = pyphi.Network(tpm, cm=cm)
                sub_pat = pyphi.Subsystem(net_pat, state)
                res_pat = sia_iit4(sub_pat)
                phi_pat = float(res_pat.phi)
                cut_pat = repr(res_pat.partition)

            delta = abs(phi_pat - phi_base)
            rows.append({
                "network": name,
                "n_nodes": n,
                "state": "".join(str(b) for b in state),
                "phi_baseline": phi_base,
                "phi_patched": phi_pat,
                "abs_delta_phi": delta,
                "cut_match": cut_base == cut_pat,
            })
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="Run full audit (already < 15s)")
    _ = parser.parse_args()

    t0 = time.perf_counter()

    hashes_before = hash_pyphi_tree()
    orig_ids = [(obj, attr, get_raw_attr(obj, attr)) for obj, attr in PATCHED_TARGETS]

    probes = build_probes()

    probe_rows: list[dict[str, Any]] = []
    defect_summary: dict[str, dict[str, Any]] = {}

    for p in probes:
        base_ok, base_det = p["fn"]()
        with PATCH_BY_ID[p["defect_id"]]():
            indiv_ok, indiv_det = p["fn"]()
        with all_patches():
            all_ok, all_det = p["fn"]()

        probe_rows.append({
            "probe_id": p["probe_id"],
            "defect_id": p["defect_id"],
            "module": p["module"],
            "location": p["location"],
            "severity": p["severity"],
            "kind": p["kind"],
            "description": p["description"],
            "baseline_passed": base_ok,
            "baseline_detail": base_det,
            "individual_patch_passed": indiv_ok,
            "individual_patch_detail": indiv_det,
            "all_patches_passed": all_ok,
            "all_patches_detail": all_det,
        })

        ds = defect_summary.setdefault(p["defect_id"], {
            "defect_id": p["defect_id"],
            "module": p["module"],
            "severity": p["severity"],
            "total_probes": 0,
            "baseline_failures": 0,
            "individual_patch_passes": 0,
            "all_patches_passes": 0,
        })
        ds["total_probes"] += 1
        if not base_ok:
            ds["baseline_failures"] += 1
        if indiv_ok:
            ds["individual_patch_passes"] += 1
        if all_ok:
            ds["all_patches_passes"] += 1

    teardown_mismatches = [
        f"{obj}.{attr}"
        for obj, attr, orig in orig_ids
        if get_raw_attr(obj, attr) is not orig
    ]
    sentinel_still_fails = (
        bool(timescale.sparse(np.ones((4, 4)))) is True
        and bool(connectivity.block_cm(np.array([[1, 1]]))) is True
        and bool(validate.connectivity_matrix(np.array([]))) is True
    )
    c2_pass = (len(teardown_mismatches) == 0) and sentinel_still_fails

    sia_rows = run_sia_suite()
    max_delta_phi = max(r["abs_delta_phi"] for r in sia_rows)
    cut_matches = sum(1 for r in sia_rows if r["cut_match"])
    c3_pass = (max_delta_phi == 0.0) and (cut_matches == len(sia_rows))

    hashes_after = hash_pyphi_tree()
    modified_files = [
        k for k in set(hashes_before) | set(hashes_after)
        if hashes_before.get(k) != hashes_after.get(k)
    ]
    c1_pass = (len(modified_files) == 0) and (len(hashes_before) == len(hashes_after))

    elapsed = time.perf_counter() - t0

    total_probes = len(probe_rows)
    total_baseline_fail = sum(1 for r in probe_rows if not r["baseline_passed"])
    total_indiv_pass = sum(1 for r in probe_rows if r["individual_patch_passed"])
    total_all_pass = sum(1 for r in probe_rows if r["all_patches_passed"])
    defects_reproduced = sum(1 for d in defect_summary.values() if d["baseline_failures"] == d["total_probes"])

    nvct01 = defect_summary["PYPHI-NVCT-01"]
    nvct02 = defect_summary["PYPHI-NVCT-02"]
    nvct04 = defect_summary["PYPHI-NVCT-04"]
    nvct06_09_ok = all(
        defect_summary[k]["baseline_failures"] == defect_summary[k]["total_probes"]
        for k in ("PYPHI-NVCT-06", "PYPHI-NVCT-07", "PYPHI-NVCT-08", "PYPHI-NVCT-09")
    )

    hypotheses = {
        "H1": (total_probes >= 90 and total_baseline_fail == total_probes and defects_reproduced == 11),
        "H2": (nvct01["baseline_failures"] == nvct01["total_probes"]),
        "H3": (
            nvct02["baseline_failures"] == nvct02["total_probes"]
            and nvct04["baseline_failures"] == nvct04["total_probes"]
        ),
        "H4": nvct06_09_ok,
        "H5": (total_indiv_pass == total_probes and total_all_pass == total_probes and c2_pass),
        "H6": (len(sia_rows) >= 40 and c3_pass),
    }

    with open(RESULTS_DIR / "probe_matrix.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(probe_rows[0].keys()))
        w.writeheader()
        w.writerows(probe_rows)

    patch_rows = list(defect_summary.values())
    with open(RESULTS_DIR / "patch_verification.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(patch_rows[0].keys()))
        w.writeheader()
        w.writerows(patch_rows)

    with open(RESULTS_DIR / "canonical_sia_invariance.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(sia_rows[0].keys()))
        w.writeheader()
        w.writerows(sia_rows)

    graphillion_path = None
    try:
        import graphillion
        graphillion_path = getattr(graphillion, "__file__", None)
    except Exception:
        pass

    summary = {
        "study": "pyphi_network_validate_convert_timescale_audit",
        "date": "2026-12-18",
        "pyphi_commit": "b78d0e342",
        "pyphi_file_count": len(hashes_before),
        "pyphi_files_modified": len(modified_files),
        "graphillion_stub_disclosed": graphillion_path,
        "graphillion_used": False,
        "runtime_seconds": round(elapsed, 3),
        "defects_registered": 11,
        "defects_reproduced": defects_reproduced,
        "total_probes": total_probes,
        "baseline_failures": total_baseline_fail,
        "individual_patch_passes": total_indiv_pass,
        "all_patches_passes": total_all_pass,
        "patched_targets_count": len(PATCHED_TARGETS),
        "teardown_mismatches": teardown_mismatches,
        "canonical_sia_calls": len(sia_rows),
        "canonical_sia_max_abs_delta_phi": max_delta_phi,
        "canonical_sia_cut_matches": cut_matches,
        "controls": {
            "C1_disk_immutability": c1_pass,
            "C2_reversible_teardown": c2_pass,
            "C3_canonical_sia_invariance": c3_pass,
        },
        "hypotheses": hypotheses,
        "defects": patch_rows,
    }

    with open(RESULTS_DIR / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    pyphi_audit = {
        "pyphi_commit": "b78d0e342",
        "pyphi_files_verified": len(hashes_before),
        "pyphi_files_modified": len(modified_files),
        "graphillion_stub": graphillion_path,
        "defects_reproduced": defects_reproduced,
        "total_probes": total_probes,
        "patch_verification_passes": total_all_pass,
        "canonical_sia_calls": len(sia_rows),
        "max_abs_delta_phi": max_delta_phi,
        "defect_catalogue": patch_rows,
    }
    with open(RESULTS_DIR / "pyphi_audit.json", "w") as f:
        json.dump(pyphi_audit, f, indent=2)

    print(
        f"AUDIT SUMMARY: defects={defects_reproduced}/11 "
        f"probes={total_baseline_fail}/{total_probes} baseline_fail "
        f"indiv_patch={total_indiv_pass}/{total_probes} "
        f"all_patches={total_all_pass}/{total_probes}"
    )
    print(
        f"CONTROLS: C1_disk={c1_pass} ({len(modified_files)}/{len(hashes_before)} modified) "
        f"C2_teardown={c2_pass} ({len(teardown_mismatches)}/{len(PATCHED_TARGETS)} mismatches) "
        f"C3_sia={c3_pass} (calls={len(sia_rows)} max_delta_phi={max_delta_phi:.6f} cuts={cut_matches}/{len(sia_rows)})"
    )
    print(
        "HYPOTHESES: "
        + " ".join(f"{k}={'SUPPORTED' if v else 'REFUTED'}" for k, v in hypotheses.items())
    )
    for d in patch_rows:
        print(
            f"  {d['defect_id']} ({d['severity']}, {d['module']}): "
            f"base_fail={d['baseline_failures']}/{d['total_probes']} "
            f"indiv_pass={d['individual_patch_passes']}/{d['total_probes']} "
            f"all_pass={d['all_patches_passes']}/{d['total_probes']}"
        )


if __name__ == "__main__":
    main()
