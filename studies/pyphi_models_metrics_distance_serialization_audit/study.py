"""Dedicated PyPhi 4.0 upstream software-engineering audit:
models, metrics, distribution, jsonify, and compute modules.

Usage:
    /workspace/obgs-venv/bin/python -m studies.pyphi_models_metrics_distance_serialization_audit.study --jobs 2
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import inspect
import json
import os
import pathlib
import time
import warnings
from typing import Any, Callable, Dict, List, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import Direction, Network, Subsystem, distribution, jsonify, new_big_phi
from pyphi.compute import network as cnet
from pyphi.compute import subsystem as csub
from pyphi.metrics import ces as mces
from pyphi.metrics import distribution as mdist
from pyphi.models import cmp, cuts, fmt, mechanism
from pyphi.models import subsystem as msub

from . import patches

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
pyphi.config.RELATION_COMPUTATION = "ANALYTICAL"

STUDY_ROOT = pathlib.Path(__file__).resolve().parent
RESULTS_DIR = STUDY_ROOT / "results"


# ---------------------------------------------------------------------------
# On-disk PyPhi SHA-256 manifest (never touch site-packages/pyphi/)
# ---------------------------------------------------------------------------
def pyphi_disk_manifest() -> Dict[str, str]:
    pyphi_dir = pathlib.Path(pyphi.__file__).resolve().parent
    manifest: Dict[str, str] = {}
    for p in sorted(pyphi_dir.rglob("*.py")):
        rel = str(p.relative_to(pyphi_dir))
        manifest[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return manifest


# ---------------------------------------------------------------------------
# Benchmark networks for canonical IIT 4.0 sia() & probe fixtures
# ---------------------------------------------------------------------------
def build_canonical_networks() -> List[Tuple[str, Network, List[Tuple[int, ...]]]]:
    eps = 0.05
    # 1. 2-node noisy COPY loop (4 states)
    tpm_copy2 = np.where(
        np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float) > 0.5,
        1.0 - eps,
        eps,
    )
    cm_copy2 = np.array([[0, 1], [1, 0]], dtype=int)
    net_copy2 = Network(tpm_copy2, cm=cm_copy2, node_labels=("A", "B"))

    # 2. 2-node noisy XOR / AND (4 states)
    # State order little-endian: (0,0), (1,0), (0,1), (1,1)
    tpm_xa2_det = np.array([[0, 0], [1, 0], [1, 0], [0, 1]], dtype=float)
    tpm_xa2 = np.where(tpm_xa2_det > 0.5, 1.0 - eps, eps)
    cm_xa2 = np.array([[1, 1], [1, 1]], dtype=int)
    net_xa2 = Network(tpm_xa2, cm=cm_xa2, node_labels=("A", "B"))

    # 3. 3-node noisy XOR-AND-COPY (8 states)
    tpm3_det = np.array(
        [
            [0, 0, 0],
            [0, 0, 1],
            [1, 0, 1],
            [1, 0, 0],
            [1, 1, 0],
            [1, 1, 1],
            [0, 1, 1],
            [0, 1, 0],
        ],
        dtype=float,
    )
    tpm3 = np.where(tpm3_det > 0.5, 1.0 - eps, eps)
    cm3 = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], dtype=int)
    net3 = Network(tpm3, cm=cm3, node_labels=("A", "B", "C"))

    # 4. 3-node noisy MAJ with self-loops (8 states)
    states3 = [(i & 1, (i >> 1) & 1, (i >> 2) & 1) for i in range(8)]
    maj3_det = np.array(
        [
            [
                1.0 if sum(s) >= 2 else 0.0,
                1.0 if (s[0] + s[2]) >= 1 else 0.0,
                1.0 if (s[0] ^ s[1]) == 1 else 0.0,
            ]
            for s in states3
        ],
        dtype=float,
    )
    tpm_maj3 = np.where(maj3_det > 0.5, 1.0 - eps, eps)
    cm_maj3 = np.array([[1, 1, 1], [1, 0, 1], [1, 1, 0]], dtype=int)
    net_maj3 = Network(tpm_maj3, cm=cm_maj3, node_labels=("A", "B", "C"))

    states2 = [(0, 0), (1, 0), (0, 1), (1, 1)]
    return [
        ("copy2_noisy", net_copy2, states2),
        ("xor_and2_noisy", net_xa2, states2),
        ("xor_and_copy3_noisy", net3, states3),
        ("maj_or_xor3_noisy", net_maj3, states3),
    ]


# ---------------------------------------------------------------------------
# Probe runner helpers
# ---------------------------------------------------------------------------
class ProbeRecorder:
    def __init__(self) -> None:
        self.rows: List[Dict[str, Any]] = []

    def add(
        self,
        probe_id: str,
        area: str,
        issue_id: str,
        patch_id: str,
        description: str,
        baseline_ok: bool,
        baseline_detail: str,
        patched_ok: bool | None = None,
        patched_detail: str = "",
        control: bool = False,
    ) -> None:
        self.rows.append(
            {
                "probe_id": probe_id,
                "area": area,
                "issue_id": issue_id,
                "patch_id": patch_id,
                "description": description,
                "control": control,
                "baseline_ok": baseline_ok,
                "baseline_detail": baseline_detail,
                "patched_ok": patched_ok,
                "patched_detail": patched_detail,
            }
        )


def _try(fn: Callable[[], Any]) -> Tuple[bool, str, Any]:
    try:
        val = fn()
        return True, "ok", val
    except Exception as exc:
        return False, f"{type(exc).__name__}: {exc}", None


# ---------------------------------------------------------------------------
# Area 1: pyphi/distribution.py
# ---------------------------------------------------------------------------
def run_distribution_probes(rec: ProbeRecorder) -> None:
    # 1a. unflatten across multiple purviews, N, endianness, and None (10 probes)
    cases = [
        (np.array([0.25, 0.25, 0.25, 0.25]), (0, 1), 2, False),
        (np.array([0.1, 0.2, 0.3, 0.4]), (0, 2), 3, False),
        (np.array([0.1, 0.2, 0.3, 0.4]), (0, 2), 3, True),
        (np.array([0.5, 0.5]), (1,), 3, False),
        (np.array([0.5, 0.5]), (2,), 4, False),
        (np.full(8, 0.125), (0, 1, 2), 3, False),
        (np.full(8, 0.125), (0, 1, 2), 4, True),
        (np.array([1.0]), (), 3, False),
        (None, (0, 1), 3, False),
    ]
    for idx, (arr, purv, N, be) in enumerate(cases, 1):
        def _check(a=arr, pv=purv, n=N, b=be):
            res = distribution.unflatten(a, pv, n, big_endian=b)
            if a is None:
                assert res is None
            else:
                expected_shape = tuple(distribution.repertoire_shape(range(n), pv))
                assert res.shape == expected_shape, f"shape {res.shape} != {expected_shape}"
                assert np.allclose(distribution.flatten(res, big_endian=b), a)
            return True

        b_ok, b_det, _ = _try(_check)
        with patches.patch_03_distribution():
            p_ok, p_det, _ = _try(_check)
        rec.add(
            f"DIST-UNFLATTEN-{idx:02d}",
            "distribution",
            "PYPHI-MMS-03",
            "PATCH-03",
            f"unflatten(purview={purv}, N={N}, be={be}, none={arr is None})",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 1b. independent() on floating-point outer products & 0-d array (8 probes)
    indep_pairs = [
        ([0.3, 0.7], [0.2, 0.8]),
        ([0.1, 0.9], [0.3, 0.7]),
        ([0.15, 0.85], [0.35, 0.65]),
        ([0.2, 0.8], [0.6, 0.4]),
        ([1 / 3, 2 / 3], [0.3, 0.7]),
        ([0.1, 0.9], [0.7, 0.3]),
    ]
    for idx, (m1, m2) in enumerate(indep_pairs, 1):
        joint = np.outer(m1, m2)
        def _check_ind(j=joint):
            assert distribution.independent(j) is True, "false negative on exact outer product"
            return True
        b_ok, b_det, _ = _try(_check_ind)
        with patches.patch_03_distribution():
            p_ok, p_det, _ = _try(_check_ind)
        rec.add(
            f"DIST-INDEP-FP-{idx:02d}",
            "distribution",
            "PYPHI-MMS-03",
            "PATCH-03",
            f"independent(outer({m1}, {m2}))",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    def _check_ind_0d():
        assert distribution.independent(np.array(1.0)) is True
        return True

    b_ok, b_det, _ = _try(_check_ind_0d)
    with patches.patch_03_distribution():
        p_ok, p_det, _ = _try(_check_ind_0d)
    rec.add(
        "DIST-INDEP-0D",
        "distribution",
        "PYPHI-MMS-03",
        "PATCH-03",
        "independent(0-d scalar array)",
        b_ok,
        b_det,
        p_ok,
        p_det,
    )

    # 1c. Control C2: valid distribution operations pass on baseline
    for idx, (nm, fn) in enumerate(
        [
            ("normalize_valid", lambda: np.isclose(distribution.normalize(np.array([2.0, 6.0])).sum(), 1.0)),
            ("uniform_3", lambda: distribution.uniform_distribution(3).shape == (2, 2, 2)),
            ("max_ent_shape", lambda: distribution.max_entropy_distribution((0, 1, 2), (0, 2)).shape == (2, 1, 2)),
            ("flatten_valid", lambda: distribution.flatten(np.array([[[0.5], [0.5]]])).shape == (2,)),
            ("marginal_zero_valid", lambda: np.isclose(distribution.marginal_zero(np.array([[0.25, 0.25], [0.25, 0.25]]), 0), 0.5)),
        ],
        1,
    ):
        b_ok, b_det, val = _try(fn)
        rec.add(
            f"CTRL-DIST-{idx:02d}",
            "distribution",
            "CONTROL-C2",
            "NONE",
            f"baseline valid {nm}",
            bool(b_ok and val),
            b_det,
            True,
            "control",
            control=True,
        )


# ---------------------------------------------------------------------------
# Area 2: pyphi/metrics/distribution.py & pyphi/metrics/ces.py
# ---------------------------------------------------------------------------
def run_metrics_probes(rec: ProbeRecorder, sub3: Subsystem) -> None:
    # 2a. psq2 & mp2q n-D shape invariance (6 probes)
    nd_cases = [
        (np.array([[0.1, 0.2], [0.3, 0.4]]), np.array([[0.25, 0.25], [0.25, 0.25]])),
        (np.array([[0.4, 0.1], [0.2, 0.3]]), np.array([[0.2, 0.3], [0.3, 0.2]])),
        (np.full((2, 2, 2), 0.125), np.array([[[0.2, 0.05], [0.1, 0.15]], [[0.15, 0.1], [0.05, 0.2]]])),
    ]
    for idx, (p, q) in enumerate(nd_cases, 1):
        for fn_name in ("psq2", "mp2q"):
            def _check_nd(p_=p, q_=q, nm=fn_name):
                fn = getattr(mdist, nm)
                v_nd = float(fn(p_, q_))
                v_1d = float(fn(p_.ravel(), q_.ravel()))
                assert np.isclose(v_nd, v_1d, rtol=1e-9, atol=1e-12), f"nd={v_nd} != 1d={v_1d}"
                return True

            b_ok, b_det, _ = _try(_check_nd)
            with patches.patch_04_metrics_distribution():
                p_ok, p_det, _ = _try(_check_nd)
            rec.add(
                f"METRIC-{fn_name.upper()}-ND-{idx:02d}",
                "metrics.distribution",
                "PYPHI-MMS-04",
                "PATCH-04",
                f"{fn_name} n-D shape {p.shape} == flattened 1D",
                b_ok,
                b_det,
                p_ok,
                p_det,
            )

    # 2b. mp2q shared-zero NaN (4 probes)
    zero_cases = [
        (np.array([0.0, 0.5, 0.5, 0.0]), np.array([0.0, 0.25, 0.75, 0.0])),
        (np.array([0.0, 1.0]), np.array([0.0, 1.0])),
        (np.array([0.0, 0.2, 0.8, 0.0]), np.array([0.0, 0.5, 0.5, 0.0])),
        (np.array([[0.0, 0.5], [0.5, 0.0]]), np.array([[0.0, 0.25], [0.75, 0.0]])),
    ]
    for idx, (p, q) in enumerate(zero_cases, 1):
        def _check_mp2q_z(p_=p, q_=q):
            v = float(mdist.mp2q(p_, q_))
            assert not np.isnan(v) and np.isfinite(v), f"got {v}"
            return True

        b_ok, b_det, _ = _try(_check_mp2q_z)
        with patches.patch_04_metrics_distribution():
            p_ok, p_det, _ = _try(_check_mp2q_z)
        rec.add(
            f"METRIC-MP2Q-ZERO-{idx:02d}",
            "metrics.distribution",
            "PYPHI-MMS-04",
            "PATCH-04",
            f"mp2q finite (not NaN) on shared zeros case {idx}",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 2c. PMI vector, APMI, and GID +-1.797e308 sentinel poisoning (6 probes)
    pmi_cases = [
        (np.array([0.0, 1.0]), np.array([0.5, 0.5]), 0),
        (np.array([1.0, 0.0]), np.array([0.5, 0.5]), 1),
        (np.array([0.5, 0.5]), np.array([0.0, 1.0]), 0),
    ]
    for idx, (p, q, st) in enumerate(pmi_cases, 1):
        def _check_pmi(p_=p, q_=q, s=st):
            vec = mdist.pointwise_mutual_information_vector(p_, q_)
            assert np.max(np.abs(vec)) < 1e100, f"huge sentinel {vec}"
            assert vec[s] == 0.0, f"expected 0.0 at zero support, got {vec[s]}"
            return True

        b_ok, b_det, _ = _try(_check_pmi)
        with patches.patch_04_metrics_distribution():
            p_ok, p_det, _ = _try(_check_pmi)
        rec.add(
            f"METRIC-PMIVEC-ZERO-{idx:02d}",
            "metrics.distribution",
            "PYPHI-MMS-04",
            "PATCH-04",
            f"pointwise_mutual_information_vector avoids +-1.8e308 sentinel (case {idx})",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

        def _check_apmi(p_=p, q_=q, s=st):
            v = float(mdist.absolute_pointwise_mutual_information(p_, q_, s))
            assert v < 1e100 and v == 0.0, f"got {v}"
            return True

        b_ok, b_det, _ = _try(_check_apmi)
        with patches.patch_04_metrics_distribution():
            p_ok, p_det, _ = _try(_check_apmi)
        rec.add(
            f"METRIC-APMI-ZERO-{idx:02d}",
            "metrics.distribution",
            "PYPHI-MMS-04",
            "PATCH-04",
            f"APMI avoids 1.8e308 sentinel on zero support (case {idx})",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 2d. GID poisoned by PMI_vec -1.8e308 when selectivity > 0 and forward == 0 (2 probes)
    for idx, (fwd, pfwd, sel) in enumerate(
        [
            (np.array([0.0, 1.0]), np.array([0.5, 0.5]), np.array([0.5, 0.5])),
            (np.array([0.5, 0.5]), np.array([0.0, 1.0]), np.array([0.5, 0.5])),
        ],
        1,
    ):
        def _check_gid(f=fwd, pf=pfwd, s=sel):
            g = mdist.generalized_intrinsic_difference(f, pf, s)
            assert np.all(np.abs(g) < 1e100), f"GID poisoned with {g}"
            return True

        b_ok, b_det, _ = _try(_check_gid)
        with patches.patch_04_metrics_distribution():
            p_ok, p_det, _ = _try(_check_gid)
        rec.add(
            f"METRIC-GID-POISON-{idx:02d}",
            "metrics.distribution",
            "PYPHI-MMS-04",
            "PATCH-04",
            f"GID avoids +-8.99e307 overflow poisoning (case {idx})",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 2e. intrinsic_difference docstring contract (p > 0, q == 0 => 0, not +inf) (3 probes)
    for idx, (p, q) in enumerate(
        [
            (np.array([0.5, 0.5]), np.array([0.0, 1.0])),
            (np.array([0.2, 0.8]), np.array([0.0, 1.0])),
            (np.array([0.25, 0.25, 0.5]), np.array([0.0, 0.5, 0.5])),
        ],
        1,
    ):
        def _check_id(p_=p, q_=q):
            v = float(mdist.intrinsic_difference(p_, q_))
            assert np.isfinite(v), f"returned {v} (contradicts docstring 0 when q_i=0)"
            return True

        b_ok, b_det, _ = _try(_check_id)
        with patches.patch_04_metrics_distribution():
            p_ok, p_det, _ = _try(_check_id)
        rec.add(
            f"METRIC-ID-QZERO-{idx:02d}",
            "metrics.distribution",
            "PYPHI-MMS-04",
            "PATCH-04",
            f"intrinsic_difference finite on q_i=0 support mismatch (case {idx})",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 2f. l1 ArrayLike Python list inputs (3 probes)
    for idx, (p, q) in enumerate(
        [
            ([0.5, 0.5], [0.25, 0.75]),
            ([1.0, 0.0], [0.0, 1.0]),
            ([[0.25, 0.25], [0.25, 0.25]], [[0.5, 0.0], [0.0, 0.5]]),
        ],
        1,
    ):
        def _check_l1_list(p_=p, q_=q):
            v = float(mdist.l1(p_, q_))
            assert v >= 0.0
            return True

        b_ok, b_det, _ = _try(_check_l1_list)
        with patches.patch_04_metrics_distribution():
            p_ok, p_det, _ = _try(_check_l1_list)
        rec.add(
            f"METRIC-L1-LIST-{idx:02d}",
            "metrics.distribution",
            "PYPHI-MMS-04",
            "PATCH-04",
            f"l1 accepts Python list ArrayLike (case {idx})",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 2g. metrics/ces.py: emd() calls distribution.EMD.compute(concepts_only_in_C1, concepts_only_in_C2)
    # and _emd() produces negative mass when sum(d2) > sum(d1).
    # We use two real Concepts from sub3 + a stub EMD solver (since optional pyemd is not installed)
    # so we test the exact PyPhi bug in ces.py rather than MissingOptionalDependenciesError.
    c_a = sub3.concept((0,))
    c_b = sub3.concept((1,))
    c_a.subsystem = sub3
    c_b.subsystem = sub3
    C1 = msub.CauseEffectStructure([c_a], subsystem=sub3)
    C2 = msub.CauseEffectStructure([c_b], subsystem=sub3)

    class _DummyEMD:
        def __init__(self) -> None:
            self.calls: List[Tuple[Any, ...]] = []

        def compute(self, *args, **kwargs) -> float:
            self.calls.append(args)
            if len(args) != 3:
                raise TypeError(f"pyemd.emd expects 3 args (d1, d2, dist_matrix), got {len(args)}")
            d1, d2, dm = args
            if np.any(d1 < -1e-12) or np.any(d2 < -1e-12):
                raise ValueError(f"negative mass in EMD signature: min(d1)={d1.min()}, min(d2)={d2.min()}")
            return float(np.sum(np.abs(d1 - d2)))

    def _run_ces_emd_probe(ces1, ces2, check_nonneg=False):
        dummy = _DummyEMD()
        orig_emd_obj = mdist.EMD
        mdist.EMD = dummy
        try:
            with pyphi.config.override(REPERTOIRE_DISTANCE="L1"):
                dist = mces.emd(ces1, ces2)
                assert dist >= 0.0
                return True
        finally:
            mdist.EMD = orig_emd_obj

    b_ok, b_det, _ = _try(lambda: _run_ces_emd_probe(C1, C2))
    with patches.patch_02_metrics_ces():
        p_ok, p_det, _ = _try(lambda: _run_ces_emd_probe(C1, C2))
    rec.add(
        "CES-EMD-TYPO-01",
        "metrics.ces",
        "PYPHI-MMS-02",
        "PATCH-02",
        "ces.emd dispatches to _emd(unique_C1, unique_C2), not distribution.EMD.compute",
        b_ok,
        b_det,
        p_ok,
        p_det,
    )

    # Ensure sum(C2) > sum(C1) to trigger negative d2[-1] in _emd
    c_ab = sub3.concept((0, 1))
    c_ab.subsystem = sub3
    C_small = msub.CauseEffectStructure([c_a], subsystem=sub3)
    C_big = msub.CauseEffectStructure([c_b, c_ab], subsystem=sub3)
    if sum(c.phi for c in C_small) > sum(c.phi for c in C_big):
        C_small, C_big = C_big, C_small

    def _run_ces_neg_mass():
        dummy = _DummyEMD()
        orig_emd_obj = mdist.EMD
        mdist.EMD = dummy
        try:
            with pyphi.config.override(REPERTOIRE_DISTANCE="L1"):
                mces._emd(list(C_small), list(C_big))
                return True
        finally:
            mdist.EMD = orig_emd_obj

    b_ok, b_det, _ = _try(_run_ces_neg_mass)
    with patches.patch_02_metrics_ces():
        p_ok, p_det, _ = _try(_run_ces_neg_mass)
    rec.add(
        "CES-EMD-NEGMASS-01",
        "metrics.ces",
        "PYPHI-MMS-02",
        "PATCH-02",
        "ces._emd non-negative signatures when sum(C2.phis) > sum(C1.phis)",
        b_ok,
        b_det,
        p_ok,
        p_det,
    )

    # 2h. Control C2: Metric axioms (identity, symmetry, triangle inequality) on valid full-support distributions
    p1 = np.array([0.1, 0.2, 0.3, 0.4])
    p2 = np.array([0.4, 0.3, 0.2, 0.1])
    p3 = np.array([0.25, 0.25, 0.25, 0.25])
    axiom_checks = [
        ("L1_identity", lambda: mdist.l1(p1, p1) == 0.0),
        ("L1_symmetry", lambda: np.isclose(mdist.l1(p1, p2), mdist.l1(p2, p1))),
        ("L1_triangle", lambda: mdist.l1(p1, p2) <= mdist.l1(p1, p3) + mdist.l1(p3, p2) + 1e-12),
        ("KLD_identity", lambda: np.isclose(mdist.kld(p1, p1), 0.0)),
        ("KLD_nonneg", lambda: mdist.kld(p1, p2) >= 0.0 and mdist.kld(p2, p1) >= 0.0),
        ("ENTROPY_DIFF_sym", lambda: np.isclose(mdist.entropy_difference(p1, p2), mdist.entropy_difference(p2, p1))),
        ("ID_identity", lambda: np.isclose(mdist.intrinsic_difference(p1, p1), 0.0)),
        ("AID_identity", lambda: np.isclose(mdist.absolute_intrinsic_difference(p1, p1), 0.0)),
        ("PMI_scalar_zero", lambda: mdist.pointwise_mutual_information(0.0, 0.5) == 0.0),
        ("WPMI_scalar_zero", lambda: mdist.weighted_pointwise_mutual_information(0.0, 0.5) == 0.0),
    ]
    for idx, (nm, fn) in enumerate(axiom_checks, 1):
        b_ok, b_det, val = _try(fn)
        rec.add(
            f"CTRL-METRIC-{idx:02d}",
            "metrics.distribution",
            "CONTROL-C2",
            "NONE",
            f"baseline metric axiom {nm}",
            bool(b_ok and val),
            b_det,
            True,
            "control",
            control=True,
        )


# ---------------------------------------------------------------------------
# Area 3: pyphi/models/ (cmp, cuts, subsystem, mechanism, fmt)
# ---------------------------------------------------------------------------
def run_models_probes(rec: ProbeRecorder, sub3: Subsystem, sia4: Any) -> None:
    # 3a. SystemPartition __eq__ and __hash__ ignore direction (4 probes)
    sp_pairs = [
        (Direction.CAUSE, Direction.EFFECT, (0,), (1, 2)),
        (Direction.CAUSE, Direction.EFFECT, (0, 1), (2,)),
        (Direction.CAUSE, Direction.BIDIRECTIONAL, (0,), (1,)),
        (Direction.EFFECT, Direction.BIDIRECTIONAL, (1,), (0, 2)),
    ]
    for idx, (d1, d2, fn_, tn_) in enumerate(sp_pairs, 1):
        def _check_sp(d1_=d1, d2_=d2, f_=fn_, t_=tn_):
            a = cuts.SystemPartition(d1_, f_, t_)
            b = cuts.SystemPartition(d2_, f_, t_)
            assert a != b, f"{a!r} == {b!r} despite different directions"
            assert hash(a) != hash(b), "identical hashes for different directions"
            return True

        b_ok, b_det, _ = _try(_check_sp)
        with patches.patch_07_models_cuts():
            p_ok, p_det, _ = _try(_check_sp)
        rec.add(
            f"MODEL-SYSPART-DIR-{idx:02d}",
            "models.cuts",
            "PYPHI-MMS-07",
            "PATCH-07",
            f"SystemPartition distinguishes {d1.name} vs {d2.name}",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 3b. Cut.format() crashes with AttributeError (2 probes)
    for idx, c_obj in enumerate(
        [cuts.Cut((0,), (1, 2)), cuts.Cut((0, 1), (2,), sub3.node_labels)], 1
    ):
        def _check_cut_fmt(co=c_obj):
            s = co.format()
            assert isinstance(s, str) and len(s) > 0
            return True

        b_ok, b_det, _ = _try(_check_cut_fmt)
        with patches.patch_07_models_cuts():
            p_ok, p_det, _ = _try(_check_cut_fmt)
        rec.add(
            f"MODEL-CUT-FMT-{idx:02d}",
            "models.cuts",
            "PYPHI-MMS-07",
            "PATCH-07",
            f"Cut.format() succeeds (case {idx})",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 3c. Orderable <= / >= totality failure (4 probes)
    r_a = sub3.find_mice(Direction.CAUSE, (0,)).ria
    r_c = mechanism.RepertoireIrreducibilityAnalysis(
        phi=r_a.phi,
        direction=r_a.direction,
        mechanism=(1,),
        purview=r_a.purview,
        partition=r_a.partition,
        repertoire=r_a.repertoire,
        partitioned_repertoire=r_a.partitioned_repertoire,
        specified_state=r_a.specified_state,
    )
    s_a = msub._null_sia(sub3, phi=0.25)
    s_b = msub._null_sia(Subsystem(sub3.network, sub3.state, (0, 1)), phi=0.25)

    for idx, (nm, x, y) in enumerate(
        [
            ("RIA_le_totality", r_a, r_c),
            ("RIA_ge_totality", r_a, r_c),
            ("SIA3_le_totality", s_a, s_b),
            ("SIA3_ge_totality", s_a, s_b),
        ],
        1,
    ):
        def _check_ord(x_=x, y_=y, name_=nm):
            if "le" in name_:
                assert (x_ <= y_) or (y_ <= x_), "neither x<=y nor y<=x"
            else:
                assert (x_ >= y_) or (y_ >= x_), "neither x>=y nor y>=x"
            return True

        b_ok, b_det, _ = _try(_check_ord)
        with patches.patch_08_models_cmp():
            p_ok, p_det, _ = _try(_check_ord)
        rec.add(
            f"MODEL-ORDERABLE-{idx:02d}",
            "models.cmp",
            "PYPHI-MMS-08",
            "PATCH-08",
            f"Orderable total preorder {nm}",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 3d. numpy_aware_eq dict values, sets, generators (4 probes)
    eq_cases = [
        ("dict_diff_values", lambda: cmp.numpy_aware_eq({"a": 1}, {"a": 2}) is False),
        ("dict_nested_ndarray", lambda: cmp.numpy_aware_eq({"a": np.array([1, 2])}, {"a": np.array([1, 3])}) is False),
        ("set_eq_diff_order", lambda: cmp.numpy_aware_eq({0, 8}, {8, 0}) is True),
        ("generator_iter", lambda: cmp.numpy_aware_eq((i for i in range(3)), (i for i in range(3))) is True),
    ]
    for idx, (nm, fn) in enumerate(eq_cases, 1):
        def _check_eq(f=fn):
            assert f() is True
            return True

        b_ok, b_det, _ = _try(_check_eq)
        with patches.patch_08_models_cmp():
            p_ok, p_det, _ = _try(_check_eq)
        rec.add(
            f"MODEL-NPEQ-{idx:02d}",
            "models.cmp",
            "PYPHI-MMS-08",
            "PATCH-08",
            f"numpy_aware_eq {nm}",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 3e. Hash-equality contract violations on RIA & SIA3 + SIA3.__bool__ negative phi (5 probes)
    r01 = sub3.find_mice(Direction.CAUSE, (0, 1)).ria
    r10 = mechanism.RepertoireIrreducibilityAnalysis(
        phi=r01.phi,
        direction=r01.direction,
        mechanism=(1, 0),
        purview=r01.purview,
        partition=r01.partition,
        repertoire=r01.repertoire,
        partitioned_repertoire=r01.partitioned_repertoire,
        specified_state=r01.specified_state,
    )
    r_diff_state = mechanism.RepertoireIrreducibilityAnalysis(
        phi=r01.phi,
        direction=r01.direction,
        mechanism=r01.mechanism,
        purview=r01.purview,
        partition=r01.partition,
        repertoire=r01.repertoire,
        partitioned_repertoire=r01.partitioned_repertoire,
        specified_state=None,
    )
    s_phi1 = msub._null_sia(sub3, phi=0.5)
    s_phi2 = msub._null_sia(sub3, phi=0.5 + 1e-14)

    hash_cases = [
        ("RIA_permuted_mechanism", r01, r10),
        ("RIA_diff_specified_state", r01, r_diff_state),
        ("SIA3_precision_phi", s_phi1, s_phi2),
    ]
    for idx, (nm, x, y) in enumerate(hash_cases, 1):
        def _check_hc(x_=x, y_=y):
            assert x_ == y_, "precondition x == y failed"
            assert hash(x_) == hash(y_), f"a == b but hash(a) != hash(b)"
            return True

        b_ok, b_det, _ = _try(_check_hc)
        with patches.patch_09_hash_and_bool():
            p_ok, p_det, _ = _try(_check_hc)
        rec.add(
            f"MODEL-HASH-{idx:02d}",
            "models.hash",
            "PYPHI-MMS-09",
            "PATCH-09",
            f"hash contract a==b => hash(a)==hash(b) for {nm}",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    for idx, neg_phi in enumerate([-0.5, -1e-6], 1):
        def _check_bool(v=neg_phi):
            s = msub._null_sia(sub3, phi=v)
            assert bool(s) is False, f"bool(SIA(phi={v})) returned True"
            return True

        b_ok, b_det, _ = _try(_check_bool)
        with patches.patch_09_hash_and_bool():
            p_ok, p_det, _ = _try(_check_bool)
        rec.add(
            f"MODEL-SIA3-BOOL-{idx:02d}",
            "models.subsystem",
            "PYPHI-MMS-09",
            "PATCH-09",
            f"SIA3.__bool__ is False for negative phi={neg_phi}",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 3f. CES.__repr__(REPR_VERBOSITY=0), fmt_number(NaN/±inf), fmt_sia_4(sia4) (5 probes)
    def _check_ces_repr():
        with pyphi.config.override(REPR_VERBOSITY=0):
            s = repr(msub._null_ces(sub3))
            assert "CauseEffectStructure" in s
            return True

    b_ok, b_det, _ = _try(_check_ces_repr)
    with patches.patch_10_repr_and_fmt():
        p_ok, p_det, _ = _try(_check_ces_repr)
    rec.add(
        "MODEL-CES-REPR-01",
        "models.subsystem",
        "PYPHI-MMS-10",
        "PATCH-10",
        "CauseEffectStructure.__repr__ succeeds at REPR_VERBOSITY=0",
        b_ok,
        b_det,
        p_ok,
        p_det,
    )

    for idx, val in enumerate([float("nan"), float("inf"), float("-inf")], 1):
        def _check_fmt_num(v=val):
            with pyphi.config.override(PRINT_FRACTIONS=True):
                s = fmt.fmt_number(v)
                assert isinstance(s, str) and len(s) > 0
                return True

        b_ok, b_det, _ = _try(_check_fmt_num)
        with patches.patch_10_repr_and_fmt():
            p_ok, p_det, _ = _try(_check_fmt_num)
        rec.add(
            f"MODEL-FMTNUM-{idx:02d}",
            "models.fmt",
            "PYPHI-MMS-10",
            "PATCH-10",
            f"fmt_number({val}) does not crash with PRINT_FRACTIONS=True",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    def _check_fmt_sia4():
        s = fmt.fmt_sia_4(sia4)
        assert isinstance(s, str) and "System irreducibility analysis" in s
        return True

    b_ok, b_det, _ = _try(_check_fmt_sia4)
    with patches.patch_10_repr_and_fmt():
        p_ok, p_det, _ = _try(_check_fmt_sia4)
    rec.add(
        "MODEL-FMTSIA4-01",
        "models.fmt",
        "PYPHI-MMS-10",
        "PATCH-10",
        "fmt_sia_4 succeeds on real IIT 4.0 SystemIrreducibilityAnalysis",
        b_ok,
        b_det,
        p_ok,
        p_det,
    )


# ---------------------------------------------------------------------------
# Area 4: pyphi/jsonify.py & model serialization round-trips
# ---------------------------------------------------------------------------
def run_jsonify_probes(rec: ProbeRecorder, net3: Network, sub3: Subsystem, sia4: Any) -> Dict[str, int]:
    warning_counts: Dict[str, int] = {}

    # 4a. _loadable_models() SIA 3.0 vs 4.0 collision & missing IIT 4.0 classes (7 probes)
    missing_classes = [
        ("SystemPartition", cuts.SystemPartition),
        ("NullPhiStructure", new_big_phi.NullPhiStructure),
        ("NullSystemIrreducibilityAnalysis", new_big_phi.NullSystemIrreducibilityAnalysis),
        ("CompleteSystemPartition", cuts.CompleteSystemPartition),
        ("CompleteGeneralKCut", cuts.CompleteGeneralKCut),
        ("CompleteGeneralSetPartition", cuts.CompleteGeneralSetPartition),
    ]
    for idx, (cname, ccls) in enumerate(missing_classes, 1):
        def _check_reg(n=cname, c=ccls):
            lm = jsonify._loadable_models()
            assert n in lm and lm[n] is c, f"{n} missing from _loadable_models()"
            return True

        b_ok, b_det, _ = _try(_check_reg)
        with patches.patch_05_jsonify_core():
            p_ok, p_det, _ = _try(_check_reg)
        rec.add(
            f"JSON-REG-{idx:02d}",
            "jsonify",
            "PYPHI-MMS-05",
            "PATCH-05",
            f"_loadable_models() registers {cname}",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    def _check_sia_collision():
        lm = jsonify._loadable_models()
        vals = set(lm.values())
        assert msub.SystemIrreducibilityAnalysis in vals, "IIT 3.0 SIA overwritten by IIT 4.0 SIA"
        assert new_big_phi.SystemIrreducibilityAnalysis in vals
        return True

    b_ok, b_det, _ = _try(_check_sia_collision)
    with patches.patch_05_jsonify_core():
        p_ok, p_det, _ = _try(_check_sia_collision)
    rec.add(
        "JSON-SIA-COLLISION-01",
        "jsonify",
        "PYPHI-MMS-05",
        "PATCH-05",
        "_loadable_models() preserves both IIT 3.0 and IIT 4.0 SystemIrreducibilityAnalysis",
        b_ok,
        b_det,
        p_ok,
        p_det,
    )

    # 4b. NumPy scalar serialization (5 failing scalars + 2 control scalars)
    bad_scalars = [
        ("int8", np.int8(7)),
        ("int16", np.int16(17)),
        ("uint8", np.uint8(3)),
        ("float32", np.float32(0.5)),
        ("bool_", np.bool_(True)),
    ]
    for idx, (nm, val) in enumerate(bad_scalars, 1):
        def _check_sc(v=val):
            s = jsonify.dumps(v)
            loaded = jsonify.loads(s)
            assert loaded == v.item()
            return True

        b_ok, b_det, _ = _try(_check_sc)
        with patches.patch_05_jsonify_core():
            p_ok, p_det, _ = _try(_check_sc)
        rec.add(
            f"JSON-SCALAR-{idx:02d}",
            "jsonify",
            "PYPHI-MMS-05",
            "PATCH-05",
            f"jsonify.dumps/loads handles np.{nm}",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 4c. Object round-trips (failing under baseline, fixed under PATCH-05 + PATCH-06)
    ps_real = new_big_phi.phi_structure(sub3)
    ps_null = new_big_phi.NullPhiStructure()
    nsia = new_big_phi.NullSystemIrreducibilityAnalysis()
    sp = cuts.SystemPartition(Direction.CAUSE, (0,), (1, 2))
    gkc = cuts.GeneralKCut((0, 1), np.array([[0, 1], [0, 0]], dtype=int))
    sia3_null = msub._null_sia(sub3)

    roundtrip_targets = [
        ("SystemPartition", sp, lambda o, l: type(l) is cuts.SystemPartition and l == o),
        ("NullSystemIrreducibilityAnalysis", nsia, lambda o, l: type(l) is new_big_phi.NullSystemIrreducibilityAnalysis),
        ("NullPhiStructure", ps_null, lambda o, l: type(l) is new_big_phi.NullPhiStructure),
        ("PhiStructure_Analytical", ps_real, lambda o, l: type(l) is new_big_phi.PhiStructure and len(l.distinctions) == len(o.distinctions)),
        ("SIA3_null", sia3_null, lambda o, l: type(l) is msub.SystemIrreducibilityAnalysis and l == o),
        ("GeneralKCut_ndarray", gkc, lambda o, l: type(l) is cuts.GeneralKCut and isinstance(l._cut_matrix, np.ndarray) and l == o),
    ]
    for idx, (nm, obj, pred) in enumerate(roundtrip_targets, 1):
        def _check_rt(o=obj, pr=pred, name_=nm):
            with warnings.catch_warnings(record=True) as w:
                warnings.simplefilter("always")
                s = jsonify.dumps(o)
                loaded = jsonify.loads(s)
            warning_counts[name_] = len(w)
            assert pr(o, loaded), f"roundtrip predicate failed: type={type(loaded).__name__}"
            return True

        b_ok, b_det, _ = _try(_check_rt)
        with patches.patch_05_jsonify_core(), patches.patch_06_model_json_hooks():
            p_ok, p_det, _ = _try(_check_rt)
        rec.add(
            f"JSON-RT-{idx:02d}",
            "jsonify",
            "PYPHI-MMS-06",
            "PATCH-05+06",
            f"jsonify round-trip fidelity for {nm}",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 4d. Control C2: working baseline round-trips (Network, Subsystem, Cut, SIA4, RIA) + log PyPhiWarning drops
    for idx, (nm, obj) in enumerate(
        [
            ("Network", net3),
            ("Subsystem", sub3),
            ("Cut", cuts.Cut((0,), (1, 2))),
            ("SIA4", sia4),
            ("RIA", sub3.find_mice(Direction.CAUSE, (0,)).ria),
        ],
        1,
    ):
        def _check_ctrl_rt(o=obj, name_=nm):
            with warnings.catch_warnings(record=True) as w:
                warnings.simplefilter("always")
                s = jsonify.dumps(o)
                loaded = jsonify.loads(s)
            warning_counts[name_] = len(w)
            assert type(loaded) is type(o) and loaded == o
            return True

        b_ok, b_det, val = _try(_check_ctrl_rt)
        rec.add(
            f"CTRL-JSON-{idx:02d}",
            "jsonify",
            "CONTROL-C2",
            "NONE",
            f"baseline jsonify round-trip {nm} (warnings={warning_counts.get(nm, 0)})",
            bool(b_ok and val),
            b_det,
            True,
            "control",
            control=True,
        )

    return warning_counts


# ---------------------------------------------------------------------------
# Area 5: pyphi/compute/network.py & pyphi/compute/subsystem.py
# ---------------------------------------------------------------------------
def run_compute_probes(rec: ProbeRecorder, net2: Network, sub2: Subsystem) -> None:
    # 5a. Serial compute.subsystem.sia & compute.network.major_complex / all_complexes / condensed
    # fail with MissingOptionalDependenciesError because PARALLEL_CUT_EVALUATION dict is truthy!
    compute_serial_cases = [
        (
            "csub_sia_serial",
            lambda: csub.sia(sub2),
        ),
        (
            "cnet_major_complex_serial",
            lambda: cnet.major_complex(net2, (0, 0)),
        ),
        (
            "cnet_all_complexes_serial",
            lambda: list(cnet.all_complexes(net2, (0, 0))),
        ),
        (
            "cnet_condensed_serial",
            lambda: cnet.condensed(net2, (0, 0)),
        ),
    ]
    for idx, (nm, fn) in enumerate(compute_serial_cases, 1):
        def _check_ser(f=fn):
            with pyphi.config.override(
                SYSTEM_PARTITION_TYPE="DIRECTED_BI",
                CES_DISTANCE="SUM_SMALL_PHI",
                SYSTEM_CUTS="3.0_STYLE",
            ):
                res = f()
                assert res is not None
                return True

        b_ok, b_det, _ = _try(_check_ser)
        with patches.patch_01_compute_subsystem():
            p_ok, p_det, _ = _try(_check_ser)
        rec.add(
            f"COMP-SERIAL-{idx:02d}",
            "compute",
            "PYPHI-MMS-01",
            "PATCH-01",
            f"serial {nm} succeeds without pyphi[parallel]",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 5b. CONCEPT_STYLE kwargs + ConceptStyleSystem.concept(directions/progress) (2 probes)
    for idx, (nm, call_kwargs) in enumerate(
        [
            ("CONCEPT_STYLE_no_kwargs", {}),
            ("CONCEPT_STYLE_with_kwargs", {"parallel": False}),
        ],
        1,
    ):
        def _check_cs(kw=call_kwargs):
            with pyphi.config.override(
                SYSTEM_CUTS="CONCEPT_STYLE",
                SYSTEM_PARTITION_TYPE="DIRECTED_BI",
                CES_DISTANCE="SUM_SMALL_PHI",
            ):
                res = csub.sia(sub2, **kw)
                assert res is not None and hasattr(res, "phi")
                return True

        b_ok, b_det, _ = _try(_check_cs)
        with patches.patch_01_compute_subsystem():
            p_ok, p_det, _ = _try(_check_cs)
        rec.add(
            f"COMP-CONCEPTSTYLE-{idx:02d}",
            "compute.subsystem",
            "PYPHI-MMS-01",
            "PATCH-01",
            f"compute.subsystem.sia {nm}",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 5c. compute.network.all_complexes & major_complex total overcount on disconnected node (2 probes)
    # Build a 3-node network where node 2 has 0 inputs and 0 outputs (causally_significant_nodes = (0, 1))
    eps = 0.05
    tpm_iso = np.full((8, 3), 0.5)
    for idx_s in range(8):
        s0, s1 = idx_s & 1, (idx_s >> 1) & 1
        tpm_iso[idx_s, 0] = 1.0 - eps if s1 else eps
        tpm_iso[idx_s, 1] = 1.0 - eps if s0 else eps
        tpm_iso[idx_s, 2] = 0.5
    cm_iso = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]], dtype=int)
    net_iso = Network(tpm_iso, cm=cm_iso, node_labels=("A", "B", "ISO"))
    expected_total = 2 ** len(net_iso.causally_significant_nodes) - 1  # 3, not 7

    for idx, fn_name in enumerate(("all_complexes", "major_complex"), 1):
        def _check_total(nm=fn_name):
            captured: List[int] = []
            orig_mr = cnet.MapReduce

            class _SpyMR(orig_mr):
                def __init__(self, *a, **kw):
                    captured.append(kw.get("total"))
                    super().__init__(*a, **kw)

            cnet.MapReduce = _SpyMR
            try:
                with pyphi.config.override(
                    SYSTEM_PARTITION_TYPE="DIRECTED_BI",
                    CES_DISTANCE="SUM_SMALL_PHI",
                ):
                    with patches.patch_01_compute_subsystem():
                        getattr(cnet, nm)(net_iso, (0, 0, 0))
            finally:
                cnet.MapReduce = orig_mr
            assert captured == [expected_total], f"total={captured} != expected {expected_total}"
            return True

        b_ok, b_det, _ = _try(_check_total)
        with patches.patch_11_compute_network():
            p_ok, p_det, _ = _try(_check_total)
        rec.add(
            f"COMP-TOTAL-{idx:02d}",
            "compute.network",
            "PYPHI-MMS-11",
            "PATCH-11",
            f"compute.network.{fn_name} uses causally_significant_nodes total={expected_total} (not 7)",
            b_ok,
            b_det,
            p_ok,
            p_det,
        )

    # 5d. Legacy-vs-4.0 friction probe: sia_partitions rejects default IIT 4.0 GENERAL/SET_UNI/BI
    for idx, scheme in enumerate(("SET_UNI/BI", "GENERAL"), 1):
        def _check_fric(sc=scheme):
            with pyphi.config.override(SYSTEM_PARTITION_TYPE=sc):
                csub.sia_partitions((0, 1))
            return True

        b_ok, b_det, _ = _try(_check_fric)
        rec.add(
            f"COMP-FRICTION-{idx:02d}",
            "compute.subsystem",
            "PYPHI-MMS-11-FRICTION",
            "DOCUMENTED",
            f"compute.subsystem.sia_partitions raises ValueError under IIT 4.0 scheme {scheme}",
            b_ok,
            b_det,
            None,
            "documented legacy 3.0 vs 4.0 API boundary",
        )


# ---------------------------------------------------------------------------
# Control C1: Canonical exact IIT 4.0 sia() invariance under all_patches()
# ---------------------------------------------------------------------------
def run_canonical_sia_invariance(
    networks: List[Tuple[str, Network, List[Tuple[int, ...]]]]
) -> Tuple[List[Dict[str, Any]], float, int]:
    rows: List[Dict[str, Any]] = []
    max_delta = 0.0
    sia_calls = 0

    for net_name, net, states in networks:
        for state in states:
            sub_base = Subsystem(net, state)
            s_base = new_big_phi.sia(sub_base)
            sia_calls += 1

            with patches.all_patches():
                sub_patch = Subsystem(net, state)
                s_patch = new_big_phi.sia(sub_patch)
                sia_calls += 1

            delta = abs(float(s_base.phi) - float(s_patch.phi))
            max_delta = max(max_delta, delta)
            state_match = s_base.system_state == s_patch.system_state
            part_match = repr(s_base.partition) == repr(s_patch.partition)
            rows.append(
                {
                    "network": net_name,
                    "state": "".join(map(str, state)),
                    "phi_baseline": float(s_base.phi),
                    "phi_patched": float(s_patch.phi),
                    "abs_delta_phi": delta,
                    "system_state_match": state_match,
                    "partition_match": part_match,
                }
            )
    return rows, max_delta, sia_calls


# ---------------------------------------------------------------------------
# Control C3: Teardown identity verification for all 11 patches
# ---------------------------------------------------------------------------
def verify_patch_teardowns() -> List[Dict[str, Any]]:
    targets = [
        ("PATCH-01", "PYPHI-MMS-01", patches.patch_01_compute_subsystem, [(csub, "_ces"), (csub, "_sia_map_reduce"), (csub.ConceptStyleSystem, "concept"), (csub, "sia_concept_style")]),
        ("PATCH-02", "PYPHI-MMS-02", patches.patch_02_metrics_ces, [(mces, "emd_concept_distance"), (mces, "_emd"), (mces, "emd")]),
        ("PATCH-03", "PYPHI-MMS-03", patches.patch_03_distribution, [(distribution, "unflatten"), (distribution, "independent")]),
        ("PATCH-04", "PYPHI-MMS-04", patches.patch_04_metrics_distribution, [(mdist, "l1"), (mdist, "psq2"), (mdist, "mp2q"), (mdist, "intrinsic_difference"), (mdist, "pointwise_mutual_information_vector")]),
        ("PATCH-05", "PYPHI-MMS-05", patches.patch_05_jsonify_core, [(jsonify, "_loadable_models"), (jsonify, "_push_metadata"), (jsonify, "jsonify")]),
        ("PATCH-06", "PYPHI-MMS-06", patches.patch_06_model_json_hooks, [(new_big_phi.SystemIrreducibilityAnalysis, "to_json"), (msub.SystemIrreducibilityAnalysis, "to_json"), (cuts.GeneralKCut, "from_json")]),
        ("PATCH-07", "PYPHI-MMS-07", patches.patch_07_models_cuts, [(cuts.SystemPartition, "__eq__"), (cuts.SystemPartition, "__hash__"), (cuts.Cut, "format")]),
        ("PATCH-08", "PYPHI-MMS-08", patches.patch_08_models_cmp, [(cmp.Orderable, "__le__"), (cmp.Orderable, "__ge__"), (cmp, "numpy_aware_eq")]),
        ("PATCH-09", "PYPHI-MMS-09", patches.patch_09_hash_and_bool, [(mechanism.RepertoireIrreducibilityAnalysis, "__hash__"), (msub.SystemIrreducibilityAnalysis, "__hash__"), (msub.SystemIrreducibilityAnalysis, "__bool__")]),
        ("PATCH-10", "PYPHI-MMS-10", patches.patch_10_repr_and_fmt, [(msub.CauseEffectStructure, "__repr__"), (fmt, "fmt_number"), (fmt, "fmt_sia_4")]),
        ("PATCH-11", "PYPHI-MMS-11", patches.patch_11_compute_network, [(cnet, "all_complexes"), (cnet, "major_complex")]),
    ]
    out: List[Dict[str, Any]] = []
    for pid, iid, cm_fn, attrs in targets:
        before = [(o, a, getattr(o, a)) for o, a in attrs]
        with cm_fn():
            changed = all(getattr(o, a) is not orig for o, a, orig in before)
        restored = all(getattr(o, a) is orig for o, a, orig in before)
        out.append(
            {
                "patch_id": pid,
                "issue_id": iid,
                "attrs_checked": len(attrs),
                "changed_in_context": changed,
                "exact_teardown_restored": restored,
            }
        )
    return out


# ---------------------------------------------------------------------------
# Upstream issue catalog
# ---------------------------------------------------------------------------
def build_issue_catalog(probe_rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    catalog = [
        {
            "issue_id": "PYPHI-MMS-01",
            "severity": "Critical",
            "module": "pyphi/compute/subsystem.py",
            "lines": "200, 205, 313, 360, 435",
            "patch_id": "PATCH-01",
            "title": "Truthy dict config.PARALLEL_CUT_EVALUATION passed as parallel= breaks all serial compute.sia/major_complex calls; CONCEPT_STYLE crashes on kwargs & ConceptStyleSystem.concept",
            "minimal_reproducer": "pyphi.compute.subsystem.sia(sub)  # raises MissingOptionalDependenciesError even with PARALLEL=False",
        },
        {
            "issue_id": "PYPHI-MMS-02",
            "severity": "Critical",
            "module": "pyphi/metrics/ces.py",
            "lines": "169, 184-188, 209",
            "patch_id": "PATCH-02",
            "title": "ces.emd() calls distribution.EMD.compute(concepts_only_in_C1, concepts_only_in_C2) instead of _emd(); _emd() assigns negative mass to d2[-1] when sum(C2.phis) > sum(C1.phis)",
            "minimal_reproducer": "pyphi.metrics.ces.emd(C1, C2)  # TypeError on 2-arg call to EMD.compute",
        },
        {
            "issue_id": "PYPHI-MMS-03",
            "severity": "Critical",
            "module": "pyphi/distribution.py",
            "lines": "59-72, 146-165",
            "patch_id": "PATCH-03",
            "title": "distribution.unflatten() swaps arguments to repertoire_shape(purview, N) causing 100% TypeError crash; independent() fails on float outer products and crashes on 0-d arrays",
            "minimal_reproducer": "pyphi.distribution.unflatten(np.full(4, 0.25), (0, 2), 3)  # TypeError: argument of type 'int' is not iterable",
        },
        {
            "issue_id": "PYPHI-MMS-04",
            "severity": "High",
            "module": "pyphi/metrics/distribution.py",
            "lines": "224-233, 286-296, 320-322, 345, 588, 661-666",
            "patch_id": "PATCH-04",
            "title": "pointwise_mutual_information_vector/APMI convert +-inf to +-1.797e308 poisoning GID; mp2q returns NaN on shared zeros; psq2/mp2q use len(p) instead of p.size on n-D repertoires; ID returns +inf contradicting docstring; l1/hamming_emd crash on lists",
            "minimal_reproducer": "pyphi.metrics.distribution.pointwise_mutual_information_vector(np.array([0.,1.]), np.array([.5,.5]))  # [-1.79769313e+308, 1.]",
        },
        {
            "issue_id": "PYPHI-MMS-05",
            "severity": "High",
            "module": "pyphi/jsonify.py",
            "lines": "54-98, 137-145",
            "patch_id": "PATCH-05",
            "title": "_loadable_models() name collision overwrites IIT 3.0 SIA with IIT 4.0 SIA and omits SystemPartition/NullPhiStructure/NullSIA/Complete* classes; jsonify() crashes on np.int8/int16/uint8/float32/bool_",
            "minimal_reproducer": "pyphi.jsonify.loads(pyphi.jsonify.dumps(SystemPartition(Direction.CAUSE, (0,), (1,))))  # KeyError: 'SystemPartition'",
        },
        {
            "issue_id": "PYPHI-MMS-06",
            "severity": "High",
            "module": "pyphi/new_big_phi/__init__.py, pyphi/models/subsystem.py, pyphi/models/cuts.py, pyphi/relations.py",
            "lines": "nbp:159-165, sub:422-432, cuts:327-332, rel:299-345",
            "patch_id": "PATCH-06",
            "title": "JSON round-trip crashes on PhiStructure (AnalyticalRelations not iterable), NullPhiStructure/NullSIA (KeyError '_ties'), SIA3 (AttributeError 'small_phi_time'), and GeneralKCut (_cut_matrix becomes tuple)",
            "minimal_reproducer": "pyphi.jsonify.dumps(pyphi.new_big_phi.NullPhiStructure())  # KeyError: '_ties'",
        },
        {
            "issue_id": "PYPHI-MMS-07",
            "severity": "High",
            "module": "pyphi/models/cuts.py",
            "lines": "189-190, 202-225",
            "patch_id": "PATCH-07",
            "title": "SystemPartition.__eq__/__hash__ inherit Cut and silently ignore .direction (CAUSE == EFFECT); Cut.format() always crashes with AttributeError",
            "minimal_reproducer": "SystemPartition(Direction.CAUSE, (0,), (1,)) == SystemPartition(Direction.EFFECT, (0,), (1,))  # True",
        },
        {
            "issue_id": "PYPHI-MMS-08",
            "severity": "High",
            "module": "pyphi/models/cmp.py",
            "lines": "60-76, 100-115",
            "patch_id": "PATCH-08",
            "title": "Orderable violates total preorder (a <= b and b <= a both False for distinct equal-order_by objects); numpy_aware_eq ignores dict values, mishandles sets, crashes on generators",
            "minimal_reproducer": "pyphi.models.cmp.numpy_aware_eq({'a': 1}, {'a': 2})  # True",
        },
        {
            "issue_id": "PYPHI-MMS-09",
            "severity": "High",
            "module": "pyphi/models/mechanism.py, pyphi/models/subsystem.py",
            "lines": "mech:391-413, sub:402-420",
            "patch_id": "PATCH-09",
            "title": "Hash-equality contract violations (a == b but hash(a) != hash(b)) in RIA and SIA3; SIA3.__bool__ returns True for negative phi",
            "minimal_reproducer": "bool(pyphi.models.subsystem._null_sia(sub, phi=-0.5))  # True",
        },
        {
            "issue_id": "PYPHI-MMS-10",
            "severity": "Medium",
            "module": "pyphi/models/subsystem.py, pyphi/models/fmt.py",
            "lines": "sub:126-129, fmt:385-408, fmt:688-735",
            "patch_id": "PATCH-10",
            "title": "CauseEffectStructure.__repr__ crashes at REPR_VERBOSITY=0 (missing subsystem attr); fmt_number crashes on NaN/±inf; fmt_sia_4 crashes on real IIT 4.0 SIA",
            "minimal_reproducer": "pyphi.models.fmt.fmt_sia_4(pyphi.new_big_phi.sia(sub))  # AttributeError: 'SystemIrreducibilityAnalysis' object has no attribute 'phi_structure'",
        },
        {
            "issue_id": "PYPHI-MMS-11",
            "severity": "Medium",
            "module": "pyphi/compute/network.py",
            "lines": "93, 126-138",
            "patch_id": "PATCH-11",
            "title": "all_complexes() and major_complex() hardcode total=2**len(network)-1 instead of causally_significant_nodes and major_complex fails to forward subsystem kwargs",
            "minimal_reproducer": "cnet.all_complexes(net_with_isolated_node, state)  # passes total=7 for 3 subsystems",
        },
    ]

    for item in catalog:
        iid = item["issue_id"]
        matching = [r for r in probe_rows if r["issue_id"] == iid]
        item["probes_total"] = len(matching)
        item["baseline_failures"] = sum(1 for r in matching if not r["baseline_ok"])
        item["patched_passes"] = sum(1 for r in matching if r["patched_ok"] is True)
        item["reproduced"] = item["baseline_failures"] > 0
        item["patch_verified"] = item["patched_passes"] == item["probes_total"] and item["probes_total"] > 0
    return catalog


def main() -> None:
    ap = argparse.ArgumentParser(description="PyPhi 4.0 models/metrics/jsonify/compute audit")
    ap.add_argument("--jobs", type=int, default=1, help="Max worker jobs (capped at 2; audit runs serially)")
    args = ap.parse_args()
    if args.jobs > 2:
        raise ValueError("--jobs must be <= 2")

    t0 = time.monotonic()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Pre-run SHA-256 manifest of site-packages/pyphi/
    manifest_before = pyphi_disk_manifest()

    # Build canonical networks & fixtures
    networks = build_canonical_networks()
    net2 = networks[0][1]
    sub2 = Subsystem(net2, (0, 0))
    net3 = networks[2][1]
    sub3 = Subsystem(net3, (1, 0, 0))
    sia4 = new_big_phi.sia(sub3)
    extra_sia_calls = 1

    # Run all 5 audit probe areas
    rec = ProbeRecorder()
    run_distribution_probes(rec)
    run_metrics_probes(rec, sub3)
    run_models_probes(rec, sub3, sia4)
    warning_counts = run_jsonify_probes(rec, net3, sub3, sia4)
    run_compute_probes(rec, net2, sub2)

    # Control C1: canonical exact IIT 4.0 sia() invariance under all_patches()
    invariance_rows, max_delta_phi, inv_sia_calls = run_canonical_sia_invariance(networks)
    total_sia_calls = inv_sia_calls + extra_sia_calls

    # Control C3: teardown identity check + post-run SHA-256 manifest
    teardown_rows = verify_patch_teardowns()
    manifest_after = pyphi_disk_manifest()
    disk_diff = [
        k for k in set(manifest_before) | set(manifest_after)
        if manifest_before.get(k) != manifest_after.get(k)
    ]

    # Issue catalog
    issues = build_issue_catalog(rec.rows)

    # Controls C1-C3
    c1_pass = (
        max_delta_phi == 0.0
        and all(r["system_state_match"] and r["partition_match"] for r in invariance_rows)
    )
    ctrl_probes = [r for r in rec.rows if r["control"]]
    c2_pass = len(ctrl_probes) > 0 and all(r["baseline_ok"] for r in ctrl_probes)
    c3_pass = (
        len(disk_diff) == 0
        and all(t["changed_in_context"] and t["exact_teardown_restored"] for t in teardown_rows)
    )

    # Hypotheses H1-H6
    area1_issues = [i for i in issues if i["issue_id"] in ("PYPHI-MMS-02", "PYPHI-MMS-03", "PYPHI-MMS-04")]
    area1_probes_repro = sum(i["baseline_failures"] for i in area1_issues)
    h1_supported = all(i["reproduced"] for i in area1_issues) and area1_probes_repro >= 8

    area2_issues = [i for i in issues if i["issue_id"] in ("PYPHI-MMS-07", "PYPHI-MMS-08", "PYPHI-MMS-09", "PYPHI-MMS-10")]
    area2_probes_repro = sum(i["baseline_failures"] for i in area2_issues)
    h2_supported = all(i["reproduced"] for i in area2_issues) and area2_probes_repro >= 8

    area3_issues = [i for i in issues if i["issue_id"] in ("PYPHI-MMS-05", "PYPHI-MMS-06")]
    area3_probes_repro = sum(i["baseline_failures"] for i in area3_issues)
    h3_supported = all(i["reproduced"] for i in area3_issues) and area3_probes_repro >= 6

    area4_issues = [i for i in issues if i["issue_id"] in ("PYPHI-MMS-01", "PYPHI-MMS-11")]
    friction_probes = [r for r in rec.rows if r["issue_id"] == "PYPHI-MMS-11-FRICTION" and not r["baseline_ok"]]
    h4_supported = all(i["reproduced"] for i in area4_issues) and len(friction_probes) == 2

    h5_supported = all(i["patch_verified"] for i in issues) and c1_pass and c3_pass
    elapsed = time.monotonic() - t0
    h6_supported = len(disk_diff) == 0 and elapsed < 45.0

    verdicts = {
        "H1": "SUPPORTED" if h1_supported else "REFUTED",
        "H2": "SUPPORTED" if h2_supported else "REFUTED",
        "H3": "SUPPORTED" if h3_supported else "REFUTED",
        "H4": "SUPPORTED" if h4_supported else "REFUTED",
        "H5": "SUPPORTED" if h5_supported else "REFUTED",
        "H6": "SUPPORTED" if h6_supported else "REFUTED",
    }
    controls = {
        "C1_canonical_sia_invariance": c1_pass,
        "C2_valid_baseline_inputs": c2_pass,
        "C3_disk_sha256_and_teardown": c3_pass,
    }

    # Write CSVs
    with (RESULTS_DIR / "probe_matrix.csv").open("w", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "probe_id", "area", "issue_id", "patch_id", "description",
                "control", "baseline_ok", "baseline_detail", "patched_ok", "patched_detail",
            ],
        )
        w.writeheader()
        w.writerows(rec.rows)

    with (RESULTS_DIR / "patch_verification.csv").open("w", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "patch_id", "issue_id", "attrs_checked",
                "changed_in_context", "exact_teardown_restored",
            ],
        )
        w.writeheader()
        w.writerows(teardown_rows)

    with (RESULTS_DIR / "canonical_sia_invariance.csv").open("w", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "network", "state", "phi_baseline", "phi_patched",
                "abs_delta_phi", "system_state_match", "partition_match",
            ],
        )
        w.writeheader()
        w.writerows(invariance_rows)

    non_ctrl = [r for r in rec.rows if not r["control"]]
    patchable = [r for r in non_ctrl if r["patched_ok"] is not None]

    audit_payload = {
        "study": "pyphi_models_metrics_distance_serialization_audit",
        "pyphi_pinned_commit": "b78d0e342",
        "pyphi_files_hashed": len(manifest_before),
        "pyphi_files_modified_on_disk": len(disk_diff),
        "graphillion_stub_disclosure": "Unused graphillion.py stub exists in site-packages; audit uses RELATION_COMPUTATION='ANALYTICAL' and never relies on graphillion.",
        "pyemd_optional_disclosure": "pyemd is not installed in this environment; ces.emd() and ces._emd() bugs are verified with a strict signature-checking dummy EMD backend.",
        "jsonify_pyphi_warning_counts": warning_counts,
        "issues_total": len(issues),
        "issues_reproduced": sum(1 for i in issues if i["reproduced"]),
        "patches_verified": sum(1 for i in issues if i["patch_verified"]),
        "issues": issues,
    }
    (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit_payload, indent=2) + "\n")

    summary_payload = {
        "study": "pyphi_models_metrics_distance_serialization_audit",
        "runtime_seconds": round(elapsed, 3),
        "total_probes": len(rec.rows),
        "defect_probes": len(non_ctrl),
        "control_probes": len(ctrl_probes),
        "baseline_defect_failures": sum(1 for r in non_ctrl if not r["baseline_ok"]),
        "patchable_probes": len(patchable),
        "patched_passes": sum(1 for r in patchable if r["patched_ok"] is True),
        "exact_iit4_sia_calls": total_sia_calls,
        "canonical_states_checked": len(invariance_rows),
        "max_abs_delta_phi": max_delta_phi,
        "issues_reproduced": audit_payload["issues_reproduced"],
        "issues_total": audit_payload["issues_total"],
        "patches_verified": audit_payload["patches_verified"],
        "pyphi_files_hashed": len(manifest_before),
        "pyphi_files_modified_on_disk": len(disk_diff),
        "controls": controls,
        "controls_passed": sum(1 for v in controls.values() if v),
        "verdicts": verdicts,
        "hypotheses_supported": sum(1 for v in verdicts.values() if v == "SUPPORTED"),
    }
    (RESULTS_DIR / "summary.json").write_text(json.dumps(summary_payload, indent=2) + "\n")

    # Deterministic CI-friendly summary lines
    print(f"STUDY: pyphi_models_metrics_distance_serialization_audit")
    print(f"PROBES: total={summary_payload['total_probes']} defect={summary_payload['defect_probes']} control={summary_payload['control_probes']} baseline_failures={summary_payload['baseline_defect_failures']} patched_passes={summary_payload['patched_passes']}/{summary_payload['patchable_probes']}")
    print(f"ISSUES: reproduced={summary_payload['issues_reproduced']}/{summary_payload['issues_total']} patches_verified={summary_payload['patches_verified']}/{summary_payload['issues_total']}")
    print(f"CANONICAL_SIA: calls={total_sia_calls} states={len(invariance_rows)} max_abs_delta_phi={max_delta_phi:.1f}")
    print(f"DISK_SHA256: hashed={len(manifest_before)} modified={len(disk_diff)}")
    print(f"CONTROLS: {summary_payload['controls_passed']}/3 C1={c1_pass} C2={c2_pass} C3={c3_pass}")
    print("VERDICTS: " + " ".join(f"{k}={v}" for k, v in verdicts.items()))
    print(f"RUNTIME_S: {elapsed:.2f}")


if __name__ == "__main__":
    main()
