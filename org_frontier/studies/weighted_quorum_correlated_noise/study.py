"""Correlated input noise across all 12 n=3,4 monotone weighted-quorum classes.

Run from the repo root:
    python -m org_frontier.studies.weighted_quorum_correlated_noise.study --quick
    python -m org_frontier.studies.weighted_quorum_correlated_noise.study --write --jobs 2

Hypotheses are pre-registered in hypotheses.md (Commit 1: 802d13a2).
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
import warnings
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    cm_numeric,
    gate_c1,
    labels_for,
    table_of,
)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

# All 12 complement-distinct non-dummy monotone weighted-quorum classes for n in {3, 4}
CLASSES = [
    # (id, weights, q, kind, self_dual)
    ("111q1", (1, 1, 1), 1, "counting_extreme", False),
    ("111q2", (1, 1, 1), 2, "counting_interior", True),
    ("211q2", (2, 1, 1), 2, "asymmetric", False),
    ("1111q1", (1, 1, 1, 1), 1, "counting_extreme", False),
    ("1111q2", (1, 1, 1, 1), 2, "counting_interior", False),
    ("2111q2", (2, 1, 1, 1), 2, "asymmetric", False),
    ("2111q3", (2, 1, 1, 1), 3, "asymmetric", True),
    ("2211q2", (2, 2, 1, 1), 2, "asymmetric", False),
    ("2211q3", (2, 2, 1, 1), 3, "asymmetric", False),
    ("3111q3", (3, 1, 1, 1), 3, "asymmetric", False),
    ("3211q3", (3, 2, 1, 1), 3, "asymmetric", False),
    ("3221q4", (3, 2, 2, 1), 4, "asymmetric", False),
]

CLASS_BY_ID = {c[0]: c for c in CLASSES}
ETAS = (0.10, 0.20, 0.40)
RHOS = (0.0, 0.25, 0.50, 0.75, 1.0)

UNIQUE_LEADER_IDS = ["211q2", "2111q2", "2111q3", "3111q3", "3211q3", "3221q4"]
UNIQUE_LEADER_DET_CORE = ["211q2", "2111q2", "3111q3", "3211q3"]
UNIQUE_LEADER_ZERO_DET = ["2111q3", "3221q4"]

# Fast deterministic CI subset (~10-15 s)
QUICK_CASES = [
    ("111q1", 0.10, 0.0),
    ("111q2", 0.20, 1.0),
    ("211q2", 0.20, 0.50),
    ("211q2", 0.20, 1.0),
    ("2211q2", 0.40, 0.0),
    ("2211q2", 0.40, 1.0),
]


def correlated_tpm(table: tuple[int, ...], n: int, eta: float, rho: float) -> np.ndarray:
    """Mixture: with prob rho one shared flip of all observed bits, else independent flips."""
    tpm = np.zeros((2 ** (n + 1), n + 1))
    full = (1 << n) - 1
    for state in range(len(tpm)):
        actual = state >> 1
        p = 0.0
        for observed, output in enumerate(table):
            d = (actual ^ observed).bit_count()
            indep = (eta ** d) * ((1.0 - eta) ** (n - d))
            shared = (eta if observed == (actual ^ full) else 0.0) + (
                (1.0 - eta) if observed == actual else 0.0
            )
            p += output * (rho * shared + (1.0 - rho) * indep)
        tpm[state, 0] = p
        tpm[state, 1:] = state & 1
    return tpm


def commit_tpm(table: tuple[int, ...], n: int, eta: float) -> np.ndarray:
    tpm = np.zeros((2 ** (n + 1), n + 1))
    for state in range(len(tpm)):
        out = table[state >> 1]
        tpm[state, 0] = (1.0 - eta) if out else eta
        tpm[state, 1:] = state & 1
    return tpm


def eval_case(args: tuple[str, float, float]) -> dict:
    cid, eta, rho = args
    _, weights, q, kind, self_dual = CLASS_BY_ID[cid]
    n = len(weights)
    t0 = time.time()
    labels = labels_for(n)
    table = table_of(weights, q)
    tpm = correlated_tpm(table, n, eta, rho)

    c2_tpm_ok = True
    if rho == 0.0:
        c2_tpm_ok = bool(np.allclose(tpm, input_tpm(table, n, eta), atol=1e-12, rtol=0))
        if not c2_tpm_ok:
            raise AssertionError(f"C2 TPM mismatch for {cid} eta={eta}")
    c3_tpm_ok = True
    if rho == 1.0 and self_dual:
        c3_tpm_ok = bool(np.allclose(tpm, commit_tpm(table, n, eta), atol=1e-12, rtol=0))
        if not c3_tpm_ok:
            raise AssertionError(f"C3 TPM mismatch for {cid} eta={eta}")

    s_levels = sorted({round(float(v), 12) for v in tpm[:, 0]})
    cm = cm_numeric(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    full = tuple(range(n + 1))

    whole_max = 0.0
    whole_min = 0.0
    top_phi = 0.0
    per_state = []
    warn_msgs: list[str] = []

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        for index in reachable_states(tpm, n + 1):
            state = tuple((index >> i) & 1 for i in range(n + 1))
            subs = list(new_big_phi.reachable_subsystems(net, net.node_indices, state))
            phis: dict[tuple[int, ...], float] = {}
            whole_cut = None
            for s in subs:
                sia = new_big_phi.sia(s)
                key = tuple(s.node_indices)
                val = float(sia.phi)
                phis[key] = val
                if key == full:
                    whole_cut = str(sia.partition) if sia.partition is not None else "None"
            w_val = phis.get(full, 0.0)
            whole_max = max(whole_max, w_val)
            whole_min = min(whole_min, w_val)
            st_top = max(phis.values()) if phis else 0.0
            if st_top > PHI_EPS:
                st_ties = sorted(
                    (k for k, v in phis.items() if st_top - v <= PHI_EPS),
                    key=lambda k: (len(k), k),
                )
            else:
                st_ties = []
            top_phi = max(top_phi, st_top)
            per_state.append(
                {
                    "state": "".join(str(b) for b in state),
                    "whole_phi": w_val,
                    "whole_cut": whole_cut,
                    "top_phi": st_top,
                    "ties": ["".join(labels[i] for i in k) for k in st_ties],
                    "n_subsystems": len(subs),
                }
            )
        for w in caught:
            warn_msgs.append(f"{w.category.__name__}: {w.message}")

    top_ties_set: set[str] = set()
    top_states: list[str] = []
    if top_phi > PHI_EPS:
        for st in per_state:
            if top_phi - st["top_phi"] <= PHI_EPS:
                top_states.append(st["state"])
                top_ties_set.update(st["ties"])

    full_label = "".join(labels)
    top_ties = sorted(top_ties_set, key=lambda s: (len(s), s))
    ratio = (top_phi / whole_max) if whole_max > PHI_EPS else None
    neg_states = [st["state"] for st in per_state if st["whole_phi"] < -PHI_EPS]

    return {
        "id": cid,
        "n": n,
        "weights": list(weights),
        "q": q,
        "kind": kind,
        "self_dual": self_dual,
        "eta": eta,
        "rho": rho,
        "n_s_levels": len(s_levels),
        "s_levels": s_levels,
        "whole_phi": whole_max,
        "min_whole_phi": whole_min,
        "neg_whole_states": neg_states,
        "top_phi": top_phi,
        "ratio": ratio,
        "top_ties": top_ties,
        "top_states": top_states,
        "full_in_top": full_label in top_ties_set,
        "per_state": per_state,
        "c2_tpm_ok": c2_tpm_ok,
        "c3_tpm_ok": c3_tpm_ok,
        "warnings": sorted(set(warn_msgs)),
        "seconds": round(time.time() - t0, 2),
    }


def format_row(r: dict) -> str:
    ratio_s = f"{r['ratio']:9.4f}" if r["ratio"] is not None else "        -"
    ties_s = ",".join(r["top_ties"]) if r["top_ties"] else "-"
    neg_s = (
        f" neg={r['min_whole_phi']:.6f}({','.join(r['neg_whole_states'])})"
        if r["neg_whole_states"]
        else ""
    )
    return (
        f"{r['id']:<7} eta={r['eta']:<4.2f} rho={r['rho']:<4.2f} "
        f"whole={r['whole_phi']:.6f} top={r['top_phi']:.6f} "
        f"ratio={ratio_s} full={'Y' if r['full_in_top'] else 'N'} "
        f"ties=[{ties_s}]{neg_s}"
    )


def score_full(rows: list[dict]) -> dict:
    by_key = {(r["id"], r["eta"], r["rho"]): r for r in rows}
    extreme_ids = [c[0] for c in CLASSES if c[3] == "counting_extreme"]
    interior_ids = [c[0] for c in CLASSES if c[3] != "counting_extreme"]
    asym_ids = [c[0] for c in CLASSES if c[3] == "asymmetric"]

    # Controls
    c2_tpm_all = all(by_key[(c[0], e, 0.0)]["c2_tpm_ok"] for c in CLASSES for e in ETAS)
    a1 = by_key[("111q1", 0.10, 0.0)]
    a2 = by_key[("111q2", 0.20, 0.0)]
    a3 = by_key[("2111q2", 0.40, 0.0)]
    a4 = by_key[("2211q2", 0.40, 0.0)]
    c2_anchors = (
        abs(a1["whole_phi"] - 1.854569) <= 1e-5
        and a1["full_in_top"]
        and abs(a2["whole_phi"] - 0.036624) <= 1e-5
        and abs(a2["top_phi"] - 0.146495) <= 1e-5
        and a2["ratio"] is not None
        and abs(a2["ratio"] - 4.0) <= 1e-5
        and abs(a3["whole_phi"] - 0.010792) <= 1e-5
        and abs(a3["top_phi"] - 0.051852) <= 1e-5
        and a3["ratio"] is not None
        and abs(a3["ratio"] - 4.8046) <= 1e-4
        and abs(a4["whole_phi"] - 0.007095) <= 1e-5
        and abs(a4["min_whole_phi"] - (-0.153450)) <= 1e-5
        and a4["top_ties"] == ["SP1", "SP2", "SP1P2"]
    )
    c3_all = all(
        by_key[(cid, e, 1.0)]["c3_tpm_ok"] for cid in ("111q2", "2111q3") for e in ETAS
    )

    # H1a: at rho=1.0, whole_phi <= 1e-9 across all 30 interior cells
    h1a_viol = [
        (cid, e, by_key[(cid, e, 1.0)]["whole_phi"])
        for cid in interior_ids
        for e in ETAS
        if by_key[(cid, e, 1.0)]["whole_phi"] > PHI_EPS
    ]
    # H1b: extreme classes strictly increase with rho at every eta
    h1b_viol = []
    for cid in extreme_ids:
        for e in ETAS:
            vals = [by_key[(cid, e, r)]["whole_phi"] for r in RHOS]
            if not all(vals[i + 1] > vals[i] + PHI_EPS for i in range(len(vals) - 1)):
                h1b_viol.append((cid, e, vals))
    h1 = (len(h1a_viol) == 0) and (len(h1b_viol) == 0)

    # H2: interior whole_phi > 1e-9 for rho < 1 and strictly decreases at every step
    h2_pos_viol = [
        (cid, e, r, by_key[(cid, e, r)]["whole_phi"])
        for cid in interior_ids
        for e in ETAS
        for r in RHOS[:-1]
        if by_key[(cid, e, r)]["whole_phi"] <= PHI_EPS
    ]
    h2_mono_viol = []
    for cid in interior_ids:
        for e in ETAS:
            vals = [by_key[(cid, e, r)]["whole_phi"] for r in RHOS]
            if not all(vals[i] > vals[i + 1] + PHI_EPS for i in range(len(vals) - 1)):
                h2_mono_viol.append((cid, e, vals))
    h2 = (len(h2_pos_viol) == 0) and (len(h2_mono_viol) == 0)

    # H3: full_in_top == False for all 150 interior cells; True for all 30 extreme cells
    h3_int_viol = [
        (cid, e, r)
        for cid in interior_ids
        for e in ETAS
        for r in RHOS
        if by_key[(cid, e, r)]["full_in_top"]
    ]
    h3_ext_viol = [
        (cid, e, r)
        for cid in extreme_ids
        for e in ETAS
        for r in RHOS
        if not by_key[(cid, e, r)]["full_in_top"]
    ]
    h3 = (len(h3_int_viol) == 0) and (len(h3_ext_viol) == 0)

    # H4a: 72 unique-leader rho < 1 cells have top_ties == ["SP1"]
    h4a_viol = [
        (cid, e, r, by_key[(cid, e, r)]["top_ties"])
        for cid in UNIQUE_LEADER_IDS
        for e in ETAS
        for r in RHOS[:-1]
        if by_key[(cid, e, r)]["top_ties"] != ["SP1"]
    ]
    # H4b: at rho=1.0, det-core unique leaders keep ["SP1"] with top_phi > 1e-9; zero-det collapse to <= 1e-9
    h4b_keep_viol = [
        (cid, e, by_key[(cid, e, 1.0)]["top_ties"], by_key[(cid, e, 1.0)]["top_phi"])
        for cid in UNIQUE_LEADER_DET_CORE
        for e in ETAS
        if by_key[(cid, e, 1.0)]["top_ties"] != ["SP1"]
        or by_key[(cid, e, 1.0)]["top_phi"] <= PHI_EPS
    ]
    h4b_zero_viol = [
        (cid, e, by_key[(cid, e, 1.0)]["top_ties"], by_key[(cid, e, 1.0)]["top_phi"])
        for cid in UNIQUE_LEADER_ZERO_DET
        for e in ETAS
        if by_key[(cid, e, 1.0)]["top_phi"] > PHI_EPS
    ]
    h4 = (len(h4a_viol) == 0) and (len(h4b_keep_viol) == 0) and (len(h4b_zero_viol) == 0)

    # H5: tied-leader symmetry and 2*(1-eta) at rho=1 for 2211q2; 2211q3 symmetry and collapse at rho=1
    h5a_viol = []
    for e in ETAS:
        row = by_key[("2211q2", e, 1.0)]
        ties = row["top_ties"]
        sym = ("SP1" in ties) and ("SP2" in ties)
        target = 2.0 * (1.0 - e)
        if not sym or abs(row["top_phi"] - target) > 1e-5:
            h5a_viol.append((e, ties, row["top_phi"], target))
    h5b_viol = []
    for e in ETAS:
        for r in RHOS[:-1]:
            ties = by_key[("2211q3", e, r)]["top_ties"]
            if ("SP1" in ties) != ("SP2" in ties) or not ("SP1" in ties):
                h5b_viol.append((e, r, ties))
        row1 = by_key[("2211q3", e, 1.0)]
        if row1["top_phi"] > PHI_EPS:
            h5b_viol.append((e, 1.0, row1["top_ties"], row1["top_phi"]))
    h5 = (len(h5a_viol) == 0) and (len(h5b_viol) == 0)

    # H6: negative per-state whole_phi suppressed at rho=1 and monotone non-decreasing for 111q1, 1111q1, 2211q2 at eta=0.40
    h6a_viol = [
        (c[0], e, by_key[(c[0], e, 1.0)]["min_whole_phi"])
        for c in CLASSES
        for e in ETAS
        if by_key[(c[0], e, 1.0)]["min_whole_phi"] < -PHI_EPS
    ]
    h6b_viol = []
    for cid in ("111q1", "1111q1", "2211q2"):
        vals = [by_key[(cid, 0.40, r)]["min_whole_phi"] for r in RHOS]
        mono = all(vals[i + 1] >= vals[i] - PHI_EPS for i in range(len(vals) - 1))
        if not mono or vals[-1] < -PHI_EPS:
            h6b_viol.append((cid, vals))
    h6 = (len(h6a_viol) == 0) and (len(h6b_viol) == 0)

    return {
        "controls": {
            "C2_tpm_identity": c2_tpm_all,
            "C2_pr1570_anchors": c2_anchors,
            "C3_self_dual_commit": c3_all,
        },
        "H1": {
            "verdict": "SUPPORTED" if h1 else "REFUTED",
            "h1a_interior_rho1_violations": h1a_viol,
            "h1b_extreme_monotone_violations": h1b_viol,
        },
        "H2": {
            "verdict": "SUPPORTED" if h2 else "REFUTED",
            "h2_pos_violations": h2_pos_viol,
            "h2_monotone_violations": h2_mono_viol,
        },
        "H3": {
            "verdict": "SUPPORTED" if h3 else "REFUTED",
            "interior_full_in_top_violations": h3_int_viol,
            "extreme_full_in_top_violations": h3_ext_viol,
            "asym_cells_tested": len(asym_ids) * len(ETAS) * len(RHOS),
        },
        "H4": {
            "verdict": "SUPPORTED" if h4 else "REFUTED",
            "h4a_rho_lt1_violations": h4a_viol,
            "h4b_det_core_violations": h4b_keep_viol,
            "h4b_zero_det_violations": h4b_zero_viol,
        },
        "H5": {
            "verdict": "SUPPORTED" if h5 else "REFUTED",
            "h5a_2211q2_violations": h5a_viol,
            "h5b_2211q3_violations": h5b_viol,
        },
        "H6": {
            "verdict": "SUPPORTED" if h6 else "REFUTED",
            "h6a_rho1_neg_violations": h6a_viol,
            "h6b_eta040_monotone_violations": h6b_viol,
        },
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true", help="Fast CI subset (6 cases)")
    ap.add_argument("--write", action="store_true", help="Write results/ files")
    ap.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = ap.parse_args()
    jobs = max(1, min(args.jobs, 2))

    t_start = time.time()
    c1_ok = gate_c1()
    lines = [f"C1 instrument gate: {'PASS' if c1_ok else 'FAIL'}"]
    if not c1_ok:
        raise SystemExit("C1 FAILED")

    cases = QUICK_CASES if args.quick else [
        (c[0], e, r) for c in CLASSES for e in ETAS for r in RHOS
    ]

    if jobs == 1 or len(cases) <= 2:
        rows = [eval_case(c) for c in cases]
    else:
        with Pool(processes=jobs) as pool:
            rows = pool.map(eval_case, cases)

    for r in rows:
        lines.append(format_row(r))

    summary = None
    if not args.quick:
        summary = score_full(rows)
        lines.append("")
        lines.append(f"C2 rho=0 TPM identity: {'PASS' if summary['controls']['C2_tpm_identity'] else 'FAIL'}")
        lines.append(f"C2 PR #1570 anchors: {'PASS' if summary['controls']['C2_pr1570_anchors'] else 'FAIL'}")
        lines.append(f"C3 self-dual rho=1 commit identity: {'PASS' if summary['controls']['C3_self_dual_commit'] else 'FAIL'}")
        for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
            lines.append(f"{hk}: {summary[hk]['verdict']}")

    elapsed = round(time.time() - t_start, 2)
    lines.append(f"Elapsed: {elapsed}s ({len(rows)} cases, jobs={jobs})")

    out_text = "\n".join(lines) + "\n"
    print(out_text, end="")

    if args.write and not args.quick:
        res_dir = Path(__file__).resolve().parent / "results"
        res_dir.mkdir(parents=True, exist_ok=True)
        (res_dir / "run_output.txt").write_text(out_text, encoding="utf-8")

        csv_fields = [
            "id", "n", "q", "kind", "self_dual", "eta", "rho", "n_s_levels",
            "whole_phi", "min_whole_phi", "top_phi", "ratio", "full_in_top",
            "top_ties", "neg_whole_states", "seconds",
        ]
        with (res_dir / "summary.csv").open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=csv_fields)
            w.writeheader()
            for r in rows:
                w.writerow({
                    "id": r["id"],
                    "n": r["n"],
                    "q": r["q"],
                    "kind": r["kind"],
                    "self_dual": r["self_dual"],
                    "eta": r["eta"],
                    "rho": r["rho"],
                    "n_s_levels": r["n_s_levels"],
                    "whole_phi": f"{r['whole_phi']:.12f}",
                    "min_whole_phi": f"{r['min_whole_phi']:.12f}",
                    "top_phi": f"{r['top_phi']:.12f}",
                    "ratio": "" if r["ratio"] is None else f"{r['ratio']:.12f}",
                    "full_in_top": r["full_in_top"],
                    "top_ties": ";".join(r["top_ties"]),
                    "neg_whole_states": ";".join(r["neg_whole_states"]),
                    "seconds": r["seconds"],
                })

        payload = {
            "study": "weighted_quorum_correlated_noise",
            "pyphi_version": version("pyphi"),
            "pyphi_pin": "b78d0e342",
            "graphillion_stub": True,
            "etas": list(ETAS),
            "rhos": list(RHOS),
            "n_cases": len(rows),
            "elapsed_seconds": elapsed,
            "summary": summary,
            "rows": rows,
        }
        (res_dir / "results.json").write_text(
            json.dumps(payload, indent=2) + "\n", encoding="utf-8"
        )


if __name__ == "__main__":
    main()
