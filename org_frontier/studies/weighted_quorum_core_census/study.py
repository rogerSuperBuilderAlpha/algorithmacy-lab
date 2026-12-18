"""Complete census of n=3 and n=4 non-dummy monotone weighted quorums across the full input-noise spectrum.

Run from the repo root:
    python -m org_frontier.studies.weighted_quorum_core_census.study --quick
    python -m org_frontier.studies.weighted_quorum_core_census.study --write --jobs 2

Hypotheses are pre-registered in hypotheses.md.
"""
from __future__ import annotations

import argparse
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
RATES = (0.0, 0.05, 0.1, 0.2, 0.3, 0.35, 0.4, 0.45, 0.5)
INTERIOR_RATES = (0.05, 0.1, 0.2, 0.3, 0.35, 0.4, 0.45)
HIGH_RATES = (0.3, 0.35, 0.4, 0.45)

# Fast deterministic CI subset: 3 controls + 2 asymmetric high-noise checks (~10-15 s)
QUICK_CASES = [
    ("111q1", 0.2),
    ("1111q2", 0.2),
    ("2111q3", 0.2),
    ("211q2", 0.4),
    ("2211q2", 0.4),
]


def eval_case(args: tuple[str, float]) -> dict:
    cid, eta = args
    _, weights, q, kind, self_dual = CLASS_BY_ID[cid]
    n = len(weights)
    t0 = time.time()
    labels = labels_for(n)
    tpm = input_tpm(table_of(weights, q), n, eta)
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

    # Collect union of ties across all states attaining top_phi within PHI_EPS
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
        "whole_phi": whole_max,
        "min_whole_phi": whole_min,
        "neg_whole_states": neg_states,
        "top_phi": top_phi,
        "ratio": ratio,
        "top_ties": top_ties,
        "top_states": top_states,
        "full_in_top": full_label in top_ties_set,
        "per_state": per_state,
        "warnings": sorted(set(warn_msgs)),
        "seconds": round(time.time() - t0, 2),
    }


def format_row(r: dict) -> str:
    ratio_s = f"{r['ratio']:9.4f}" if r["ratio"] is not None else "        -"
    ties_s = ",".join(r["top_ties"]) if r["top_ties"] else "-"
    neg_s = f" neg={r['min_whole_phi']:.6f}({','.join(r['neg_whole_states'])})" if r["neg_whole_states"] else ""
    return (
        f"{r['id']:<7} eta={r['eta']:<4.2f} whole={r['whole_phi']:.6f} top={r['top_phi']:.6f} "
        f"ratio={ratio_s} full={'Y' if r['full_in_top'] else 'N'} ties=[{ties_s}]{neg_s}"
    )


def score_full(rows: list[dict]) -> dict:
    by_key = {(r["id"], r["eta"]): r for r in rows}
    asym_ids = [c[0] for c in CLASSES if c[3] == "asymmetric"]
    interior_ids = [c[0] for c in CLASSES if c[3] != "counting_extreme"]
    unique_leader_ids = ["211q2", "2111q2", "2111q3", "3111q3", "3211q3", "3221q4"]
    non_sd_asym_ids = [c[0] for c in CLASSES if c[3] == "asymmetric" and not c[4]]

    # Controls
    c1_eta05 = all(
        by_key[(c[0], 0.5)]["whole_phi"] <= PHI_EPS and by_key[(c[0], 0.5)]["top_phi"] <= PHI_EPS
        for c in CLASSES
    )
    a1 = by_key[("111q1", 0.2)]
    a2 = by_key[("1111q2", 0.2)]
    a3 = by_key[("2111q3", 0.2)]
    c2_ok = (
        abs(a1["whole_phi"] - 1.041518) <= 1e-5
        and a1["full_in_top"]
        and abs(a2["whole_phi"] - 0.035822) <= 1e-5
        and abs(a2["top_phi"] - 0.179110) <= 1e-5
        and a2["ratio"] is not None
        and abs(a2["ratio"] - 5.0) <= 1e-5
        and abs(a3["whole_phi"] - 0.008897) <= 1e-5
        and abs(a3["top_phi"] - 0.226478) <= 1e-5
    )

    # H1: full_in_top == False for all 8 asymmetric classes across all 9 rates
    h1_cases = [by_key[(cid, e)] for cid in asym_ids for e in RATES]
    h1_violations = [(r["id"], r["eta"]) for r in h1_cases if r["full_in_top"]]
    h1 = len(h1_violations) == 0

    # H2: eta=0 whole_phi <= 1e-9 for all 10 interior classes; eta in (0,0.5) whole_phi > 1e-9 for all 8 asym
    h2_zero_viol = [cid for cid in interior_ids if by_key[(cid, 0.0)]["whole_phi"] > PHI_EPS]
    h2_pos_viol = [
        (cid, e)
        for cid in asym_ids
        for e in INTERIOR_RATES
        if by_key[(cid, e)]["whole_phi"] <= PHI_EPS
    ]
    h2 = (len(h2_zero_viol) == 0) and (len(h2_pos_viol) == 0)

    # H3: unique-leader classes have top_ties == ["SP1"] across all 7 interior rates
    h3_viol = [
        (cid, e, by_key[(cid, e)]["top_ties"])
        for cid in unique_leader_ids
        for e in INTERIOR_RATES
        if by_key[(cid, e)]["top_ties"] != ["SP1"]
    ]
    h3 = len(h3_viol) == 0

    # H4: two-heavy-voter split (2211q2 vs 2211q3)
    h4_p1_zero = by_key[("2211q2", 0.0)]["top_ties"] == ["SP1P2"] and abs(by_key[("2211q2", 0.0)]["top_phi"] - 2.0) <= 1e-6
    h4_p1_low = all(by_key[("2211q2", e)]["top_ties"] == ["SP1P2"] for e in (0.05, 0.1, 0.2))
    h4_p1_high = any(by_key[("2211q2", e)]["top_ties"] != ["SP1P2"] for e in (0.4, 0.45))
    h4_p2_zero = by_key[("2211q3", 0.0)]["top_phi"] <= PHI_EPS
    h4_p2_int = all(by_key[("2211q3", e)]["top_ties"] == ["SP1", "SP2"] for e in INTERIOR_RATES)
    h4 = h4_p1_zero and h4_p1_low and h4_p1_high and h4_p2_zero and h4_p2_int

    # H5: ratio > n + 1 everywhere for all 8 asym classes, and ratio(0.05) > ratio(0.45) for all 7 non-sd asym
    h5_bound_viol = [
        (cid, e, by_key[(cid, e)]["ratio"])
        for cid in asym_ids
        for e in INTERIOR_RATES
        if by_key[(cid, e)]["ratio"] is None or by_key[(cid, e)]["ratio"] <= by_key[(cid, e)]["n"] + 1
    ]
    h5_drop_viol = [
        (cid, by_key[(cid, 0.05)]["ratio"], by_key[(cid, 0.45)]["ratio"])
        for cid in non_sd_asym_ids
        if (by_key[(cid, 0.05)]["ratio"] is None
            or by_key[(cid, 0.45)]["ratio"] is None
            or by_key[(cid, 0.45)]["ratio"] >= by_key[(cid, 0.05)]["ratio"])
    ]
    h5 = (len(h5_bound_viol) == 0) and (len(h5_drop_viol) == 0)

    # H6: >=4 asym classes have negative per-state whole_phi in HIGH_RATES; self-dual classes never do
    asym_neg_classes = sorted(
        {
            cid
            for cid in asym_ids
            for e in HIGH_RATES
            if len(by_key[(cid, e)]["neg_whole_states"]) > 0
        }
    )
    sd_neg_viol = [
        (cid, e, by_key[(cid, e)]["min_whole_phi"])
        for cid in ("111q2", "2111q3")
        for e in RATES
        if len(by_key[(cid, e)]["neg_whole_states"]) > 0
    ]
    h6 = (len(asym_neg_classes) >= 4) and (len(sd_neg_viol) == 0)

    return {
        "controls": {"C1_eta05": c1_eta05, "C2_anchors": c2_ok},
        "scores": {"H1": h1, "H2": h2, "H3": h3, "H4": h4, "H5": h5, "H6": h6},
        "details": {
            "H1_violations": h1_violations,
            "H2_zero_viol": h2_zero_viol,
            "H2_pos_viol": h2_pos_viol,
            "H3_violations": h3_viol,
            "H4_parts": {
                "p1_zero": h4_p1_zero,
                "p1_low": h4_p1_low,
                "p1_high": h4_p1_high,
                "p2_zero": h4_p2_zero,
                "p2_int": h4_p2_int,
            },
            "H5_bound_viol": h5_bound_viol,
            "H5_drop_viol": h5_drop_viol,
            "H6_asym_neg_classes": asym_neg_classes,
            "H6_sd_neg_viol": sd_neg_viol,
        },
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true", help="Run fast CI subset")
    ap.add_argument("--write", action="store_true", help="Write results/results.json and run_output.txt")
    ap.add_argument("--jobs", type=int, default=2, help="Worker processes (max 2)")
    args = ap.parse_args()

    jobs = max(1, min(args.jobs, 2))
    t_start = time.time()

    if not gate_c1():
        raise SystemExit("C1 baseline gate_c1() FAILED")
    print("C1 gate_c1() baseline: PASS")

    cases = QUICK_CASES if args.quick else [(c[0], e) for c in CLASSES for e in RATES]
    if jobs == 1:
        rows = [eval_case(c) for c in cases]
    else:
        with Pool(jobs) as pool:
            rows = pool.map(eval_case, cases)

    lines = ["C1 gate_c1() baseline: PASS"]
    for r in rows:
        line = format_row(r)
        print(line)
        lines.append(line)

    if args.quick:
        by_key = {(r["id"], r["eta"]): r for r in rows}
        a1 = by_key[("111q1", 0.2)]
        a2 = by_key[("1111q2", 0.2)]
        a3 = by_key[("2111q3", 0.2)]
        c2_ok = (
            abs(a1["whole_phi"] - 1.041518) <= 1e-5
            and a1["full_in_top"]
            and abs(a2["whole_phi"] - 0.035822) <= 1e-5
            and abs(a2["top_phi"] - 0.179110) <= 1e-5
            and a2["ratio"] is not None
            and abs(a2["ratio"] - 5.0) <= 1e-5
            and abs(a3["whole_phi"] - 0.008897) <= 1e-5
            and abs(a3["top_phi"] - 0.226478) <= 1e-5
        )
        if not c2_ok:
            raise SystemExit("C2 anchor controls FAILED in --quick")
        print("C2 anchors (OR3, 2of4, 2111q3 at eta=0.2): PASS")
        print("QUICK OK")
        return

    summary = score_full(rows)
    if not summary["controls"]["C1_eta05"]:
        raise SystemExit("C1 eta=0.5 zero-ceiling control FAILED")
    if not summary["controls"]["C2_anchors"]:
        raise SystemExit("C2 prior-study anchor controls FAILED")
    c_line = "C1 eta=0.5 ceiling & C2 anchors: PASS"
    print(c_line)
    lines.append(c_line)

    for h, ok in summary["scores"].items():
        s_line = f"{h}: {'SUPPORTED' if ok else 'REFUTED'}"
        print(s_line)
        lines.append(s_line)

    tally = sum(1 for ok in summary["scores"].values() if ok)
    t_line = f"TALLY: {tally}/6 SUPPORTED (elapsed {time.time() - t_start:.1f}s)"
    print(t_line)
    lines.append(t_line)

    if args.write:
        out_dir = Path(__file__).with_name("results")
        out_dir.mkdir(exist_ok=True)
        payload = {
            "pyphi_version": version("pyphi"),
            "classes": [
                {"id": c[0], "weights": list(c[1]), "q": c[2], "kind": c[3], "self_dual": c[4]}
                for c in CLASSES
            ],
            "rates": list(RATES),
            "controls": summary["controls"],
            "scores": summary["scores"],
            "details": summary["details"],
            "rows": rows,
        }
        (out_dir / "results.json").write_text(json.dumps(payload, indent=2) + "\n")
        (out_dir / "run_output.txt").write_text("\n".join(lines) + "\n")
        print(f"Wrote {out_dir / 'results.json'} and {out_dir / 'run_output.txt'}")


if __name__ == "__main__":
    main()
